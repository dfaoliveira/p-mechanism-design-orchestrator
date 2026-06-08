from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
import hashlib
import json
import re
import xml.etree.ElementTree as ET
import zipfile

SUPPORTED_EXTENSIONS = {".md", ".txt", ".json", ".docx", ".pdf"}
MAX_EXCERPT_CHARS = 2400


@dataclass(frozen=True)
class EvidenceDocument:
    source_id: str
    path: str
    filename: str
    extension: str
    sha256: str
    size_bytes: int
    char_count: int
    extraction_method: str
    extraction_warnings: list[str]
    text: str

    def metadata(self) -> dict:
        data = asdict(self)
        data.pop("text", None)
        return data

    def excerpt(self, max_chars: int = MAX_EXCERPT_CHARS) -> dict:
        return {**self.metadata(), "excerpt": self.text[:max_chars]}


def discover_evidence(evidence_dir: Path) -> list[Path]:
    evidence_dir = evidence_dir.expanduser().resolve()
    if not evidence_dir.exists():
        raise FileNotFoundError(f"Evidence folder does not exist: {evidence_dir}")
    return sorted(
        path
        for path in evidence_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS
    )


def load_evidence_folder(evidence_dir: Path) -> tuple[list[EvidenceDocument], list[dict]]:
    evidence_root = evidence_dir.expanduser().resolve()
    documents: list[EvidenceDocument] = []
    errors: list[dict] = []
    for index, path in enumerate(discover_evidence(evidence_root), start=1):
        try:
            documents.append(load_evidence_document(path, source_index=index, display_path=display_path_for(path, evidence_root)))
        except Exception as exc:  # noqa: BLE001 - keep loader errors visible in run artifacts.
            errors.append({"path": display_path_for(path, evidence_root), "error": str(exc)})
    return documents, errors


def load_evidence_document(path: Path, source_index: int = 1, display_path: str | None = None) -> EvidenceDocument:
    path = path.expanduser().resolve()
    extension = path.suffix.lower()
    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported evidence file type {extension!r}")
    warnings: list[str] = []
    if extension in {".md", ".txt"}:
        text = path.read_text(encoding="utf-8", errors="replace")
        method = "text"
    elif extension == ".json":
        text = load_json_text(path)
        method = "json"
    elif extension == ".docx":
        text = load_docx_text(path)
        method = "docx_xml"
    elif extension == ".pdf":
        text, method, warnings = load_pdf_text(path)
    else:
        raise ValueError(f"Unsupported evidence file type {extension!r}")
    text = normalize_text(text)
    digest = file_sha256(path)
    return EvidenceDocument(
        source_id=f"S{source_index:03d}",
        path=display_path or path.name,
        filename=path.name,
        extension=extension,
        sha256=digest,
        size_bytes=path.stat().st_size,
        char_count=len(text),
        extraction_method=method,
        extraction_warnings=warnings,
        text=text,
    )


def display_path_for(path: Path, root: Path) -> str:
    path = path.expanduser().resolve()
    root = root.expanduser().resolve()
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.name


def load_json_text(path: Path) -> str:
    raw = path.read_text(encoding="utf-8", errors="replace")
    try:
        return json.dumps(json.loads(raw), indent=2, sort_keys=True)
    except json.JSONDecodeError:
        return raw


def load_docx_text(path: Path) -> str:
    with zipfile.ZipFile(path) as archive:
        xml_bytes = archive.read("word/document.xml")
    root = ET.fromstring(xml_bytes)
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    paragraphs: list[str] = []
    for paragraph in root.findall(".//w:p", ns):
        parts: list[str] = []
        for node in paragraph.iter():
            tag = node.tag.rsplit("}", 1)[-1]
            if tag == "t" and node.text:
                parts.append(node.text)
            elif tag == "tab":
                parts.append("\t")
            elif tag == "br":
                parts.append("\n")
        text = "".join(parts).strip()
        if text:
            paragraphs.append(text)
    return "\n\n".join(paragraphs)


def load_pdf_text(path: Path) -> tuple[str, str, list[str]]:
    warnings: list[str] = []
    try:
        from pypdf import PdfReader  # type: ignore

        reader = PdfReader(str(path))
        pages = [page.extract_text() or "" for page in reader.pages]
        text = "\n\n".join(page for page in pages if page.strip())
        if text.strip():
            return text, "pypdf", warnings
        warnings.append("pypdf extracted no text")
    except Exception as exc:  # noqa: BLE001 - fallback is intentionally best-effort.
        warnings.append(f"pypdf unavailable or failed: {exc}")

    # Best-effort fallback for simple/synthetic PDFs. It is intentionally conservative
    # and documented as unsuitable for high-stakes evidence extraction.
    raw = path.read_bytes().decode("latin-1", errors="ignore")
    literal_strings = re.findall(r"\(([^()]{3,})\)", raw)
    if literal_strings:
        return "\n".join(clean_pdf_literal(item) for item in literal_strings), "pdf_literal_fallback", warnings
    text = re.sub(r"[^A-Za-z0-9 .,;:!?@#%&/()_+\-\n]", " ", raw)
    return normalize_text(text), "pdf_raw_fallback", warnings


def clean_pdf_literal(value: str) -> str:
    return value.replace(r"\(", "(").replace(r"\)", ")").replace(r"\\", "\\")


def normalize_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_evidence_artifacts(documents: list[EvidenceDocument], errors: list[dict], out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "raw_index.json").write_text(
        json.dumps(
            {
                "documents": [doc.metadata() for doc in documents],
                "errors": errors,
            },
            indent=2,
            sort_keys=True,
        ),
        encoding="utf-8",
    )
    (out_dir / "excerpts.json").write_text(
        json.dumps([doc.excerpt() for doc in documents], indent=2, sort_keys=True),
        encoding="utf-8",
    )
