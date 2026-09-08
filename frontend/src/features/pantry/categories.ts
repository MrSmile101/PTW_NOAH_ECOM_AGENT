/** Nhãn tiếng Việt + thứ tự hiển thị cho danh mục nguyên liệu (khớp app/db/models.py). */
export const CATEGORY_LABELS: Record<string, string> = {
  gia_vi_nuoc_cham: "Gia vị & nước chấm",
  gia_vi_tuoi: "Gia vị tươi",
  rau_la: "Rau lá & rau thơm",
  cu_qua: "Củ quả",
  thit: "Thịt",
  hai_san: "Hải sản",
  trung_dau: "Trứng & đậu",
  tinh_bot: "Tinh bột",
  kho_khac: "Đồ khô & khác",
};

export const CATEGORY_ORDER = Object.keys(CATEGORY_LABELS);

export function categoryLabel(key: string): string {
  return CATEGORY_LABELS[key] ?? key;
}
