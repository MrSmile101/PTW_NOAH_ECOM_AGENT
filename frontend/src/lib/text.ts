// U+0300–U+036F: dấu thanh/dấu phụ tách ra sau khi normalize("NFD")
const COMBINING_MARKS = new RegExp("[\\u0300-\\u036f]", "g");

/** Bỏ dấu tiếng Việt để tìm kiếm không phân biệt dấu ("ca" khớp "cá", "cà"). */
export function stripAccents(input: string): string {
  return input
    .normalize("NFD")
    .replace(COMBINING_MARKS, "")
    .replace(/đ/g, "d")
    .replace(/Đ/g, "D");
}
