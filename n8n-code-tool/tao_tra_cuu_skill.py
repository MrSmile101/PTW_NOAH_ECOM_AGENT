#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gom tất cả skills/*/SKILL.md thành 1 đoạn mã dán vào Code Tool của n8n.

Chạy:  python n8n-code-tool/tao_tra_cuu_skill.py
Tạo ra:
  n8n-code-tool/TRA_CUU_SKILL.js   (dán vào ô Code của Code Tool)
  n8n-code-tool/DANH-SACH.md       (Name và Description để dán vào Code Tool)
Chỉ dùng thư viện có sẵn của Python.
"""
import os
import re

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THU_MUC_SKILL = os.path.join(GOC, "skills")
RA = os.path.dirname(os.path.abspath(__file__))

# Thứ tự = thứ tự làm việc của quy trình nghiên cứu khách hàng
THU_TU = [
    "nuee-context", "sales-page-audit", "voice-of-customer-mining",
    "customer-avatar-research", "existing-solutions", "curiosity-corruption",
    "deep-research-prompt", "avatar-sheet", "offer-brief", "necessary-beliefs",
]


def doc_skill(ten_thu_muc):
    duong_dan = os.path.join(THU_MUC_SKILL, ten_thu_muc, "SKILL.md")
    with open(duong_dan, encoding="utf-8") as f:
        noi_dung = f.read()
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", noi_dung, re.S)
    if not m:
        raise ValueError("Thiếu phần đầu (frontmatter) trong " + duong_dan)
    dau, than = m.group(1), m.group(2).strip()
    mo_ta = re.search(r"^description:\s*(.+)$", dau, re.M).group(1).strip()
    for ky_tu in ("`", "${", "\\"):
        if ky_tu in than:
            raise ValueError("Skill %s chứa ký tự không được phép: %s" % (ten_thu_muc, ky_tu))
    return ten_thu_muc.replace("-", "_"), mo_ta, than


def main():
    skills = [doc_skill(t) for t in THU_TU]

    muc = ['  "%s": `%s`' % (ten, than) for ten, _, than in skills]
    js = (
        "// Code Tool 'tra_cuu_skill' - chứa toàn bộ skill nghiên cứu khách hàng của NUEE.\n"
        "// Biến query là tên skill do AI Agent truyền vào.\n"
        "const skills = {\n" + ",\n".join(muc) + "\n};\n"
        'const key = String(query || "").trim().toLowerCase().replace(/[\\s-]+/g, "_");\n'
        "if (skills[key]) {\n  return skills[key];\n}\n"
        'return "Không có skill tên: " + query + ". Các skill có: " + Object.keys(skills).join(", ");\n'
    )
    with open(os.path.join(RA, "TRA_CUU_SKILL.js"), "w", encoding="utf-8", newline="\n") as f:
        f.write(js)

    ds = "; ".join("%s (%s)" % (ten, mo_ta.rstrip(".")) for ten, mo_ta, _ in skills)
    mo_ta_tool = (
        "Tra cứu hướng dẫn của một skill nghiên cứu khách hàng. Truyền vào đúng tên skill "
        "(ví dụ avatar_sheet). Các skill: " + ds + "."
    )
    with open(os.path.join(RA, "DANH-SACH.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# Thông tin để dán vào Code Tool của n8n\n\n")
        f.write("**Name:** tra_cuu_skill\n\n")
        f.write("**Description:**\n\n" + mo_ta_tool + "\n\n")
        f.write("**Language:** JavaScript\n\n")
        f.write("**Code:** dán toàn bộ nội dung file TRA_CUU_SKILL.js\n\n")
        f.write("## Danh sách %d skill\n\n| Tên skill | Dùng khi |\n|---|---|\n" % len(skills))
        for ten, mo_ta, _ in skills:
            f.write("| %s | %s |\n" % (ten, mo_ta))
    print("Đã tạo TRA_CUU_SKILL.js và DANH-SACH.md với %d skill" % len(skills))


if __name__ == "__main__":
    main()
