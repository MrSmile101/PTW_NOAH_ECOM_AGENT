import { createBrowserRouter, Navigate, RouterProvider } from "react-router-dom";
import { PantryPage } from "@/pages/PantryPage";
import { DemoPage } from "@/pages/DemoPage";

const router = createBrowserRouter([
  { path: "/", element: <PantryPage /> },
  { path: "/pantry", element: <Navigate to="/" replace /> },
  { path: "/demo", element: <DemoPage /> }, // showcase design system (§3 claude.md)
  { path: "*", element: <Navigate to="/" replace /> },
]);

export function AppRouter() {
  return <RouterProvider router={router} />;
}
