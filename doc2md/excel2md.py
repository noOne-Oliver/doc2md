"""
Excel (.xlsx, .csv) to Markdown table converter
"""

from openpyxl import load_workbook
from typing import Optional, Union
import csv


class Excel2MD:
    """Convert Excel and CSV files to Markdown tables"""

    def __init__(self):
        pass

    def _convert_to_markdown_table(self, headers: list, rows: list) -> str:
        """Convert data to Markdown table format"""
        if not headers and not rows:
            return ""

        # Use headers if available, otherwise infer from first row
        if headers:
            header_row = headers
        else:
            header_row = rows[0] if rows else []
            rows = rows[1:] if rows else []

        # Build markdown table
        md_lines = []

        # Header row
        md_lines.append("| " + " | ".join(str(h) for h in header_row) + " |")

        # Separator row
        md_lines.append("| " + " | ".join(["---"] * len(header_row)) + " |")

        # Data rows
        for row in rows:
            md_lines.append("| " + " | ".join(str(cell) for cell in row) + " |")

        return "\n".join(md_lines) + "\n"

    def _read_xlsx(self, file_path: str, sheet_name: Optional[str] = None) -> tuple:
        """Read xlsx file and return headers and rows"""
        wb = load_workbook(file_path, data_only=True)

        if sheet_name:
            ws = wb[sheet_name]
        else:
            ws = wb.active

        headers = None
        rows = []

        for i, row in enumerate(ws.iter_rows(values_only=True)):
            if i == 0:
                headers = list(row)
            else:
                rows.append(list(row))

        wb.close()
        return headers, rows

    def _read_csv(self, file_path: str) -> tuple:
        """Read CSV file and return headers and rows"""
        with open(file_path, "r", encoding="utf-8-sig") as f:
            reader = csv.reader(f)
            rows = list(reader)

        headers = rows[0] if rows else []
        data_rows = rows[1:] if len(rows) > 1 else []

        return headers, data_rows

    def convert_file(self, input_path: str, output_path: Optional[str] = None,
                     sheet_name: Optional[str] = None) -> str:
        """Read Excel/CSV file and convert to Markdown table"""
        ext = input_path.lower().split(".")[-1]

        if ext in ["xlsx", "xls", "xlsm"]:
            headers, rows = self._read_xlsx(input_path, sheet_name)
        elif ext == "csv":
            headers, rows = self._read_csv(input_path)
        else:
            raise ValueError(f"Unsupported file format: {ext}")

        md_content = self._convert_to_markdown_table(headers, rows)

        if output_path:
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(md_content)

        return md_content

    def convert(self, source, output_path: Optional[str] = None,
                sheet_name: Optional[str] = None) -> str:
        """
        Universal convert method
        
        Args:
            source: file path to Excel/CSV file
            output_path: optional output file path
            sheet_name: for xlsx files, specify sheet name (default: first sheet)
        
        Returns:
            Markdown string
        """
        return self.convert_file(source, output_path, sheet_name)
