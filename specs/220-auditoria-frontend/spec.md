# Especificación de la actualización de dependencias del frontend

**Rama** `codex/220-auditoria-frontend` · **Creada** 2026-12-05 · **Issue** [#462](https://github.com/Andres-back/Calificator/issues/462)

## Escenario y aceptación

1. **Dado** el frontend instalado desde el lockfile, **cuando** CI audita sus dependencias de producción, **entonces** no encuentra hallazgos moderados o superiores en React Router ni KaTeX.
2. **Dados** la portada pública y los enlaces de la aplicación, **cuando** el visitante o usuario navega, **entonces** las rutas y sus controles de acceso mantienen el comportamiento existente.
3. **Dada** una fórmula en el contenido Markdown, **cuando** la plataforma la presenta al usuario, **entonces** se renderiza con sus estilos y fuentes.

## Requisitos

- **FR-001**. Actualizar React Router y las copias directas y transitivas de KaTeX a versiones corregidas.
- **FR-002**. Conservar los contratos de navegación y el renderizado matemático.
- **FR-003**. Validar la instalación exacta del lockfile, la auditoría de producción y la compilación con los controles existentes de CI.

## Criterio de éxito

- La auditoría de CI pasa con el nivel de severidad vigente y las pruebas de navegación y matemáticas siguen en verde.

## Alcance

- Mantenimiento del frontend. No hay cambios visuales deliberados, migraciones, cambios de API ni permisos nuevos. El PR #461 mantiene la responsabilidad por el «Acerca de».
