import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import { VitePWA } from 'vite-plugin-pwa';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

export default defineConfig({
  plugins: [
    react(),
    VitePWA({
      registerType: 'autoUpdate',
      includeAssets: ['favicon.ico', 'robots.txt'],
      manifest: {
        name: 'TFN Sandbox',
        short_name: 'TFN Sandbox',
        description: 'Task Force Null - Try Before Install. Run TFN missions instantly in your browser.',
        theme_color: '#1a1a2e',
        background_color: '#0d0d1a',
        display: 'standalone',
        orientation: 'portrait-primary',
        scope: '/sandbox/',
        start_url: '/sandbox/',
        icons: [
          {
            src: '/icon-192.png',
            sizes: '192x192',
            type: 'image/png',
            purpose: 'any maskable'
          },
          {
            src: '/icon-512.png',
            sizes: '512x512',
            type: 'image/png',
            purpose: 'any maskable'
          }
        ],
        categories: ['developer', 'productivity'],
        shortcuts: [
          {
            name: 'Ship API',
            short_name: 'API',
            description: 'Build and deploy a REST API',
            url: '/sandbox/?mission=api-integration',
            icons: [{ src: '/icon-192.png', sizes: '192x192' }]
          },
          {
            name: 'Security Audit',
            short_name: 'Security',
            description: 'Run a security audit on a codebase',
            url: '/sandbox/?mission=security-audit',
            icons: [{ src: '/icon-192.png', sizes: '192x192' }]
          },
          {
            name: 'Research Sprint',
            short_name: 'Research',
            description: 'Rapid intelligence gathering',
            url: '/sandbox/?mission=research-sprint',
            icons: [{ src: '/icon-192.png', sizes: '192x192' }]
          }
        ]
      },
      workbox: {
        globPatterns: ['**/*.{js,css,html,ico,png,svg,woff2}'],
        runtimeCaching: [
          {
            urlPattern: /^https:\/\/fonts\.googleapis\.com\/.*/i,
            handler: 'CacheFirst',
            options: {
              cacheName: 'google-fonts-cache',
              expiration: {
                maxEntries: 10,
                maxAgeSeconds: 60 * 60 * 24 * 365
              },
              cacheableResponse: {
                statuses: [0, 200]
              }
            }
          },
          {
            urlPattern: /^https:\/\/fonts\.gstatic\.com\/.*/i,
            handler: 'CacheFirst',
            options: {
              cacheName: 'gstatic-fonts-cache',
              expiration: {
                maxEntries: 10,
                maxAgeSeconds: 60 * 60 * 24 * 365
              },
              cacheableResponse: {
                statuses: [0, 200]
              }
            }
          },
          {
            urlPattern: /^https:\/\/cdn\.webcontainer\.io\/.*/i,
            handler: 'CacheFirst',
            options: {
              cacheName: 'webcontainer-cache',
              expiration: {
                maxEntries: 50,
                maxAgeSeconds: 60 * 60 * 24 * 30
              },
              cacheableResponse: {
                statuses: [0, 200]
              }
            }
          }
        ],
        maximumFileSizeToCacheInBytes: 50 * 1024 * 1024
      }
    })
  ],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src')
    }
  },
  build: {
    target: 'esnext',
    outDir: 'dist',
    sourcemap: true,
    rollupOptions: {
      output: {
        manualChunks: {
          'webcontainer': ['@webcontainer/api'],
          'vendor': ['react', 'react-dom', 'yaml', 'uuid']
        }
      }
    },
    chunkSizeWarningLimit: 1000
  },
  server: {
    port: 5173,
    headers: {
      'Cross-Origin-Opener-Policy': 'same-origin',
      'Cross-Origin-Embedder-Policy': 'require-corp'
    }
  },
  optimizeDeps: {
    exclude: ['@webcontainer/api'],
    include: ['yaml', 'uuid']
  },
  define: {
    global: 'globalThis'
  }
});