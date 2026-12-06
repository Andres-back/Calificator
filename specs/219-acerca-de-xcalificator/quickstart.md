# Verificación de la Spec 219

1. Desde `frontend`, ejecutar `npm run build` y `npm run preview`.
2. Abrir la portada sin sesión y usar `Tab` hasta «Acerca de». Presionar `Enter` y comprobar que se muestra el título de la sección.
3. Confirmar que se ven ambos logos, que los enlaces corresponden a UniPutumayo y VirtuaLab y que el equipo distingue a los autores del asesor. Repetir en móvil y escritorio, en claro y oscuro.
4. Ejecutar `npm run test:run -- src/modules/auth/LandingPage.test.tsx src/modules/auth/brandingAssets198.test.ts` y `npx eslint src/modules/auth/LandingPage.tsx src/modules/auth/LandingPage.test.tsx` desde `frontend`.
5. Desde la raíz, ejecutar `python -m pytest tests/spec_governance -q` y `python scripts/build_system_inventory.py --check`.

## Evidencia local del 4 de diciembre de 2026

- La compilación, ESLint en los archivos editados y las seis pruebas de portada e ilustraciones pasaron.
- Playwright con Edge verificó que se puede alcanzar y activar el enlace con teclado a 384 y 1280 px. El enlace mide al menos 44 × 44 px y lleva al título de la sección.
- En los dos anchos y ambos temas cargaron los dos PNG y se verificaron los dos destinos institucionales. La portada no tuvo desplazamiento horizontal. Las cuatro capturas se revisaron localmente.
- Convergencia. Los cuatro requisitos tienen implementación y evidencia local. La prueba de portada también verifica que la entrada instalada siga redirigiendo a `/app`.

## Comprobación de los logos en producción

- El issue [#464](https://github.com/Andres-back/Calificator/issues/464) registró dos respuestas 404 cacheadas por Cloudflare durante la publicación inicial. Los PNG ahora se importan desde el código de la portada y la compilación les asigna nombres con hash.
- Comprobar que existen `dist/assets/uniputumayo-*.png` y `dist/assets/virtualab-*.png`. Después del despliegue abrir «Acerca de» en la portada pública y verificar que el navegador carga las dos imágenes.
