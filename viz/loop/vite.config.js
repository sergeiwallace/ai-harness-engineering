import { fileURLToPath } from "node:url";
import { defineConfig } from "vite";

export default defineConfig({
  base: "./",
  server: {
    host: "127.0.0.1",
    port: 8731,
    strictPort: true,
  },
  preview: {
    host: "127.0.0.1",
    port: 8732,
    strictPort: true,
  },
  build: {
    outDir: fileURLToPath(new URL("../../loop-visualization/app", import.meta.url)),
    emptyOutDir: true,
    assetsDir: "assets",
  },
});
