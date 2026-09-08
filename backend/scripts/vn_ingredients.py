"""Bộ nguyên liệu Việt Nam phổ biến để seed (claude.md — ngách ẩm thực Việt).

Chỉ nguyên liệu nội địa. Macro (kcal/protein/carb/fat trên 100g) là số tra cứu gần đúng
từ bảng thành phần dinh dưỡng, đủ dùng cho ước lượng ban đầu; tinh chỉnh sau.

`is_staple = True`: gia vị cơ bản gần như bếp Việt nào cũng có -> matching.py loại khỏi
danh sách "nguyên liệu còn thiếu".

`image_url`: ảnh minh hoạ. Ưu tiên ảnh từ TheMealDB CDN (miễn phí) khi có tên khớp;
nguyên liệu đặc Việt (sả, riềng, mắm tôm, cá lóc…) để trống -> frontend hiển thị fallback.
"""

from __future__ import annotations

from typing import TypedDict
from urllib.parse import quote


class IngredientSeed(TypedDict):
    name: str
    slug: str
    category: str
    aliases: list[str]
    is_staple: bool
    image_url: str | None
    kcal_per_100g: float
    protein_per_100g: float
    carb_per_100g: float
    fat_per_100g: float


def _meal(name: str) -> str:
    """URL ảnh nguyên liệu trên TheMealDB (public CDN)."""
    return f"https://www.themealdb.com/images/ingredients/{quote(name)}-Medium.png"


def _i(
    name: str,
    slug: str,
    category: str,
    kcal: float,
    protein: float,
    carb: float,
    fat: float,
    *,
    aliases: list[str] | None = None,
    staple: bool = False,
    img: str | None = None,
) -> IngredientSeed:
    return {
        "name": name,
        "slug": slug,
        "category": category,
        "aliases": aliases or [],
        "is_staple": staple,
        "image_url": img,
        "kcal_per_100g": kcal,
        "protein_per_100g": protein,
        "carb_per_100g": carb,
        "fat_per_100g": fat,
    }


# ~90 nguyên liệu Việt phổ biến. Thêm/bớt -> chạy lại test_seed_data.py.
# fmt: off
INGREDIENTS: list[IngredientSeed] = [
    # --- Gia vị & nước chấm ---
    _i("Nước mắm", "nuoc-mam", "gia_vi_nuoc_cham", 50, 5.0, 4.0, 0.0, aliases=["nuoc mam"], staple=True, img=_meal("Fish Sauce")),
    _i("Nước tương", "nuoc-tuong", "gia_vi_nuoc_cham", 60, 6.0, 6.0, 0.0, aliases=["xi dau", "tuong"], staple=True, img=_meal("Soy Sauce")),
    _i("Mắm tôm", "mam-tom", "gia_vi_nuoc_cham", 80, 8.0, 3.0, 1.0, aliases=["mam ruoc"]),
    _i("Mắm nêm", "mam-nem", "gia_vi_nuoc_cham", 75, 7.0, 4.0, 1.0),
    _i("Muối", "muoi", "gia_vi_nuoc_cham", 0, 0.0, 0.0, 0.0, aliases=["muoi hat", "muoi bot"], staple=True, img=_meal("Salt")),
    _i("Đường", "duong", "gia_vi_nuoc_cham", 387, 0.0, 100.0, 0.0, aliases=["duong cat", "duong trang"], staple=True, img=_meal("Sugar")),
    _i("Đường thốt nốt", "duong-thot-not", "gia_vi_nuoc_cham", 383, 0.5, 95.0, 0.0, aliases=["duong thot not", "duong tho"]),
    _i("Hạt nêm", "hat-nem", "gia_vi_nuoc_cham", 200, 10.0, 30.0, 2.0, aliases=["bot nem", "bot ngot", "mi chinh"], staple=True),
    _i("Tiêu", "tieu", "gia_vi_nuoc_cham", 251, 10.0, 64.0, 3.3, aliases=["hat tieu", "tieu xay"], staple=True, img=_meal("Pepper")),
    _i("Dầu ăn", "dau-an", "gia_vi_nuoc_cham", 884, 0.0, 0.0, 100.0, aliases=["dau thuc vat"], staple=True, img=_meal("Oil")),
    _i("Dầu hào", "dau-hao", "gia_vi_nuoc_cham", 120, 3.0, 25.0, 0.5, aliases=["dau hau"], staple=True, img=_meal("Oyster Sauce")),
    _i("Dầu mè", "dau-me", "gia_vi_nuoc_cham", 884, 0.0, 0.0, 100.0, aliases=["dau vung"], img=_meal("Sesame Seed Oil")),
    _i("Tương ớt", "tuong-ot", "gia_vi_nuoc_cham", 90, 1.0, 20.0, 0.5, staple=True),
    _i("Tương cà", "tuong-ca", "gia_vi_nuoc_cham", 100, 1.2, 24.0, 0.3, aliases=["sot ca chua"], img=_meal("Tomato Ketchup")),
    _i("Sa tế", "sa-te", "gia_vi_nuoc_cham", 300, 4.0, 10.0, 28.0),
    _i("Giấm", "giam", "gia_vi_nuoc_cham", 20, 0.0, 0.9, 0.0, aliases=["giam gao", "dam"]),
    _i("Nước cốt dừa", "nuoc-cot-dua", "gia_vi_nuoc_cham", 230, 2.3, 6.0, 24.0, aliases=["nuoc cot dua", "cot dua"], img=_meal("Coconut Milk")),
    _i("Bột nghệ", "bot-nghe", "gia_vi_nuoc_cham", 312, 10.0, 67.0, 3.2, aliases=["nghe bot"], img=_meal("Turmeric")),
    _i("Bột cà ri", "bot-ca-ri", "gia_vi_nuoc_cham", 325, 13.0, 56.0, 14.0, aliases=["ca ri", "bot cari"], img=_meal("Curry Powder")),
    _i("Ngũ vị hương", "ngu-vi-huong", "gia_vi_nuoc_cham", 350, 12.0, 60.0, 9.0, aliases=["ngu vi huong"]),
    # --- Gia vị tươi ---
    _i("Sả", "sa", "gia_vi_tuoi", 99, 1.8, 25.3, 0.5, aliases=["cay sa"]),
    _i("Riềng", "rieng", "gia_vi_tuoi", 71, 1.0, 15.0, 1.0, aliases=["cu rieng"]),
    _i("Gừng", "gung", "gia_vi_tuoi", 80, 1.8, 18.0, 0.8, aliases=["cu gung"], img=_meal("Ginger")),
    _i("Nghệ", "nghe", "gia_vi_tuoi", 120, 3.0, 25.0, 3.0, aliases=["cu nghe", "nghe tuoi"], img=_meal("Turmeric")),
    _i("Tỏi", "toi", "gia_vi_tuoi", 149, 6.4, 33.0, 0.5, aliases=["toi ta", "toi kho"], staple=True, img=_meal("Garlic")),
    _i("Hành tím", "hanh-tim", "gia_vi_tuoi", 72, 2.5, 16.8, 0.1, aliases=["hanh kho", "hanh huong"], staple=True, img=_meal("Shallots")),
    _i("Hành lá", "hanh-la", "gia_vi_tuoi", 32, 1.8, 7.3, 0.5, aliases=["hanh hoa"], img=_meal("Spring Onions")),
    _i("Hành tây", "hanh-tay", "gia_vi_tuoi", 40, 1.1, 9.3, 0.1, img=_meal("Onion")),
    _i("Ớt tươi", "ot-tuoi", "gia_vi_tuoi", 40, 1.9, 8.8, 0.4, aliases=["ot hiem", "ot sung"], img=_meal("Chilli")),
    _i("Ớt chuông", "ot-chuong", "gia_vi_tuoi", 31, 1.0, 6.0, 0.3, aliases=["ot da lat"], img=_meal("Red Pepper")),
    _i("Rau răm", "rau-ram", "gia_vi_tuoi", 30, 3.0, 4.0, 0.5),
    _i("Ngò gai", "ngo-gai", "gia_vi_tuoi", 25, 2.4, 4.0, 0.4, aliases=["mui tau"]),
    _i("Thì là", "thi-la", "gia_vi_tuoi", 43, 3.5, 7.0, 1.1, aliases=["thia la"], img=_meal("Dill")),
    _i("Lá chanh", "la-chanh", "gia_vi_tuoi", 50, 2.0, 10.0, 0.5),
    # --- Rau lá & rau thơm ---
    _i("Ngò rí", "ngo-ri", "rau_la", 23, 2.1, 3.7, 0.5, aliases=["rau mui", "ngo"], img=_meal("Coriander")),
    _i("Húng quế", "hung-que", "rau_la", 23, 3.2, 2.7, 0.6, aliases=["rau que", "e que"], img=_meal("Basil")),
    _i("Húng lủi", "hung-lui", "rau_la", 44, 3.3, 8.4, 0.7, aliases=["rau hung", "bac ha rau"], img=_meal("Mint")),
    _i("Tía tô", "tia-to", "rau_la", 37, 3.9, 7.0, 0.3),
    _i("Rau muống", "rau-muong", "rau_la", 19, 2.6, 3.1, 0.2, aliases=["rau muong nuoc"]),
    _i("Mồng tơi", "mong-toi", "rau_la", 19, 1.8, 3.4, 0.3),
    _i("Rau dền", "rau-den", "rau_la", 23, 2.5, 4.0, 0.3, aliases=["rau den do"]),
    _i("Cải ngọt", "cai-ngot", "rau_la", 13, 1.5, 2.2, 0.2, aliases=["cai canh"]),
    _i("Cải thìa", "cai-thia", "rau_la", 13, 1.5, 2.2, 0.2, aliases=["cai be trang", "cai chip"], img=_meal("Pak Choi")),
    _i("Cải thảo", "cai-thao", "rau_la", 16, 1.2, 3.2, 0.2, aliases=["cai bac thao"], img=_meal("Chinese Cabbage")),
    _i("Xà lách", "xa-lach", "rau_la", 15, 1.4, 2.9, 0.2, aliases=["rau xa lach"], img=_meal("Lettuce")),
    _i("Rau cần", "rau-can", "rau_la", 16, 0.9, 3.0, 0.2, aliases=["can tay", "can nuoc"], img=_meal("Celery")),
    # --- Củ quả ---
    _i("Cà chua", "ca-chua", "cu_qua", 18, 0.9, 3.9, 0.2, img=_meal("Tomatoes")),
    _i("Cà rốt", "ca-rot", "cu_qua", 41, 0.9, 9.6, 0.2, img=_meal("Carrots")),
    _i("Khoai tây", "khoai-tay", "cu_qua", 77, 2.0, 17.0, 0.1, img=_meal("Potatoes")),
    _i("Khoai lang", "khoai-lang", "cu_qua", 86, 1.6, 20.0, 0.1, img=_meal("Sweet Potatoes")),
    _i("Khoai môn", "khoai-mon", "cu_qua", 112, 1.5, 26.0, 0.2, aliases=["mon"]),
    _i("Dưa leo", "dua-leo", "cu_qua", 15, 0.7, 3.6, 0.1, aliases=["dua chuot"], img=_meal("Cucumber")),
    _i("Đậu bắp", "dau-bap", "cu_qua", 33, 1.9, 7.0, 0.2, aliases=["mung tay"]),
    _i("Đậu que", "dau-que", "cu_qua", 31, 1.8, 7.0, 0.2, aliases=["dau co ve", "dau dua"], img=_meal("Green Beans")),
    _i("Cà tím", "ca-tim", "cu_qua", 25, 1.0, 5.9, 0.2, aliases=["ca dai"], img=_meal("Aubergine")),
    _i("Bí đao", "bi-dao", "cu_qua", 13, 0.4, 3.0, 0.2, aliases=["bi xanh"]),
    _i("Bí đỏ", "bi-do", "cu_qua", 26, 1.0, 6.5, 0.1, aliases=["bi ngo", "bi rợ"], img=_meal("Pumpkin")),
    _i("Su su", "su-su", "cu_qua", 19, 0.8, 4.5, 0.1),
    _i("Bắp cải", "bap-cai", "cu_qua", 25, 1.3, 5.8, 0.1, aliases=["cai bap"], img=_meal("Cabbage")),
    _i("Bắp ngô", "bap-ngo", "cu_qua", 86, 3.2, 19.0, 1.2, aliases=["bap", "bap my"], img=_meal("Sweetcorn")),
    _i("Măng tươi", "mang-tuoi", "cu_qua", 27, 2.6, 5.2, 0.3, aliases=["mang", "mang chua"]),
    _i("Giá đỗ", "gia-do", "cu_qua", 30, 3.0, 5.9, 0.2, aliases=["gia", "gia do xanh"], img=_meal("Bean Sprouts")),
    _i("Dứa", "dua-thom", "cu_qua", 50, 0.5, 13.0, 0.1, aliases=["thom", "khom"], img=_meal("Pineapple")),
    # --- Thịt ---
    _i("Thịt ba chỉ", "thit-ba-chi", "thit", 518, 9.3, 0.0, 53.0, aliases=["ba roi", "thit ba roi"], img=_meal("Pork")),
    _i("Thịt nạc vai heo", "thit-nac-vai-heo", "thit", 200, 20.0, 0.0, 13.0, aliases=["nac vai", "thit heo", "thit lon"], img=_meal("Pork")),
    _i("Thịt xay", "thit-xay", "thit", 250, 18.0, 0.0, 20.0, aliases=["thit bam", "thit heo xay"], img=_meal("Minced Beef")),
    _i("Sườn heo", "suon-heo", "thit", 277, 18.0, 0.0, 22.0, aliases=["suon non", "suon lon"], img=_meal("Pork")),
    _i("Thịt bò", "thit-bo", "thit", 250, 26.0, 0.0, 15.0, aliases=["bo", "thit bo bap"], img=_meal("Beef")),
    _i("Thịt gà", "thit-ga", "thit", 165, 31.0, 0.0, 3.6, aliases=["ga", "thit ga ta"], img=_meal("Chicken")),
    _i("Cánh gà", "canh-ga", "thit", 203, 30.0, 0.0, 8.1, aliases=["canh ga"], img=_meal("Chicken")),
    _i("Thịt vịt", "thit-vit", "thit", 337, 19.0, 0.0, 28.0, aliases=["vit"], img=_meal("Duck")),
    # --- Hải sản ---
    _i("Cá lóc", "ca-loc", "hai_san", 97, 20.0, 0.0, 1.5, aliases=["ca qua", "ca chuoi"]),
    _i("Cá basa", "ca-basa", "hai_san", 158, 15.0, 0.0, 10.0, aliases=["ca tra"]),
    _i("Cá nục", "ca-nuc", "hai_san", 111, 24.0, 0.0, 1.5),
    _i("Cá thu", "ca-thu", "hai_san", 205, 19.0, 0.0, 13.0, img=_meal("Mackerel")),
    _i("Cá diêu hồng", "ca-dieu-hong", "hai_san", 96, 20.0, 0.0, 1.7, aliases=["ca dieu hong", "dieu hong"]),
    _i("Tôm sú", "tom-su", "hai_san", 99, 24.0, 0.2, 0.3, aliases=["tom", "tom the"], img=_meal("Prawns")),
    _i("Mực", "muc", "hai_san", 92, 15.6, 3.1, 1.4, aliases=["muc ong", "muc la"], img=_meal("Squid")),
    _i("Nghêu", "ngheu", "hai_san", 86, 14.7, 3.6, 1.0, aliases=["ngao", "chem chep"], img=_meal("Mussels")),
    _i("Cua", "cua", "hai_san", 97, 19.0, 0.0, 1.5, aliases=["cua bien", "cua dong"]),
    # --- Trứng & đậu ---
    _i("Trứng gà", "trung-ga", "trung_dau", 155, 13.0, 1.1, 11.0, aliases=["trung"], img=_meal("Eggs")),
    _i("Trứng vịt", "trung-vit", "trung_dau", 185, 13.0, 1.5, 14.0, img=_meal("Eggs")),
    _i("Trứng cút", "trung-cut", "trung_dau", 158, 13.0, 0.4, 11.0, aliases=["trung chim cut"]),
    _i("Đậu phụ", "dau-phu", "trung_dau", 76, 8.1, 1.9, 4.8, aliases=["dau hu", "tau hu"], img=_meal("Tofu")),
    _i("Tàu hũ ky", "tau-hu-ky", "trung_dau", 480, 45.0, 12.0, 27.0, aliases=["pho truc", "vang dau"]),
    # --- Tinh bột ---
    _i("Gạo tẻ", "gao-te", "tinh_bot", 344, 7.0, 78.0, 0.7, aliases=["gao"], img=_meal("Rice")),
    _i("Gạo nếp", "gao-nep", "tinh_bot", 355, 6.8, 80.0, 0.6, aliases=["nep"], img=_meal("Rice")),
    _i("Bún tươi", "bun-tuoi", "tinh_bot", 110, 2.0, 25.0, 0.1, aliases=["bun"], img=_meal("Rice Vermicelli")),
    _i("Bánh phở", "banh-pho", "tinh_bot", 130, 2.5, 29.0, 0.2, aliases=["banh pho tuoi", "pho"], img=_meal("Rice Noodles")),
    _i("Hủ tiếu", "hu-tieu", "tinh_bot", 135, 2.6, 30.0, 0.2, aliases=["hu tieu dai"], img=_meal("Rice Noodles")),
    _i("Miến", "mien", "tinh_bot", 351, 0.1, 86.0, 0.1, aliases=["mien dong"]),
    _i("Bánh tráng", "banh-trang", "tinh_bot", 280, 4.0, 65.0, 0.5, aliases=["banh da nem", "banh trang cuon"]),
    _i("Bột năng", "bot-nang", "tinh_bot", 358, 0.2, 88.0, 0.0, aliases=["bot khoai mi", "tinh bot"], img=_meal("Corn Flour")),
    # --- Khô & khác ---
    _i("Nấm hương khô", "nam-huong-kho", "kho_khac", 296, 9.6, 64.0, 1.0, aliases=["nam dong co"], img=_meal("Shiitake Mushrooms")),
    _i("Nấm rơm", "nam-rom", "kho_khac", 22, 3.1, 3.3, 0.3, aliases=["nam rom tuoi"], img=_meal("Mushrooms")),
    _i("Nấm kim châm", "nam-kim-cham", "kho_khac", 37, 2.7, 7.8, 0.3, aliases=["nam kim cham"], img=_meal("Mushrooms")),
    _i("Mộc nhĩ", "moc-nhi", "kho_khac", 284, 9.3, 73.0, 0.7, aliases=["nam meo"]),
    _i("Lạc", "lac", "kho_khac", 567, 25.8, 16.1, 49.2, aliases=["dau phong"], img=_meal("Peanuts")),
    _i("Mè", "me", "kho_khac", 573, 17.7, 23.0, 49.7, aliases=["vung", "me rang"], img=_meal("Sesame Seed")),
    _i("Me chua", "me-chua", "kho_khac", 239, 2.8, 62.5, 0.6, aliases=["qua me", "nuoc me"], img=_meal("Tamarind Paste")),
    _i("Đậu xanh", "dau-xanh", "kho_khac", 347, 24.0, 63.0, 1.2, aliases=["dau xanh cavo", "dau xanh khong vo"]),
]
# fmt: on
