"""Spider khung cho monngonmoingay.com (công thức Việt).

CHƯA HOẠT ĐỘNG — selector giả định. Xem ghi chú ở cooky.py.
Nhiều trang công thức Việt nhúng JSON-LD schema.org/Recipe -> nên ưu tiên đọc
khối <script type="application/ld+json"> trước khi rơi về CSS selector.
"""

from __future__ import annotations

import json
from collections.abc import Iterator

from app.scraping.base import RawIngredientLine, RawRecipe, RecipeSpider
from app.scraping.normalizer import parse_ingredient_line


class MonNgonMoiNgaySpider(RecipeSpider):
    SITE = "monngonmoingay.com"
    BASE_URL = "https://monngonmoingay.com"

    SELECTORS = {
        "title": "h1.title-detail, h1",
        "ingredient_item": ".block-nguyen-lieu li, ul.nguyen-lieu li",
        "instruction_step": ".block-thuc-hien li, ol.cach-lam li",
        "jsonld": "script[type='application/ld+json']",
    }

    LISTING_URLS: tuple[str, ...] = ()

    def list_recipe_urls(self) -> Iterator[str]:
        for listing in self.LISTING_URLS:
            html = self.fetch(listing)
            tree = self.dom(html)
            for a in tree.css("a.mon-an-link, article a[href]"):
                href = a.attributes.get("href")
                if href and "/mon-" in href:
                    yield href if href.startswith("http") else f"{self.BASE_URL}{href}"

    def parse(self, html: str, url: str) -> RawRecipe:
        tree = self.dom(html)

        # 1) Thử JSON-LD schema.org/Recipe
        for script in tree.css(self.SELECTORS["jsonld"]):
            try:
                data = json.loads(script.text())
            except (json.JSONDecodeError, TypeError):
                continue
            recipe = self._find_recipe_node(data)
            if recipe:
                return self._from_jsonld(recipe, url)

        # 2) Rơi về CSS selector
        lines = [
            self._to_line(li.text(strip=True))
            for li in tree.css(self.SELECTORS["ingredient_item"])
            if li.text(strip=True)
        ]
        title_node = tree.css_first(self.SELECTORS["title"])
        steps = [li.text(strip=True) for li in tree.css(self.SELECTORS["instruction_step"])]
        return RawRecipe(
            source_url=url,
            source_site=self.SITE,
            title=title_node.text(strip=True) if title_node else "(không rõ tiêu đề)",
            instructions="\n".join(s for s in steps if s) or None,
            ingredient_lines=lines,
        )

    @staticmethod
    def _to_line(raw: str) -> RawIngredientLine:
        parsed = parse_ingredient_line(raw)
        return RawIngredientLine(
            raw_text=parsed.raw_text,
            quantity=parsed.quantity,
            unit=parsed.unit,
            name_guess=parsed.name,
        )

    @staticmethod
    def _find_recipe_node(data: object) -> dict | None:
        if isinstance(data, dict):
            types = data.get("@type")
            if types == "Recipe" or (isinstance(types, list) and "Recipe" in types):
                return data
            if "@graph" in data:
                return MonNgonMoiNgaySpider._find_recipe_node(data["@graph"])
        if isinstance(data, list):
            for item in data:
                found = MonNgonMoiNgaySpider._find_recipe_node(item)
                if found:
                    return found
        return None

    def _from_jsonld(self, node: dict, url: str) -> RawRecipe:
        raw_ingredients = node.get("recipeIngredient") or node.get("ingredients") or []
        instructions = node.get("recipeInstructions")
        if isinstance(instructions, list):
            instructions = "\n".join(
                step.get("text", "") if isinstance(step, dict) else str(step)
                for step in instructions
            )
        return RawRecipe(
            source_url=url,
            source_site=self.SITE,
            title=node.get("name") or "(không rõ tiêu đề)",
            description=node.get("description"),
            instructions=instructions or None,
            image_url=self._first_image(node.get("image")),
            ingredient_lines=[self._to_line(str(x)) for x in raw_ingredients],
        )

    @staticmethod
    def _first_image(image: object) -> str | None:
        if isinstance(image, str):
            return image
        if isinstance(image, list) and image:
            return image[0] if isinstance(image[0], str) else image[0].get("url")
        if isinstance(image, dict):
            return image.get("url")
        return None
