import { useCallback, useEffect, useState } from "react";

const STORAGE_KEY = "nutrimatch.pantry.v1";

function load(): number[] {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed.filter((x): x is number => typeof x === "number") : [];
  } catch {
    return [];
  }
}

/** Tập nguyên liệu người dùng đang có, lưu ở localStorage (per-viewer). */
export function usePantry() {
  const [ids, setIds] = useState<Set<number>>(() => new Set(load()));

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify([...ids]));
    } catch {
      /* private mode — bỏ qua */
    }
  }, [ids]);

  const toggle = useCallback((id: number) => {
    setIds((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  }, []);

  const clear = useCallback(() => setIds(new Set()), []);

  /** Thêm nhiều id cùng lúc (dùng khi seed từ link ?have=…). */
  const addMany = useCallback((newIds: number[]) => {
    setIds((prev) => {
      if (newIds.every((id) => prev.has(id))) return prev;
      return new Set([...prev, ...newIds]);
    });
  }, []);

  return { ids, toggle, clear, addMany, count: ids.size };
}
