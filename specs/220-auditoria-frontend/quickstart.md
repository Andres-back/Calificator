# Verificación del mantenimiento del frontend

Desde `frontend`, ejecutar `npm ci`, `npm audit --omit=dev --audit-level=moderate` y `npm run build`. Ejecutar también las pruebas `RouteGuards.test.tsx`, `LandingPage.test.tsx` y `brandingAssets198.test.ts`. Desde la raíz, ejecutar las pruebas de gobernanza y `python scripts/build_system_inventory.py --check`.

## Evidencia local

- `npm ci` instaló el lockfile. La auditoría de producción informó cero vulnerabilidades.
- `npm ls` confirmó React Router 7.18.7 y una sola versión de KaTeX 0.19.1, usada también por `rehype-katex` y `micromark-extension-math`.
- Pasaron 24 pruebas de rutas y portada. La cadena React Markdown, `remark-math` y `rehype-katex` renderizó fórmulas en línea y de bloque sin errores.
- El inventario conservó las 699 superficies sin deriva.
