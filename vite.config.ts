import { defineConfig } from 'vitest/config'
import react from '@vitejs/plugin-react'
import { VitePWA } from 'vite-plugin-pwa'

// Progresul (IndexedDB) este legat de port, deci porturile sunt fixe.
export default defineConfig({
  base: './',
  plugins: [
    react(),
    VitePWA({
      registerType: 'autoUpdate',
      workbox: { globPatterns: ['**/*.{js,css,html,woff2,svg}'], maximumFileSizeToCacheInBytes: 5_000_000 },
      manifest: {
        name: 'Învățare FMI', short_name: 'Învățare', lang: 'ro', display: 'standalone',
        background_color: '#11110f', theme_color: '#11110f',
        icons: [{ src: 'icon.svg', sizes: 'any', type: 'image/svg+xml' }],
      },
    }),
  ],
  server: { port: 5174, strictPort: true },
  preview: { port: 5173, strictPort: true },
  test: { environment: 'node', include: ['tests/**/*.test.ts'] },
})
