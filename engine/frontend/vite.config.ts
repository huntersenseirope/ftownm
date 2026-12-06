// 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  build: { outDir: "dist", sourcemap: false },
});

