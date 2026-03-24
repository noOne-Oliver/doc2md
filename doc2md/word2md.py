"""
Word (.docx) to Markdown converter
"""

from docx import Document
from typing import Optional
import re


class Word2MD:
    """Convert Word documents to Markdown"""

    def __init__(self):
        pass

    def _escape_markdown(self, text: str) -> str:
        """Escape special Markdown characters"""
        # Order matters - do escapes first
        text = text.replace("\\", "\\\\")
        text = re.sub(r"([*_`~\[\]])", r"\\\1", text)
        return text

    def _convert_paragraph(self, para) -> str:
        """Convert a paragraph to Markdown format"""
        style = para.style.name.lower if hasattr(para.style, 'name') else ""
        text = para.text.strip()

        if not text:
            return ""

        # Handle different paragraph styles
        if "heading" in style:
            level = int(re.search(r'\d+', style).group()) if re.search(r'\d+', style) else 1
            level = min(level, 6)  # Markdown only supports 6 levels
            return f"{'#' * level} {text}\n\n"

        # Handle lists
        if para.style.name.startswith("List"):
            return f"- {text}\n"

        # Handle code blocks
        if "code" in style:
            return f"```\n{text}\n```\n\n"

        return f"{text}\n\n"

    def _convert_table(self, table) -> str:
        """Convert a table to Markdown format"""
        md_lines = []

        for i, row in enumerate(table.rows):
            cells = [cell.text.strip() for cell in row.cells]
            md_lines.append("| " + " | ".join(cells) + " |")

            # Add header separator
            if i == 0:
                md_lines.append("| " + " | ".join(["---"] * len(cells)) + " |")

        return "\n".join(md_lines) + "\n\n"

    def convert_file(self, input_path: str, output_path: Optional[str] = None) -> str:
        """Read Word document and convert to Markdown"""
        doc = Document(input_path)
        md_parts = []

        for element in doc.element.body:
            if element.tag.endswith("p"):
                para = [p for p in doc.paragraphs if p._element == element]
                if para:
                    md_parts.append(self._convert_paragraph(para[0]))
            elif element.tag.endswith("tbl"):
                table = [t for t in doc.tables if t._element == element]
                if table:
                    md_parts.append(self._convert_table(table[0]))

        # Process paragraphs and tables in order
        in_table = False
        for para in doc.paragraphs:
            if para.text.strip() == "":
                if in_table:
                    md_parts.append("\n")
                    in_table = False
                continue

            style_name = para.style.name.lower if para.style else ""

            if "heading" in style_name:
                level = 1
                if re.search(r'\d+', style_name):
                    level = int(re.search(r'\d+', style_name).group())
                level = min(level, 6)
                md_parts.append(f"{'#' * level} {para.text.strip()}\n\n")
            elif para.style and para.style.name.startswith("List"):
                md_parts.append(f"- {para.text.strip()}\n")
            elif "code" in style_name:
                md_parts.append(f"```\n{para.text.strip()}\n```\n\n")
            else:
                md_parts.append(f"{para.text.strip()}\n\n")

        # Add tables
        for table in doc.tables:
            md_parts.append(self._convert_table(table))

        md_content = "".join(md_parts)

        if output_path:
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(md_content)

        return md_content

    def convert(self, source, output_path: Optional[str] = None) -> str:
        """
        Universal convert method
        
        Args:
            source: file path to .docx file
            output_path: optional output file path
        
        Returns:
            Markdown string
        """
        return self.convert_file(source, output_path)
