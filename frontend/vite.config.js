import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    proxy: {
      '/users': { target: 'http://127.0.0.1:8000', changeOrigin: true },
      '/admin': { target: 'http://127.0.0.1:8000', changeOrigin: true },
      '/get_new_chat': { target: 'http://127.0.0.1:8000', changeOrigin: true },
      '/get_chat': { target: 'http://127.0.0.1:8000', changeOrigin: true },
      '/delete_chat': { target: 'http://127.0.0.1:8000', changeOrigin: true },
      '/list_chats': { target: 'http://127.0.0.1:8000', changeOrigin: true },
      '/response': { target: 'http://127.0.0.1:8000', changeOrigin: true },
    },
  },
})
