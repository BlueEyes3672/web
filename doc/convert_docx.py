"""Chuyển .docx trong doc/ sang .md — chỉ dùng thư viện chuẩn Python."""
from __future__ import annotations

import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

DOC_DIR = Path(__file__).resolve().parent
DOCX_NAME = "báo cáo chuyên đề (1).docx"
MD_NAME = "báo cáo chuyên đề (1).md"

W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def _text_from_paragraph(p_elem) -> str:
    parts: list[str] = []
    for node in p_elem.iter():
        if node.tag == f"{W_NS}t" and node.text:
            parts.append(node.text)
        elif node.tag == f"{W_NS}tab":
            parts.append("\t")
    return "".join(parts).strip()


def _heading_prefix(style_val: str | None) -> str:
    if not style_val:
        return ""
    val = style_val.lower()
    if val.startswith("heading1") or val == "heading 1":
        return "# "
    if val.startswith("heading2") or val == "heading 2":
        return "## "
    if val.startswith("heading3") or val == "heading 3":
        return "### "
    return ""


def docx_to_md(docx_path: Path) -> str:
    with zipfile.ZipFile(docx_path) as zf:
        xml_bytes = zf.read("word/document.xml")

    root = ET.fromstring(xml_bytes)
    body = root.find(f"{W_NS}body")
    if body is None:
        return ""

    blocks: list[str] = []
    for child in body:
        if child.tag != f"{W_NS}p":
            continue
        text = _text_from_paragraph(child)
        if not text:
            continue
        style_elem = child.find(f"{W_NS}pPr/{W_NS}pStyle")
        style_val = style_elem.get(f"{W_NS}val") if style_elem is not None else None
        prefix = _heading_prefix(style_val)
        blocks.append(f"{prefix}{text}")

    content = "\n\n".join(blocks)
    return re.sub(r"\n{3,}", "\n\n", content)


def main() -> None:
    docx_path = DOC_DIR / DOCX_NAME
    md_path = DOC_DIR / MD_NAME
    if not docx_path.is_file():
        raise FileNotFoundError(f"Không thấy: {docx_path}")

    content = docx_to_md(docx_path)
    md_path.write_text(content, encoding="utf-8")
    para_count = len([b for b in content.split("\n\n") if b.strip()])
    print(f"Converted {para_count} blocks -> doc/{MD_NAME.encode('unicode_escape').decode()}")


if __name__ == "__main__":
    main()
