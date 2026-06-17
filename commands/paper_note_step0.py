"""
Step 0: PDF → Markdown 全文提取 + 标题识别
用法: python src/step0_source.py <pdf_path> [output_dir]
输出 JSON: {"title": "...", "fulltext_path": "...", "output_dir": "..."}
"""

import sys
import json
import re
from pathlib import Path


def sanitize_filename(name: str) -> str:
    name = re.sub(r'[<>:"/\\|?*\n\r\t]', '', name)
    return name.strip('. ')[:200] or "Untitled"


def get_pdf_title(pdf_path: Path) -> str:
    import fitz
    doc = fitz.open(str(pdf_path))

    title = doc.metadata.get("title", "").strip()
    if title and len(title) > 5:
        return title

    page = doc[0]
    blocks = page.get_text("dict")["blocks"]
    max_size = 0
    best_text = pdf_path.stem
    for block in blocks:
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            for span in line.get("spans", []):
                text = span["text"].strip()
                if span["size"] > max_size and len(text) > 5:
                    max_size = span["size"]
                    best_text = text
    return best_text


def main(pdf_path: str, output_dir: str = None):
    import pymupdf4llm

    pdf = Path(pdf_path)
    if not pdf.exists():
        print(json.dumps({"error": f"PDF 文件不存在: {pdf_path}"}))
        sys.exit(1)

    print("[Step 0] 提取标题...", file=sys.stderr)
    title = get_pdf_title(pdf)
    safe_title = sanitize_filename(title)

    if output_dir:
        out_dir = Path(output_dir)
    else:
        out_dir = pdf.parent / "note" / safe_title
    out_dir.mkdir(parents=True, exist_ok=True)

    print("[Step 0] PDF 转 Markdown...", file=sys.stderr)
    md_text = pymupdf4llm.to_markdown(str(pdf))
    fulltext_path = out_dir / "fulltext.md"
    fulltext_path.write_text(md_text, encoding="utf-8")

    print("[Step 0] 完成", file=sys.stderr)
    print(json.dumps({
        "title": title,
        "safe_title": safe_title,
        "fulltext_path": str(fulltext_path),
        "output_dir": str(out_dir),
    }, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python src/step0_source.py <pdf_path> [output_dir]")
        sys.exit(1)
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
