import { describe, expect, it } from "vitest";
import { cx, formatKcalDelta, formatNumber } from "./utils";

describe("cx", () => {
  it("bỏ giá trị falsy và ghép phần còn lại", () => {
    expect(cx("a", false, null, undefined, "b")).toBe("a b");
  });
});

describe("formatNumber", () => {
  it("phân cách nghìn kiểu vi-VN", () => {
    expect(formatNumber(1780)).toBe("1.780");
  });
});

describe("formatKcalDelta", () => {
  it("dùng dấu trừ cho thâm hụt", () => {
    expect(formatKcalDelta(-320)).toBe("−320 kcal");
  });
  it("dùng dấu cộng cho thặng dư", () => {
    expect(formatKcalDelta(150)).toBe("+150 kcal");
  });
});
