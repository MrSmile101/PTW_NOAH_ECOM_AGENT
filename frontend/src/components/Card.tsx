import { type HTMLAttributes, type ReactNode } from "react";
import { cx } from "@/lib/utils";

interface CardProps extends Omit<HTMLAttributes<HTMLDivElement>, "title"> {
  /** Tiêu đề ngắn (H3). */
  title?: ReactNode;
  /** Dòng mô tả phụ, màu text-secondary. */
  description?: ReactNode;
  /** Nội dung bổ sung dưới phần mô tả (thumbnail, meta, chip...). */
  children?: ReactNode;
}

/**
 * Khối thông tin gọn — bám cách xếp card trong file tham chiếu (§3.4 claude.md):
 * tiêu đề + mô tả ngắn + nội dung, viền mảnh, bo góc md, nền surface.
 */
export function Card({ title, description, children, className, ...props }: CardProps) {
  return (
    <div
      className={cx(
        "rounded-md border border-border-subtle bg-bg-surface p-4",
        "transition-colors duration-150 ease-out-soft",
        className,
      )}
      {...props}
    >
      {title != null && <h3 className="text-h3 text-text-primary">{title}</h3>}
      {description != null && (
        <p className="mt-1 text-body text-text-secondary">{description}</p>
      )}
      {children != null && <div className={cx(title != null && "mt-3")}>{children}</div>}
    </div>
  );
}
