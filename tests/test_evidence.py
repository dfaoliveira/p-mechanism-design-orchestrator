from __future__ import annotations

from pathlib import Path
import tempfile
import unittest
import zipfile

from mechanism_orchestrator.evidence import load_evidence_folder


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class EvidenceLoadingTest(unittest.TestCase):
    def test_loads_supported_evidence_types(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            evidence_dir = Path(tmp)
            (evidence_dir / "note.md").write_text("# Note\nMarkdown evidence", encoding="utf-8")
            (evidence_dir / "interview.txt").write_text("Text evidence", encoding="utf-8")
            (evidence_dir / "metrics.json").write_text('{"count": 3, "name": "synthetic"}', encoding="utf-8")
            self.write_docx(evidence_dir / "memo.docx", "Docx evidence")
            self.write_synthetic_pdf(evidence_dir / "brief.pdf", "Synthetic PDF evidence")
            (evidence_dir / "ignored.csv").write_text("ignored", encoding="utf-8")

            documents, errors = load_evidence_folder(evidence_dir)

        self.assertEqual(errors, [])
        self.assertEqual(len(documents), 5)
        self.assertEqual([doc.path for doc in documents], ["brief.pdf", "interview.txt", "memo.docx", "metrics.json", "note.md"])
        combined = "\n".join(doc.text for doc in documents)
        self.assertIn("Markdown evidence", combined)
        self.assertIn("Text evidence", combined)
        self.assertIn('"count": 3', combined)
        self.assertIn("Docx evidence", combined)
        self.assertIn("Synthetic PDF evidence", combined)

    def test_example_evidence_packs_are_large_and_varied(self) -> None:
        examples = {
            "ai_code_review_mechanism": ["pr", "slack", "email", "ticket", "metrics", "meeting"],
            "product_feedback_triage": ["customer", "support", "sales", "slack", "email", "roadmap"],
            "launch_readiness_mechanism": ["slack", "email", "qa", "readiness", "rollback", "meeting"],
        }
        for example, required_terms in examples.items():
            with self.subTest(example=example):
                evidence_dir = PROJECT_ROOT / "examples" / example / "evidence"
                files = sorted(path for path in evidence_dir.iterdir() if path.is_file())
                names = "\n".join(path.name.lower() for path in files)

                self.assertGreaterEqual(len(files), 15)
                self.assertLessEqual(len(files), 25)
                self.assertTrue(all(path.suffix in {".md", ".txt", ".json"} for path in files))
                for term in required_terms:
                    self.assertIn(term, names)

                documents, errors = load_evidence_folder(evidence_dir)
                self.assertEqual(errors, [])
                self.assertEqual(len(documents), len(files))
                self.assertTrue(all(not Path(doc.path).is_absolute() for doc in documents))
                combined = "\n".join(doc.text for doc in documents)
                self.assertIn("Synthetic public teaching data", combined)

    @staticmethod
    def write_docx(path: Path, text: str) -> None:
        xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    <w:p><w:r><w:t>{text}</w:t></w:r></w:p>
  </w:body>
</w:document>
"""
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("word/document.xml", xml)

    @staticmethod
    def write_synthetic_pdf(path: Path, text: str) -> None:
        path.write_bytes(
            (
                "%PDF-1.4\n"
                "1 0 obj << /Type /Page >> stream\n"
                f"({text}) Tj\n"
                "endstream\n"
                "%%EOF\n"
            ).encode("latin-1")
        )


if __name__ == "__main__":
    unittest.main()
