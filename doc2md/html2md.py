"""
HTML to Markdown converter
"""

from markdownify import markdownify as md_convert
from typing import Optional


class HTML2MD:
    """Convert HTML content or files to Markdown"""

    def __init__(self, **kwargs):
        """
        Initialize with optional conversion options
        
        Args:
            heading_style: "atx" or "setext" (default: "atx")
            bold_emphasis: use **bold** and *emphasis* (default: True)
            strip: list of tags to strip (default: [])
        """
        self.options = kwargs

    def convert_string(self, html: str) -> str:
        """Convert HTML string to Markdown"""
        return md_convert(html, **self.options)

    def convert_file(self, input_path: str, output_path: Optional[str] = None) -> str:
        """Read HTML file and convert to Markdown"""
        with open(input_path, "r", encoding="utf-8") as f:
            html_content = f.read()

        md_content = self.convert_string(html_content)

        if output_path:
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(md_content)

        return md_content

    def convert(self, source, output_path: Optional[str] = None) -> str:
        """
        Universal convert method
        
        Args:
            source: HTML string or file path
            output_path: optional output file path
        
        Returns:
            Markdown string
        """
        if source.strip().startswith("<"):  # Treat as HTML string
            return self.convert_string(source)
        else:  # Treat as file path
            return self.convert_file(source, output_path)
