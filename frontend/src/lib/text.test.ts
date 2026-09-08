import { describe, expect, it } from "vitest";
import { stripAccents } from "./text";

describe("stripAccents", () => {
  it("bỏ dấu thanh tiếng Việt", () => {
    expect(stripAccents("cá lóc")).toBe("ca loc");
    expect(stripAccents("nước mắm")).toBe("nuoc mam");
  });

  it("chuyển đ/Đ thành d/D", () => {
    expect(stripAccents("đậu bắp")).toBe("dau bap");
    expect(stripAccents("Đường")).toBe("Duong");
  });

  it("giữ nguyên chữ không dấu", () => {
    expect(stripAccents("tofu 123")).toBe("tofu 123");
  });
});
