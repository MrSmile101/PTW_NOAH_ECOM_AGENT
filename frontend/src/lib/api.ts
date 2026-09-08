/**
 * API client mỏng. Dev: Vite proxy /api -> http://localhost:8000 (xem vite.config.ts).
 * Prod: đặt VITE_API_BASE_URL.
 */
const BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "/api";

export class ApiError extends Error {
  constructor(
    public status: number,
    message: string,
  ) {
    super(message);
    this.name = "ApiError";
  }
}

export async function apiGet<T>(path: string): Promise<T> {
  const res = await fetch(`${BASE_URL}${path}`, {
    headers: { Accept: "application/json" },
  });
  if (!res.ok) {
    throw new ApiError(res.status, `GET ${path} thất bại (${res.status})`);
  }
  return res.json() as Promise<T>;
}

export async function apiSend<T>(
  method: "POST" | "PUT" | "PATCH" | "DELETE",
  path: string,
  body?: unknown,
): Promise<T> {
  const res = await fetch(`${BASE_URL}${path}`, {
    method,
    headers: { "Content-Type": "application/json", Accept: "application/json" },
    body: body === undefined ? undefined : JSON.stringify(body),
  });
  if (!res.ok) {
    throw new ApiError(res.status, `${method} ${path} thất bại (${res.status})`);
  }
  return res.json() as Promise<T>;
}

// --- Types ---

export interface Ingredient {
  id: number;
  name: string;
  slug: string;
  category: string;
  aliases: string[];
  is_staple: boolean;
  image_url: string | null;
  kcal_per_100g: number | null;
  protein_per_100g: number | null;
  carb_per_100g: number | null;
  fat_per_100g: number | null;
}

export interface IngredientMini {
  id: number;
  name: string;
  slug: string;
  image_url: string | null;
}

export interface RecipeSummary {
  id: number;
  title: string;
  description: string | null;
  image_url: string | null;
  servings: number | null;
  prep_minutes: number | null;
  total_kcal: number | null;
}

export interface RecipeMatch {
  recipe: RecipeSummary;
  total: number;
  matched: number;
  coverage: number;
  missing: IngredientMini[];
}

export interface RecipeIngredientLine {
  ingredient_id: number | null;
  name: string | null;
  slug: string | null;
  image_url: string | null;
  is_staple: boolean;
  quantity: number | null;
  unit: string | null;
  raw_text: string | null;
}

export interface RecipeDetail extends RecipeSummary {
  protein_g: number | null;
  carb_g: number | null;
  fat_g: number | null;
  steps: string[];
  tips: string[];
  ingredients: RecipeIngredientLine[];
}

// --- Endpoints ---

export const fetchIngredients = () => apiGet<Ingredient[]>("/ingredients?limit=500");

export const matchRecipes = (ingredientIds: number[]) =>
  apiSend<RecipeMatch[]>("POST", "/recipes/match", {
    ingredient_ids: ingredientIds,
    limit: 30,
  });

export const fetchRecipe = (id: number) => apiGet<RecipeDetail>(`/recipes/${id}`);
