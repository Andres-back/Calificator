# Tareas del «Acerca de» de XCalificator

## Preparación

- [X] T001 Registrar el issue, la especificación y el plan. Registrar la spec en `specs/README.md` y en `tests/spec_governance/test_spec_baseline.py`.

## Historia 1 — Consultar el origen y los créditos

- [X] T002 Agregar el enlace y la región de destino en `frontend/src/modules/auth/LandingPage.tsx`. (FR-001)
- [X] T003 Incorporar el contexto, los enlaces institucionales y los dos logos en `LandingPage.tsx` y `frontend/src/assets/branding/`. (FR-002)
- [X] T004 Mostrar a los autores y al asesor bajo sus roles en `LandingPage.tsx`. (FR-003)
- [X] T005 Mantener el enlace visible en una pantalla estrecha y adaptar la disposición de la sección y los logos a ambos temas. (FR-004)

## Validación

- [X] T006 Cubrir el destino del enlace, los logos y los créditos en `frontend/src/modules/auth/LandingPage.test.tsx`. (FR-001, FR-002, FR-003)
- [X] T007 Verificar el recorrido por teclado, la presentación en celular y escritorio y la compilación. Registrar la evidencia en `quickstart.md`. (FR-001, FR-002, FR-003, FR-004)
- [X] T008 Comprobar la cobertura entre spec, plan, tareas e implementación, actualizar el inventario generado y ejecutar sus verificaciones y las de gobernanza.
- [X] T009 Compilar ambos logos con URLs versionadas por contenido para evitar las respuestas 404 que Cloudflare conservó durante la publicación inicial. [Issue #464](https://github.com/Andres-back/Calificator/issues/464). (FR-002)

## Dependencias

Las fuentes y los créditos definidos en T001 se aplican en T002–T005. T006–T008 validan ese alcance antes de la revisión del PR.
