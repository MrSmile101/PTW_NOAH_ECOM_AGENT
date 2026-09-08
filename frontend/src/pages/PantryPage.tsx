import { type ReactNode, useEffect, useMemo, useRef, useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { Button, TickCard } from "@/components";
import { fetchIngredients, type Ingredient } from "@/lib/api";
import { cx } from "@/lib/utils";
import { CATEGORY_ORDER, categoryLabel } from "@/features/pantry/categories";
import { usePantry } from "@/features/pantry/usePantry";
import { useRecipeMatch } from "@/features/recipes/useRecipes";
import { RecipeCard } from "@/features/recipes/RecipeCard";
import { RecipeDetailModal } from "@/features/recipes/RecipeDetailModal";
import { stripAccents } from "@/lib/text";

export function PantryPage() {
  const { data: ingredients, isLoading, isError } = useQuery({
    queryKey: ["ingredients"],
    queryFn: fetchIngredients,
  });

  const pantry = usePantry();
  const [search, setSearch] = useState("");
  const [activeCat, setActiveCat] = useState<string | null>(null);
  const [openRecipe, setOpenRecipe] = useState<number | null>(() => {
    const raw = new URLSearchParams(window.location.search).get("open");
    const n = raw ? Number(raw) : NaN;
    return Number.isInteger(n) && n > 0 ? n : null;
  });

  const match = useRecipeMatch([...pantry.ids]);

  const byId = useMemo(
    () => new Map((ingredients ?? []).map((i) => [i.id, i])),
    [ingredients],
  );

  // Seed nhanh từ link ?have=slug1,slug2 (tiện chia sẻ "kho bếp của tôi").
  const seededRef = useRef(false);
  useEffect(() => {
    if (seededRef.current || !ingredients) return;
    const want = new URLSearchParams(window.location.search).get("have");
    if (!want) return;
    seededRef.current = true;
    const bySlug = new Map(ingredients.map((i) => [i.slug, i.id]));
    const ids = want
      .split(",")
      .map((s) => bySlug.get(s.trim()))
      .filter((x): x is number => x != null);
    if (ids.length) pantry.addMany(ids);
  }, [ingredients, pantry]);
  const ownedSlugs = useMemo(
    () => new Set([...pantry.ids].map((id) => byId.get(id)?.slug).filter((s): s is string => !!s)),
    [pantry.ids, byId],
  );

  const filtered = useMemo(() => {
    const q = stripAccents(search.trim().toLowerCase());
    return (ingredients ?? []).filter((i) => {
      if (activeCat && i.category !== activeCat) return false;
      if (!q) return true;
      const hay = stripAccents(`${i.name} ${i.aliases.join(" ")}`.toLowerCase());
      return hay.includes(q);
    });
  }, [ingredients, search, activeCat]);

  const grouped = useMemo(() => {
    const map = new Map<string, Ingredient[]>();
    for (const ing of filtered) {
      const list = map.get(ing.category);
      if (list) list.push(ing);
      else map.set(ing.category, [ing]);
    }
    return CATEGORY_ORDER.filter((c) => map.has(c)).map((c) => [c, map.get(c)!] as const);
  }, [filtered]);

  const readyCount = (match.data ?? []).filter((m) => m.missing.length === 0).length;

  return (
    <main className="mx-auto max-w-container px-5 py-12 md:py-16">
      <header className="max-w-prose">
        <p className="text-overline uppercase text-text-tertiary">NutriMatch</p>
        <h1 className="mt-2 text-display text-text-primary">
          Bếp có gì,
          <br />
          nấu được món đó.
        </h1>
        <p className="mt-4 text-body text-text-secondary">
          Tick những nguyên liệu bạn đang có. NutriMatch gợi ý món Việt nấu được ngay bên dưới,
          kèm danh sách nguyên liệu còn thiếu. Bấm vào món để xem công thức và cách nấu.
        </p>
      </header>

      {/* Kho nguyên liệu */}
      <section className="mt-12">
        <div className="flex flex-wrap items-end justify-between gap-3">
          <div>
            <h2 className="text-h2 text-text-primary">Kho nguyên liệu</h2>
            <p className="mt-1 text-body text-text-secondary">
              Đã chọn {pantry.count} nguyên liệu
              {match.data ? ` → ${match.data.length} món gợi ý` : ""}
            </p>
          </div>
          {pantry.count > 0 && (
            <Button variant="ghost" onClick={pantry.clear}>
              Xoá hết
            </Button>
          )}
        </div>

        <div className="mt-5 flex flex-col gap-3">
          <input
            type="search"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Tìm nguyên liệu… (vd: cá, rau, nước mắm)"
            className="h-10 w-full rounded-pill border border-border-subtle bg-bg-inset px-4 text-body text-text-primary placeholder:text-text-tertiary focus-visible:outline focus-visible:outline-2 focus-visible:outline-accent"
          />
          <div className="flex flex-wrap gap-2">
            <FilterPill active={activeCat === null} onClick={() => setActiveCat(null)}>
              Tất cả
            </FilterPill>
            {CATEGORY_ORDER.map((c) => (
              <FilterPill key={c} active={activeCat === c} onClick={() => setActiveCat(c)}>
                {categoryLabel(c)}
              </FilterPill>
            ))}
          </div>
        </div>

        {isLoading && <p className="mt-6 text-body text-text-secondary">Đang tải nguyên liệu…</p>}
        {isError && (
          <p className="mt-6 text-body text-danger">
            Không kết nối được API. Kiểm tra backend đang chạy ở cổng 8000.
          </p>
        )}

        <div className="mt-6 space-y-8">
          {grouped.map(([cat, items]) => (
            <div key={cat}>
              <h3 className="sticky top-0 z-10 -mx-1 bg-bg-base px-1 py-2 text-label text-text-tertiary">
                {categoryLabel(cat)}
              </h3>
              <div className="grid grid-cols-1 gap-2 sm:grid-cols-2 lg:grid-cols-3">
                {items.map((i) => (
                  <TickCard
                    key={i.id}
                    label={i.name}
                    imageUrl={i.image_url}
                    meta={
                      i.kcal_per_100g != null ? `${Math.round(i.kcal_per_100g)} kcal/100g` : undefined
                    }
                    checked={pantry.ids.has(i.id)}
                    onToggle={() => pantry.toggle(i.id)}
                  />
                ))}
              </div>
            </div>
          ))}
          {!isLoading && grouped.length === 0 && (
            <p className="text-body text-text-tertiary">Không có nguyên liệu nào khớp bộ lọc.</p>
          )}
        </div>
      </section>

      {/* Gợi ý món */}
      <section className="mt-16 scroll-mt-8" id="goi-y">
        <h2 className="text-h2 text-text-primary">Gợi ý món</h2>
        {pantry.count === 0 ? (
          <p className="mt-2 text-body text-text-secondary">
            Chọn vài nguyên liệu ở trên để xem gợi ý.
          </p>
        ) : (
          <p className="mt-2 text-body text-text-secondary">
            {match.isFetching && !match.data
              ? "Đang tìm món…"
              : `${match.data?.length ?? 0} món · ${readyCount} món đủ đồ nấu ngay`}
          </p>
        )}

        <div className="mt-6 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
          {(match.data ?? []).map((m) => (
            <RecipeCard key={m.recipe.id} match={m} onOpen={setOpenRecipe} />
          ))}
        </div>

        {pantry.count > 0 && match.data && match.data.length === 0 && (
          <p className="mt-4 text-body text-text-tertiary">
            Chưa có món nào khớp. Thử thêm nguyên liệu chính (thịt, cá, rau…).
          </p>
        )}
      </section>

      <RecipeDetailModal
        recipeId={openRecipe}
        ownedSlugs={ownedSlugs}
        onClose={() => setOpenRecipe(null)}
      />
    </main>
  );
}

function FilterPill({
  active,
  onClick,
  children,
}: {
  active: boolean;
  onClick: () => void;
  children: ReactNode;
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      className={cx(
        "rounded-pill border px-3 py-1 text-label transition-colors duration-150",
        "focus-visible:outline focus-visible:outline-2 focus-visible:outline-accent",
        active
          ? "border-accent bg-accent text-accent-fg"
          : "border-border-subtle bg-bg-surface text-text-secondary hover:border-border-strong",
      )}
    >
      {children}
    </button>
  );
}
