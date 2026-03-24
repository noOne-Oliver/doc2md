"""
Tests for doc2md converters
"""

import pytest
import tempfile
import os
from pathlib import Path
from doc2md import HTML2MD, Word2MD, Excel2MD


class TestHTML2MD:
    """Tests for HTML to Markdown converter"""

    def test_convert_simple_html(self):
        converter = HTML2MD()
        html = "<h1>Hello World</h1>"
        result = converter.convert_string(html)
        assert "# Hello World" in result

    def test_convert_paragraph(self):
        converter = HTML2MD()
        html = "<p>This is a paragraph.</p>"
        result = converter.convert_string(html)
        assert "This is a paragraph" in result

    def test_convert_with_links(self):
        converter = HTML2MD()
        html = '<a href="https://example.com">Example</a>'
        result = converter.convert_string(html)
        assert "Example" in result


class TestWord2MD:
    """Tests for Word to Markdown converter"""

    def test_convert_simple_paragraph(self):
        # This test requires a real docx file
        # For unit testing, we test the escape function
        converter = Word2MD()
        text = "Hello *World*"
        result = converter._escape_markdown(text)
        assert "\\*" in result


class TestExcel2MD:
    """Tests for Excel to Markdown converter"""

    def test_convert_empty_table(self):
        converter = Excel2MD()
        result = converter._convert_to_markdown_table([], [])
        assert result == ""

    def test_convert_table_with_data(self):
        converter = Excel2MD()
        headers = ["Name", "Age", "City"]
        rows = [["Alice", "30", "NYC"], ["Bob", "25", "LA"]]
        result = converter._convert_to_markdown_table(headers, rows)

        assert "| Name | Age | City |" in result
        assert "| --- | --- | --- |" in result
        assert "| Alice | 30 | NYC |" in result
        assert "| Bob | 25 | LA |" in result
