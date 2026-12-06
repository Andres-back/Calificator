# Plan para restablecer la auditoría del frontend

**Fecha** 2026-12-05 · [Especificación](./spec.md) · [Issue #462](https://github.com/Andres-back/Calificator/issues/462)

1. Mantener React Router en la línea 7.x y actualizar `react-router-dom` a la revisión corregida. Actualizar KaTeX y usar la misma versión corregida en el renderizado Markdown, con un override limitado a KaTeX si sus integraciones todavía solicitan la línea anterior.
2. Regenerar `frontend/package-lock.json` con npm. Mantener la auditoría y los controles de CI vigentes.
3. Ejecutar la auditoría de producción, las pruebas de navegación y matemáticas, el build del frontend y las comprobaciones de gobernanza e inventario. Actualizar el inventario generado si cambia su digest.
4. Fusionar este mantenimiento con CI en verde. Actualizar la rama del PR #461 sobre `main`, repetir sus controles y publicar el «Acerca de» una vez aprobados.

## Constitución y reversión

- La actualización conserva los roles, los contratos y los datos académicos. La accesibilidad y el renderizado se verifican con las pruebas existentes. La publicación sigue el flujo de PR y `main` protegida.
- Si se detecta una regresión, mantener el despliegue pendiente y corregirla antes de fusionar. Cualquier reversión de una versión desplegada debe pasar por el flujo de revisión de `main`.
