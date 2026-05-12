import os

from markitdown import MarkItDown, StreamInfo
from io import BytesIO
from pydantic import Field


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    file_path: str = Field(description="Absolute or relative path to a .pdf or .docx file"),
) -> str:
    """Convert a PDF or DOCX file to markdown text.

    Reads the file at the given path and converts its contents to
    markdown-formatted text using MarkItDown.

    When to use:
    - When you have a local file path to a PDF or DOCX document
    - When you need to extract text content from a document as markdown

    When not to use:
    - When you already have the file contents as binary data (use binary_document_to_markdown instead)

    Examples:
    >>> document_path_to_markdown("/path/to/report.pdf")
    "# Report Title\\n\\nContent here..."
    >>> document_path_to_markdown("./notes.docx")
    "# Notes\\n\\n- Item one\\n- Item two"
    """
    SUPPORTED_EXTENSIONS = {"pdf", "docx"}

    if os.path.isdir(file_path):
        raise ValueError(f"Path is a directory, not a file: {file_path}")

    _, ext = os.path.splitext(file_path)
    file_type = ext.lstrip(".").lower()

    if file_type not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file type '.{file_type}'. Supported: {', '.join(SUPPORTED_EXTENSIONS)}"
        )

    with open(file_path, "rb") as f:
        binary_data = f.read()

    return binary_document_to_markdown(binary_data, file_type)
