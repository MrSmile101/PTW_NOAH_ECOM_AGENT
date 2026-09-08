from app.scraping.normalizer import match_ingredient_slug, parse_ingredient_line, strip_accents


def test_strip_accents():
    assert strip_accents("Thịt ba chỉ") == "Thit ba chi"
    assert strip_accents("nước mắm") == "nuoc mam"


def test_parse_gram_line():
    p = parse_ingredient_line("300g thịt ba chỉ")
    assert p.quantity == 300
    assert p.unit == "g"
    assert "thịt ba chỉ" in p.name.lower()


def test_parse_spoon_line():
    p = parse_ingredient_line("2 muỗng canh nước mắm")
    assert p.quantity == 2
    assert p.unit == "muỗng canh"
    assert "nước mắm" in p.name.lower()


def test_parse_strips_prep_words():
    p = parse_ingredient_line("1 củ hành tím băm nhỏ")
    assert p.quantity == 1
    assert p.unit == "củ"
    assert p.name.lower().strip() == "hành tím"


def test_parse_fraction_quantity():
    p = parse_ingredient_line("1/2 quả chanh")
    assert p.quantity == 0.5
    assert p.unit == "quả"


def test_parse_line_without_quantity():
    p = parse_ingredient_line("Ớt tươi vừa đủ")
    assert p.quantity is None
    assert p.name.lower().startswith("ớt")


def test_match_ingredient_slug_by_alias_without_accent():
    alias_to_slug = {"nuoc mam": "nuoc-mam", "thit ba chi": "thit-ba-chi"}
    assert match_ingredient_slug("Nước mắm", alias_to_slug) == "nuoc-mam"
    assert match_ingredient_slug("thịt ba chỉ thái miếng", alias_to_slug) == "thit-ba-chi"
    assert match_ingredient_slug("phô mai", alias_to_slug) is None
