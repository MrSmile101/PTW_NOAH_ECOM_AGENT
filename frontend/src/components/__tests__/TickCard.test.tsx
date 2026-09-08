import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";
import { TickCard } from "../TickCard";

describe("TickCard", () => {
  it("hiển thị tên và meta nguyên liệu", () => {
    render(<TickCard label="Nước mắm" meta="50 kcal/100g" checked={false} onToggle={() => {}} />);
    expect(screen.getByText("Nước mắm")).toBeInTheDocument();
    expect(screen.getByText("50 kcal/100g")).toBeInTheDocument();
  });

  it("phản ánh trạng thái checked qua aria-checked", () => {
    render(<TickCard label="Sả" checked={true} onToggle={() => {}} />);
    expect(screen.getByRole("checkbox", { name: "Sả" })).toHaveAttribute("aria-checked", "true");
  });

  it("gọi onToggle với giá trị đảo khi click", async () => {
    const onToggle = vi.fn();
    render(<TickCard label="Riềng" checked={false} onToggle={onToggle} />);
    await userEvent.click(screen.getByRole("checkbox", { name: "Riềng" }));
    expect(onToggle).toHaveBeenCalledWith(true);
  });

  it("không gọi onToggle khi disabled", async () => {
    const onToggle = vi.fn();
    render(<TickCard label="Ớt" checked={false} onToggle={onToggle} disabled />);
    await userEvent.click(screen.getByRole("checkbox", { name: "Ớt" }));
    expect(onToggle).not.toHaveBeenCalled();
  });
});
