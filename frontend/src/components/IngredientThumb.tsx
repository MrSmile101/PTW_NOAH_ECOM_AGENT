import { useState } from "react";
import { cx } from "@/lib/utils";

interface IngredientThumbProps {
  name: string;
  imageUrl?: string | null;
  size?: "sm" | "md";
  className?: string;
}

/** Ảnh minh hoạ nguyên liệu; lỗi tải -> hiện chữ cái đầu trên nền màu. */
export function IngredientThumb({ name, imageUrl, size = "md", className }: IngredientThumbProps) {
  const [failed, setFailed] = useState(false);
  const box = size === "sm" ? "h-8 w-8" : "h-11 w-11";

  if (!imageUrl || failed) {
    return (
      <span
        aria-hidden
        className={cx(
          box,
          "flex shrink-0 items-center justify-center rounded-sm bg-bg-inset",
          "text-label font-semibold text-text-tertiary",
          className,
        )}
      >
        {name.trim().charAt(0).toUpperCase()}
      </span>
    );
  }

  return (
    <img
      src={imageUrl}
      alt=""
      loading="lazy"
      onError={() => setFailed(true)}
      className={cx(box, "shrink-0 rounded-sm bg-white object-cover", className)}
    />
  );
}
