import os
import pytest
from tools.document import binary_document_to_markdown, document_path_to_markdown


FIXTURES_DIR = os.path.join(os.path.dirname(__file__), "fixtures")
DOCX_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.docx")
PDF_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.pdf")


class TestBinaryDocumentToMarkdown:
    # Define fixture paths
    FIXTURES_DIR = os.path.join(os.path.dirname(__file__), "fixtures")
    DOCX_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.docx")
    PDF_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.pdf")

    def test_fixture_files_exist(self):
        """Verify test fixtures exist."""
        assert os.path.exists(self.DOCX_FIXTURE), (
            f"DOCX fixture not found at {self.DOCX_FIXTURE}"
        )
        assert os.path.exists(self.PDF_FIXTURE), (
            f"PDF fixture not found at {self.PDF_FIXTURE}"
        )

    def test_binary_document_to_markdown_with_docx(self):
        """Test converting a DOCX document to markdown."""
        # Read binary content from the fixture
        with open(self.DOCX_FIXTURE, "rb") as f:
            docx_data = f.read()

        # Call function
        result = binary_document_to_markdown(docx_data, "docx")

        # Basic assertions to check the conversion was successful
        assert isinstance(result, str)
        assert len(result) > 0
        # Check for typical markdown formatting - this will depend on your actual test file
        assert "#" in result or "-" in result or "*" in result

    def test_binary_document_to_markdown_with_pdf(self):
        """Test converting a PDF document to markdown."""
        # Read binary content from the fixture
        with open(self.PDF_FIXTURE, "rb") as f:
            pdf_data = f.read()

        # Call function
        result = binary_document_to_markdown(pdf_data, "pdf")

        # Basic assertions to check the conversion was successful
        assert isinstance(result, str)
        assert len(result) > 0
        # Check for typical markdown formatting - this will depend on your actual test file
        assert "#" in result or "-" in result or "*" in result


class TestDocumentPathToMarkdown:
    def test_convert_docx_by_path(self):
        """Test converting a DOCX file given its path."""
        result = document_path_to_markdown(DOCX_FIXTURE)

        assert isinstance(result, str)
        assert len(result) > 0
        assert "#" in result or "-" in result or "*" in result

    def test_convert_pdf_by_path(self):
        """Test converting a PDF file given its path."""
        result = document_path_to_markdown(PDF_FIXTURE)

        assert isinstance(result, str)
        assert len(result) > 0
        assert "#" in result or "-" in result or "*" in result

    def test_nonexistent_file_raises(self):
        """Test that a missing file raises FileNotFoundError."""
        with pytest.raises(FileNotFoundError):
            document_path_to_markdown("/nonexistent/path/file.pdf")

    def test_unsupported_extension_raises(self, tmp_path):
        """Test that unsupported file types raise ValueError."""
        txt_file = tmp_path / "notes.txt"
        txt_file.write_text("hello")
        with pytest.raises(ValueError):
            document_path_to_markdown(str(txt_file))

    def test_directory_path_raises(self, tmp_path):
        """Test that passing a directory raises an error."""
        with pytest.raises((IsADirectoryError, ValueError)):
            document_path_to_markdown(str(tmp_path))

    def test_empty_file_raises(self, tmp_path):
        """Test that an empty file raises an error."""
        empty_pdf = tmp_path / "empty.pdf"
        empty_pdf.write_bytes(b"")
        with pytest.raises(Exception):
            document_path_to_markdown(str(empty_pdf))

    def test_case_insensitive_extension(self, tmp_path):
        """Test that uppercase extensions like .PDF are accepted."""
        import shutil
        upper_pdf = tmp_path / "doc.PDF"
        shutil.copy(PDF_FIXTURE, upper_pdf)
        result = document_path_to_markdown(str(upper_pdf))
        assert isinstance(result, str)
        assert len(result) > 0
