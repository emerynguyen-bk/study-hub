# -*- coding: utf-8 -*-
"""Tự động quét tất cả file .html trong thư mục subjects/ và cập nhật subjects.json."""
import json, os, re, html

HUB_DIR = os.path.dirname(os.path.abspath(__file__))
SUB_DIR = os.path.join(HUB_DIR, "subjects")
OUT_JSON = os.path.join(HUB_DIR, "subjects.json")
PALETTE = ["#1d5fd6", "#0e8a74", "#b45309", "#7c3aed", "#be123c", "#0369a1"]

os.makedirs(SUB_DIR, exist_ok=True)

# Giữ lại thông tin tùy chỉnh nếu môn đã có trong subjects.json
existing = {}
if os.path.isfile(OUT_JSON):
    try:
        for item in json.load(open(OUT_JSON, encoding="utf-8")):
            existing[item.get("file", "")] = item
    except Exception:
        pass

subjects = []
html_files = sorted(f for f in os.listdir(SUB_DIR) if f.lower().endswith(".html"))

for idx, fname in enumerate(html_files):
    rel_path = f"subjects/{fname}"
    if rel_path in existing:
        subjects.append(existing[rel_path])
        continue

    fpath = os.path.join(SUB_DIR, fname)
    raw = open(fpath, encoding="utf-8", errors="ignore").read()

    # Tự tách <title> và mã môn nếu có
    m_title = re.search(r"<title[^>]*>(.*?)</title>", raw, re.I | re.S)
    page_title = html.unescape(m_title.group(1)).strip() if m_title else os.path.splitext(fname)[0]
    page_title = re.sub(r"\s+", " ", page_title)

    m_code = re.search(r"\b([A-Z]{2,4}\d{3,4})\b", page_title + " " + fname.upper())
    code = m_code.group(1) if m_code else f"MON{idx+1}"

    # Đếm nhanh số câu nếu có cấu trúc QUIZ_DATA hoặc .quiz-card
    q_count = len(re.findall(r'"q"\s*:', raw)) or len(re.findall(r'class=["\'][^"\']*quiz-card', raw))
    badge = f"{q_count} câu" if q_count > 0 else "Ôn tập"

    clean_title = re.sub(r"^Ôn tập\s*", "", page_title, flags=re.I)
    clean_title = re.sub(rf"\b{re.escape(code)}\b\s*[—\-:|]*\s*", "", clean_title).strip()
    if len(clean_title) > 55:
        clean_title = clean_title[:52].rstrip() + "..."

    subjects.append({
        "id": re.sub(r"[^a-z0-9]+", "-", os.path.splitext(fname)[0].lower()).strip("-"),
        "code": code,
        "title": clean_title or os.path.splitext(fname)[0],
        "subtitle": f"Tài liệu ôn tập tương tác ({fname})",
        "exam": "Mở để ôn tập & làm trắc nghiệm",
        "file": rel_path,
        "color": PALETTE[idx % len(PALETTE)],
        "badge": badge
    })

with open(OUT_JSON, "w", encoding="utf-8") as f:
    json.dump(subjects, f, ensure_ascii=False, indent=2)

print(f"Da cap nhat {len(subjects)} mon vao subjects.json:")
for s in subjects:
    print(f"  - [{s['code']}] {s['title']} ({s['file']})")
