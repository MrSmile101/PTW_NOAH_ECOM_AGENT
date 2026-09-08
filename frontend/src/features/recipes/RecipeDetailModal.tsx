import { useEffect } from "react";
import { IngredientThumb } from "@/components";
import { cx, formatNumber } from "@/lib/utils";
import { useRecipe } from "./useRecipes";

interface RecipeDetailModalProps {
  recipeId: number | null;
  /** Slug nguyên liệu người dùng đang có -> đánh dấu trong danh sách. */
  ownedSlugs: Set<string>;
  onClose: () => void;
}

export function RecipeDetailModal({ recipeId, ownedSlugs, onClose }: RecipeDetailModalProps) {
  const { data, isLoading, isError } = useRecipe(recipeId);

  useEffect(() => {
    if (recipeId == null) return;
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && onClose();
    window.addEventListener("keydown", onKey);
    document.body.style.overflow = "hidden";
    return () => {
      window.removeEventListener("keydown", onKey);
      document.body.style.overflow = "";
    };
  }, [recipeId, onClose]);

  if (recipeId == null) return null;

  return (
    <div
      className="fixed inset-0 z-50 flex items-start justify-center overflow-y-auto bg-black/60 p-4 sm:p-8"
      onClick={onClose}
    >
      <div
        role="dialog"
        aria-modal="true"
        aria-label={data?.title ?? "Công thức"}
        onClick={(e) => e.stopPropagation()}
        className="w-full max-w-[720px] overflow-hidden rounded-lg border border-border-subtle bg-bg-surface"
      >
        <div className="flex items-start justify-between gap-4 border-b border-border-subtle p-4">
          <div>
            <h2 className="text-h2 text-text-primary">{data?.title ?? "Đang tải…"}</h2>
            {data?.description && (
              <p className="mt-1 text-body text-text-secondary">{data.description}</p>
            )}
          </div>
          <button
            type="button"
            onClick={onClose}
            aria-label="Đóng"
            className="rounded-sm p-1 text-text-tertiary hover:text-text-primary focus-visible:outline focus-visible:outline-2 focus-visible:outline-accent"
          >
            <svg viewBox="0 0 20 20" className="h-5 w-5" fill="none" stroke="currentColor">
              <path d="M5 5l10 10M15 5L5 15" strokeWidth="2" strokeLinecap="round" />
            </svg>
          </button>
        </div>

        <div className="max-h-[70vh] overflow-y-auto p-4">
          {isLoading && <p className="text-body text-text-secondary">Đang tải công thức…</p>}
          {isError && <p className="text-body text-danger">Không tải được công thức.</p>}

          {data && (
            <div className="space-y-6">
              {data.image_url && (
                <img
                  src={data.image_url}
                  alt=""
                  className="aspect-[16/9] w-full rounded-md object-cover"
                />
              )}

              <div className="flex flex-wrap gap-x-6 gap-y-1 text-label text-text-secondary">
                {data.prep_minutes != null && <span>⏱ {data.prep_minutes} phút</span>}
                {data.servings != null && <span>🍽 {data.servings} phần</span>}
                {data.total_kcal != null && (
                  <span className="tabnum">{formatNumber(data.total_kcal)} kcal/phần</span>
                )}
                {data.protein_g != null && (
                  <span className="tabnum">
                    P {formatNumber(data.protein_g)}g · C {formatNumber(data.carb_g ?? 0)}g · F{" "}
                    {formatNumber(data.fat_g ?? 0)}g
                  </span>
                )}
              </div>

              <section>
                <h3 className="text-overline uppercase text-text-tertiary">Nguyên liệu</h3>
                <ul className="mt-3 grid gap-2 sm:grid-cols-2">
                  {data.ingredients.map((it, idx) => {
                    const owned = it.slug != null && ownedSlugs.has(it.slug);
                    return (
                      <li
                        key={`${it.ingredient_id ?? "x"}-${idx}`}
                        className="flex items-center gap-2.5"
                      >
                        <IngredientThumb
                          name={it.name ?? it.raw_text ?? "?"}
                          imageUrl={it.image_url}
                          size="sm"
                        />
                        <span className="min-w-0 flex-1 text-body text-text-primary">
                          {it.raw_text ?? it.name}
                        </span>
                        {it.is_staple ? (
                          <span className="shrink-0 text-label text-text-tertiary">gia vị</span>
                        ) : (
                          <span
                            className={cx(
                              "shrink-0 text-label",
                              owned ? "text-success" : "text-text-tertiary",
                            )}
                          >
                            {owned ? "✓ có" : "cần mua"}
                          </span>
                        )}
                      </li>
                    );
                  })}
                </ul>
              </section>

              <section>
                <h3 className="text-overline uppercase text-text-tertiary">Cách nấu</h3>
                <ol className="mt-3 space-y-3">
                  {data.steps.map((step, i) => (
                    <li key={i} className="flex gap-3">
                      <span className="tabnum flex h-6 w-6 shrink-0 items-center justify-center rounded-pill bg-bg-inset text-label text-text-secondary">
                        {i + 1}
                      </span>
                      <span className="text-body text-text-primary">{step}</span>
                    </li>
                  ))}
                </ol>
              </section>

              {data.tips.length > 0 && (
                <section className="rounded-md border border-border-subtle bg-bg-inset p-3">
                  <h3 className="text-overline uppercase text-text-tertiary">Lưu ý</h3>
                  <ul className="mt-2 space-y-1.5">
                    {data.tips.map((tip, i) => (
                      <li key={i} className="flex gap-2 text-body text-text-secondary">
                        <span aria-hidden className="text-accent">
                          •
                        </span>
                        {tip}
                      </li>
                    ))}
                  </ul>
                </section>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
