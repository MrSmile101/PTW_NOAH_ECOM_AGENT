import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { IngredientThumb } from "../IngredientThumb";

describe("IngredientThumb", () => {
  it("hiện chữ cái đầu khi không có ảnh", () => {
    render(<IngredientThumb name="Sả" />);
    expect(screen.getByText("S")).toBeInTheDocument();
  });

  it("render <img> khi có imageUrl", () => {
    const { container } = render(
      <IngredientThumb name="Cà chua" imageUrl="https://example.com/tomato.png" />,
    );
    const img = container.querySelector("img");
    expect(img).not.toBeNull();
    expect(img?.getAttribute("src")).toBe("https://example.com/tomato.png");
  });
});
