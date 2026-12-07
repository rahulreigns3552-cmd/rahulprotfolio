import { defineConfig } from 'vite';
import { fileURLToPath, URL } from 'node:url';

export default defineConfig({
  base: './',
  server: { host: '127.0.0.1' },
  build: {
    rollupOptions: {
      input: {
        main: fileURLToPath(new URL('./index.html', import.meta.url)),
        'youtube-automation': fileURLToPath(new URL('./youtube-automation/index.html', import.meta.url)),
        'instagram-automation': fileURLToPath(new URL('./instagram-automation/index.html', import.meta.url)),
      },
    },
  },
});
