"""
doc2md - Convert HTML, Word, Excel to Markdown
"""

__version__ = "0.1.0"
__author__ = "noOne-Oliver"

from .html2md import HTML2MD
from .word2md import Word2MD
from .excel2md import Excel2MD

__all__ = ["HTML2MD", "Word2MD", "Excel2MD"]
