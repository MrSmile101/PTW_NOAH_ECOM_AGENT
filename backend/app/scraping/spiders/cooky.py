"""Spider khung cho Cooky.vn (công thức Việt).

CHƯA HOẠT ĐỘNG — selector dưới đây là GIẢ ĐỊNH theo cấu trúc thường gặp của trang
công thức Việt (khối "Nguyên liệu" dạng <ul><li>, các bước nấu đánh số).
Khi triển khai thật: mở 1 trang công thức, kiểm tra DOM, cập nhật SELECTORS,
xác nhận robots.txt cho phép (ghi vào SOURCES.md).
"""

from __future__ import annotations

from collections.abc import Iterator

from app.scraping.base import RawIngredientLine, RawRecipe, RecipeSpider
from app.scraping.normalizer import parse_ingredient_line


class CookySpider(RecipeSpider):
    SITE = "cooky.vn"
    BASE_URL = "https://www.cooky.vn"

    SELECTORS = {
        "title": "h1.recipe-title, h1",
        "description": "div.recipe-description, meta[property='og:description']",
        "image": "meta[property='og:image']",
        "ingredient_item": "div.recipe-ingredients li, ul.ingredients li",
        "instruction_step": "div.recipe-steps li, ol.steps li",
        "servings": "span.recipe-serving, .servings",
        "time": "span.recipe-time, .cook-time",
    }

    # Trang mục lục/sitemap để lấy danh sách URL công thức. Điền khi triển khai.
    LISTING_URLS: tuple[str, ...] = ()

    def list_recipe_urls(self) -> Iterator[str]:
        for listing in self.LISTING_URLS:
            html = self.fetch(listing)
            tree = self.dom(html)
            for a in tree.css("a.recipe-card-link, a[href*='/recipe/']"):
                href = a.attributes.get("href")
                if href:
                    yield href if href.startswith("http") else f"{self.BASE_URL}{href}"

    def parse(self, html: str, url: str) -> RawRecipe:
        tree = self.dom(html)

        def text_of(selector: str) -> str | None:
            node = tree.css_first(selector)
            return node.text(strip=True) if node else None

        ingredient_lines: list[RawIngredientLine] = []
        for li in tree.css(self.SELECTORS["ingredient_item"]):
            raw = li.text(strip=True)
            if not raw:
                continue
            parsed = parse_ingredient_line(raw)
            ingredient_lines.append(
                RawIngredientLine(
                    raw_text=parsed.raw_text,
                    quantity=parsed.quantity,
                    unit=parsed.unit,
                    name_guess=parsed.name,
                )
            )

        steps = [li.text(strip=True) for li in tree.css(self.SELECTORS["instruction_step"])]

        return RawRecipe(
            source_url=url,
            source_site=self.SITE,
            title=text_of(self.SELECTORS["title"]) or "(không rõ tiêu đề)",
            description=text_of("div.recipe-description"),
            instructions="\n".join(s for s in steps if s) or None,
            ingredient_lines=ingredient_lines,
        )
