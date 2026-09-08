import { useQuery } from "@tanstack/react-query";
import { fetchRecipe, matchRecipes } from "@/lib/api";

/** Gợi ý món từ tập nguyên liệu đang chọn. Chạy lại mỗi khi tập thay đổi. */
export function useRecipeMatch(ingredientIds: number[]) {
  const key = [...ingredientIds].sort((a, b) => a - b);
  return useQuery({
    queryKey: ["recipe-match", key],
    queryFn: () => matchRecipes(key),
    enabled: key.length > 0,
    placeholderData: (prev) => prev,
  });
}

export function useRecipe(id: number | null) {
  return useQuery({
    queryKey: ["recipe", id],
    queryFn: () => fetchRecipe(id as number),
    enabled: id != null,
  });
}
