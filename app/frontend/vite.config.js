import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";

export default defineConfig({
  plugins: [
    react(),
    tailwindcss(),
  ],
  server: {
    host: true,       // nécessaire pour exposer Vite hors du container Docker
    port: 5173,
    proxy: {
      // Redirige les appels /api vers le backend (évite les problèmes DNS/CORS en Docker)
      "/api": {
        target: process.env.VITE_BACKEND_URL || "http://localhost:8000",
        changeOrigin: true,
      },
    },
  },
});