"""Chuẩn hoá dòng nguyên liệu tiếng Việt -> (số lượng, đơn vị, tên nguyên liệu).

Ví dụ đầu vào (từ trang công thức Việt):
  "300g thịt ba chỉ"          -> (300, "g", "thịt ba chỉ")
  "2 muỗng canh nước mắm"     -> (2, "muỗng canh", "nước mắm")
  "1 củ hành tím băm nhỏ"     -> (1, "củ", "hành tím")
  "Ớt, tỏi vừa đủ"            -> (None, None, "ớt, tỏi")

Map tên -> ingredients qua bảng alias (fuzzy). Ở bước scaffold chỉ chuẩn hoá text;
việc khớp ID nguyên liệu làm ở tầng import khi đã có DB.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

# Đơn vị đo tiếng Việt thường gặp trong công thức.
# Khoá: cụm KHÔNG DẤU đã viết thường (khớp sau strip_accents). Giá trị: dạng chuẩn có dấu.
# Cụm 2 từ được thử trước cụm 1 từ trong _extract_unit().
UNIT_LOOKUP: dict[str, str] = {
    "kg": "kg",
    "ki": "kg",
    "ky": "kg",
    "kilogram": "kg",
    "kilo": "kg",
    "g": "g",
    "gr": "g",
    "gam": "g",
    "gram": "g",
    "l": "l",
    "lit": "l",
    "lft": "l",
    "ml": "ml",
    "muong canh": "muỗng canh",
    "thia canh": "muỗng canh",
    "mc": "muỗng canh",
    "muong ca phe": "muỗng cà phê",
    "thia ca phe": "muỗng cà phê",
    "mcf": "muỗng cà phê",
    "muong": "muỗng",
    "thia": "muỗng",
    "chen": "chén",
    "bat": "chén",
    "to": "tô",
    "cu": "củ",
    "qua": "quả",
    "trai": "quả",
    "nhanh": "nhánh",
    "tep": "tép",
    "la": "lá",
    "bo": "bó",
    "con": "con",
    "mieng": "miếng",
    "lat": "lát",
    "goi": "gói",
    "hop": "hộp",
    "chum": "chùm",
    "cay": "cây",
    "khoanh": "khoanh",
    "nam": "nắm",
}

# Cụm mô tả cách sơ chế — cắt bỏ để lấy tên nguyên liệu gốc.
PREP_WORDS = (
    "băm nhỏ",
    "băm",
    "thái lát",
    "thái nhỏ",
    "thái sợi",
    "cắt khúc",
    "cắt miếng",
    "xay nhuyễn",
    "xay",
    "đập dập",
    "bằm",
    "rửa sạch",
    "để ráo",
    "bào sợi",
    "vừa đủ",
    "tuỳ khẩu vị",
    "tùy khẩu vị",
    "một ít",
    "vừa ăn",
)

_NUM_RE = re.compile(r"^\s*(\d+[.,/]?\d*)\s*")
_FRACTION_RE = re.compile(r"^(\d+)\s*/\s*(\d+)$")


@dataclass(frozen=True)
class ParsedIngredient:
    quantity: float | None
    unit: str | None
    name: str
    raw_text: str


def strip_accents(text: str) -> str:
    nfkd = unicodedata.normalize("NFD", text)
    return "".join(c for c in nfkd if unicodedata.category(c) != "Mn")


def _parse_quantity(token: str) -> float | None:
    token = token.strip().replace(",", ".")
    frac = _FRACTION_RE.match(token)
    if frac:
        return round(int(frac.group(1)) / int(frac.group(2)), 3)
    try:
        return float(token)
    except ValueError:
        return None


def _extract_unit(text: str) -> tuple[str | None, str]:
    """Tách đơn vị ở đầu chuỗi (so khớp không dấu). Trả về (đơn vị chuẩn, phần còn lại)."""
    tokens = text.split()
    if not tokens:
        return None, text
    stripped_tokens = strip_accents(text.lower()).split()

    for n in (2, 1):
        if len(stripped_tokens) > n:  # phải còn ít nhất 1 token cho tên nguyên liệu
            candidate = " ".join(stripped_tokens[:n])
            canonical = UNIT_LOOKUP.get(candidate)
            if canonical:
                return canonical, " ".join(tokens[n:])
    return None, text


def _clean_name(text: str) -> str:
    name = text.strip(" ,.-–—:")
    lowered = name.lower()
    for prep in PREP_WORDS:
        idx = lowered.find(prep)
        if idx != -1:
            name = name[:idx].strip(" ,.-–—:")
            lowered = name.lower()
    return re.sub(r"\s+", " ", name).strip()


def parse_ingredient_line(line: str) -> ParsedIngredient:
    raw = line.strip()
    rest = raw

    quantity: float | None = None
    num_match = _NUM_RE.match(rest)
    if num_match:
        quantity = _parse_quantity(num_match.group(1))
        rest = rest[num_match.end() :]

    unit, rest = _extract_unit(rest)
    name = _clean_name(rest)

    return ParsedIngredient(quantity=quantity, unit=unit, name=name or raw, raw_text=raw)


def match_ingredient_slug(name: str, alias_to_slug: dict[str, str]) -> str | None:
    """Khớp tên đã chuẩn hoá với slug nguyên liệu qua bảng alias (so khớp không dấu)."""
    key = strip_accents(name.lower()).strip()
    if key in alias_to_slug:
        return alias_to_slug[key]
    for alias, slug in alias_to_slug.items():
        if alias and (alias in key or key in alias):
            return slug
    return None
