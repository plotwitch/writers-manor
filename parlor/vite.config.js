import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    strictPort: true,
    proxy: {
      '/token': {
        target: 'https://web-production-06dfb.up.railway.app',
        changeOrigin: true,
      },
      '/state': {
        target: 'https://web-production-06dfb.up.railway.app',
        changeOrigin: true,
      },
      '/functions': {
        target: 'https://web-production-06dfb.up.railway.app',
        changeOrigin: true,
      },
    },
  },
})
