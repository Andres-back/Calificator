# Plan para el «Acerca de» de XCalificator

**Rama** `codex/219-acerca-de-xcalificator` · **Fecha** 2026-12-04 · **Spec** [spec.md](./spec.md) · **Issue** [#460](https://github.com/Andres-back/Calificator/issues/460)

## Resumen

Integrar el contexto académico como sección de la portada. El enlace del encabezado usa un ancla nativa y la sección contiene los logos, las descripciones institucionales y los créditos por rol.

## Contexto técnico

| Área | Implementación |
| --- | --- |
| Interfaz | React, TypeScript y clases de Tailwind existentes en la portada. |
| Recursos | Dos PNG con dimensiones y texto alternativo. Vite incorpora el hash del contenido en sus URLs para evitar que el navegador o el CDN reutilicen una respuesta anterior. |
| Persistencia | Contenido estático del frontend. |
| Pruebas | Prueba de regresión en Vitest, compilación, lint de los archivos afectados y navegación en navegador. |
| Plataforma | Portada pública en navegador. La entrada de la aplicación instalada conserva su redirección a `/app`. |

## Verificación de la constitución

- Roles y datos. La sección es pública y contiene únicamente créditos académicos solicitados e información institucional pública.
- Integridad. La intervención se limita a la presentación de la portada. La revisión docente y la publicación de calificaciones conservan su flujo.
- Accesibilidad. Encabezado semántico, región con nombre, enlace nativo, foco visible y logos sobre fondo blanco en ambos temas.
- Gobernanza. Issue, rama `codex/`, revisión de especificación y plan, pruebas y PR antes de integrar en `main`.

## Estructura del proyecto

- `frontend/src/modules/auth/LandingPage.tsx` contiene el enlace y la sección.
- `frontend/src/assets/branding/` contiene los dos logos.
- `frontend/src/modules/auth/LandingPage.test.tsx` verifica el destino, los logos y los créditos.
- `specs/README.md` y `tests/spec_governance/test_spec_baseline.py` incorporan la especificación al índice y a la línea base.

## Validación visual y reversión

- Comprobar «Acerca de» con teclado, medir el enlace en 384 px, confirmar que ambos logos cargan y revisar claro/oscuro en 384 px y escritorio.
- Verificar que «Ingresar» y «Crear cuenta» sigan visibles y que las rutas de entrada instalada y pública pasen sus pruebas.
- Para revertir la publicación, revertir el commit del PR y reconstruir el frontend desde `main`.
