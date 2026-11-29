// @ts-check
import { defineConfig } from "astro/config";
import tailwindcss from "@tailwindcss/vite";

export default defineConfig({
  site: "https://ralfseger.github.io",
  trailingSlash: "ignore",
  image: { responsiveStyles: false },
  vite: { plugins: [tailwindcss()] },
});
