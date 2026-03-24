# doc2md

> Convert HTML, Word, Excel to Markdown with ease

## Features

- 🌐 **HTML → Markdown**: Parse HTML tags to standard Markdown
- 📄 **Word → Markdown**: Convert `.docx` files to Markdown format
- 📊 **Excel → Markdown**: Support `.xlsx` and `.csv` to Markdown tables

## Quick Start

### Installation

```bash
pip install doc2md
```

Or install from source:

```bash
git clone https://github.com/noOne-Oliver/doc2md.git
cd doc2md
pip install -e .
```

### Command Line Usage

```bash
# Convert single file
doc2md convert input.html -o output.md
doc2md convert input.docx -o output.md
doc2md convert input.xlsx -o output.md

# Batch convert a directory
doc2md convert input_folder/ -o output_folder/

# Check supported formats
doc2md supported
```

### Python API

```python
from doc2md import HTML2MD, Word2MD, Excel2MD

# HTML conversion
html_converter = HTML2MD()
md = html_converter.convert("<h1>Hello</h1>")

# Word conversion
word_converter = Word2MD()
md = word_converter.convert("document.docx")

# Excel conversion
excel_converter = Excel2MD()
md = excel_converter.convert("spreadsheet.xlsx")
```

## License

MIT - See [LICENSE](LICENSE) for details.
