from setuptools import setup, find_packages

setup(
    name="doc2md",
    version="0.1.0",
    description="Convert HTML, Word, Excel to Markdown",
    author="noOne-Oliver",
    author_email="",
    url="https://github.com/noOne-Oliver/doc2md",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "markdownify",
        "python-docx",
        "openpyxl",
        "click",
    ],
    entry_points={
        "console_scripts": [
            "doc2md=doc2md.cli:cli",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
)
