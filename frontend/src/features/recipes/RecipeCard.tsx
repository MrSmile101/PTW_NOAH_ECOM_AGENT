import type { RecipeMatch } from "@/lib/api";
import { cx, formatNumber } from "@/lib/utils";

interface RecipeCardProps {
  match: RecipeMatch;
  onOpen: (id: number) => void;
}

export function RecipeCard({ match, onOpen }: RecipeCardProps) {
  const { recipe, matched, total, missing } = match;
  const ready = missing.length === 0;

  return (
    <button
      type="button"
      onClick={() => onOpen(recipe.id)}
      className={cx(
        "group flex flex-col overflow-hidden rounded-md border border-border-subtle bg-bg-surface text-left",
        "transition-[border-color,transform] duration-150 ease-out-soft hover:border-border-strong active:scale-[0.99]",
        "focus-visible:outline focus-visible:outline-2 focus-visible:outline-accent",
      )}
    >
      <div className="aspect-[16/10] w-full overflow-hidden bg-bg-inset">
        {recipe.image_url ? (
          <img
            src={recipe.image_url}
            alt=""
            loading="lazy"
            className="h-full w-full object-cover transition-transform duration-300 group-hover:scale-105"
          />
        ) : (
          <div className="flex h-full w-full items-center justify-center px-4 text-center text-h3 text-text-tertiary">
            {recipe.title}
          </div>
        )}
      </div>

      <div className="flex flex-1 flex-col gap-2 p-3">
        <h3 className="text-h3 text-text-primary">{recipe.title}</h3>

        <p className="text-label text-text-tertiary">
          {[
            recipe.prep_minutes != null && `${recipe.prep_minutes} phút`,
            recipe.total_kcal != null && `${formatNumber(recipe.total_kcal)} kcal/phần`,
            recipe.servings != null && `${recipe.servings} phần`,
          ]
            .filter(Boolean)
            .join(" · ")}
        </p>

        <div className="mt-auto flex flex-wrap items-center gap-2 pt-1">
          <span
            className={cx(
              "inline-flex items-center gap-1 rounded-pill bg-bg-inset px-2.5 py-1 text-label",
              ready ? "text-success" : "text-text-secondary",
            )}
          >
            {ready ? "● Đủ đồ" : `Thiếu ${missing.length}`}
          </span>
          <span className="text-label text-text-tertiary">
            khớp {matched}/{total} nguyên liệu chính
          </span>
        </div>

        {!ready && (
          <p className="truncate text-label text-text-tertiary">
            Cần mua: {missing.map((m) => m.name).join(", ")}
          </p>
        )}
      </div>
    </button>
  );
}
