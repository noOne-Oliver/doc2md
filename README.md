# doc2md

> 将 HTML、Word、Excel 文档一键转换为 Markdown 格式

## 功能特性

- 🌐 **HTML → Markdown**: 解析 HTML 标签，转换为标准 Markdown
- 📄 **Word → Markdown**: 支持 `.docx` 文件转换为 Markdown
- 📊 **Excel → Markdown**: 支持 `.xlsx` 和 `.csv` 转换为 Markdown 表格

## 安装

```bash
pip install doc2md
```

或克隆后安装：

```bash
git clone https://github.com/noOne-Oliver/doc2md.git
cd doc2md
pip install -e .
```

## 使用方法

### 命令行

```bash
# 转换单个文件
doc2md input.html -o output.md
doc2md input.docx -o output.md
doc2md input.xlsx -o output.md

# 批量转换
doc2md input/ -o output/

# 支持的文件格式
doc2md --supported
```

### Python API

```python
from doc2md import HTML2MD, Word2MD, Excel2MD

# HTML 转换
converter = HTML2MD()
md = converter.convert("<h1>Hello</h1>")

# Word 转换
converter = Word2MD()
md = converter.convert("document.docx")

# Excel 转换
converter = Excel2MD()
md = converter.convert("spreadsheet.xlsx")
```

## 项目结构

```
doc2md/
├── doc2md/
│   ├── __init__.py
│   ├── cli.py
│   ├── html2md.py
│   ├── word2md.py
│   └── excel2md.py
├── tests/
│   └── test_converters.py
├── README.md
├── LICENSE
├── setup.py
└── requirements.txt
```

## 依赖

- `markdownify` - HTML 转 Markdown
- `python-docx` - Word 文档解析
- `openpyxl` - Excel 文件解析
- `click` - CLI 框架

## License

MIT
