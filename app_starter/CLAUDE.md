# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Is

An MCP (Model Context Protocol) server that exposes document-processing and utility tools. Built with `FastMCP` from the `mcp` SDK. Tools are defined as plain Python functions in `tools/`, registered in `main.py`, and served over stdio transport.

## Commands

```bash
# Setup
uv venv && source .venv/bin/activate && uv pip install -e .

# Run the MCP server
uv run main.py

# Run all tests
uv run pytest

# Run a single test
uv run pytest tests/test_document.py -k "test_binary_document_to_markdown_with_pdf"
```

## Architecture

`main.py` creates a `FastMCP` server instance and registers tools via `mcp.tool()(fn)`. Each tool is a standalone function in `tools/` that uses `pydantic.Field` for parameter descriptions. The server runs with `mcp.run()` (stdio transport by default).

### Adding a New Tool

1. Create or edit a file in `tools/` with a function that has a detailed docstring and `Field`-annotated parameters.
2. Import and register it in `main.py`: `mcp.tool()(my_function)`
3. Add tests in `tests/` with fixtures in `tests/fixtures/`.

### Tool Definition Requirements

Tool docstrings must follow this structure:
- **Line 1**: One-line summary of what the tool does
- **Body**: Detailed explanation of functionality, when to use (and when not to), and usage examples with expected input/output

All parameters must have explicit type annotations and use `pydantic.Field` with a `description`:

```python
from pydantic import Field

def my_tool(
    param1: str = Field(description="Detailed description of this parameter"),
    param2: int = Field(description="Explain what this parameter does")
) -> ReturnType:
    """One-line summary.

    Detailed explanation of functionality.

    When to use:
    - Specific use case one
    - Specific use case two

    Examples:
    >>> my_tool("input", 42)
    expected_output
    """
```

## Key Dependencies

- `mcp[cli]` — MCP server framework (FastMCP)
- `markitdown[docx,pdf]` — document-to-markdown conversion (uses pdfplumber, mammoth)
- `pydantic` — parameter validation and descriptions for tool inputs
