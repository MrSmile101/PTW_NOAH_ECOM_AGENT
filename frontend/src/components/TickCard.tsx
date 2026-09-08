import { cx } from "@/lib/utils";
import { IngredientThumb } from "./IngredientThumb";

interface TickCardProps {
  /** Tên nguyên liệu, ví dụ "Nước mắm". */
  label: string;
  /** Meta nhỏ: "40 kcal/100g" hoặc "trong tủ lạnh". */
  meta?: string;
  imageUrl?: string | null;
  checked: boolean;
  onToggle: (next: boolean) => void;
  disabled?: boolean;
}

/**
 * Ô tick nguyên liệu — compact, toàn card là hit target, thao tác được bằng bàn phím.
 * Trạng thái tick giữ tinh tế: viền + dấu check màu tick-on, KHÔNG đổ màu accent toàn card (§3.4).
 */
export function TickCard({ label, meta, imageUrl, checked, onToggle, disabled }: TickCardProps) {
  return (
    <button
      type="button"
      role="checkbox"
      aria-checked={checked}
      aria-label={label}
      disabled={disabled}
      onClick={() => onToggle(!checked)}
      className={cx(
        "flex w-full items-center gap-3 rounded-md border p-2.5 text-left",
        "transition-[border-color,background-color,transform] duration-150 ease-out-soft",
        "active:scale-[0.98] disabled:opacity-50 disabled:pointer-events-none",
        "focus-visible:outline focus-visible:outline-2 focus-visible:outline-accent",
        checked
          ? "border-tick-on bg-bg-surface-2"
          : "border-border-subtle bg-bg-surface hover:border-border-strong",
      )}
    >
      <IngredientThumb name={label} imageUrl={imageUrl} />

      <span className="min-w-0 flex-1">
        <span className="block truncate text-body text-text-primary">{label}</span>
        {meta && <span className="block truncate text-label text-text-tertiary">{meta}</span>}
      </span>

      <span
        aria-hidden
        className={cx(
          "flex h-5 w-5 shrink-0 items-center justify-center rounded-sm border",
          checked ? "border-tick-on text-tick-on" : "border-border-strong text-transparent",
        )}
      >
        <svg viewBox="0 0 16 16" className="h-3.5 w-3.5" fill="none" stroke="currentColor">
          <path
            d="M3 8.5l3.5 3.5L13 4"
            strokeWidth="2"
            strokeLinecap="round"
            strokeLinejoin="round"
          />
        </svg>
      </span>
    </button>
  );
}
