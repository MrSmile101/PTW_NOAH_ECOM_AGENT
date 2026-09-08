/** Ghép className có điều kiện, bỏ giá trị rỗng. */
export function cx(...parts: Array<string | false | null | undefined>): string {
  return parts.filter(Boolean).join(" ");
}

/** Định dạng số kiểu Việt Nam (dấu chấm phân cách nghìn). */
export function formatNumber(value: number): string {
  return new Intl.NumberFormat("vi-VN").format(value);
}

/** Hiển thị delta calo: "−320 kcal" / "+150 kcal". */
export function formatKcalDelta(delta: number): string {
  const sign = delta < 0 ? "−" : "+";
  return `${sign}${formatNumber(Math.abs(Math.round(delta)))} kcal`;
}
