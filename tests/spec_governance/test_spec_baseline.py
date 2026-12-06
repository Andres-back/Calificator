import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ALL_SPECS = {
    "001-adopt-spec-kit",
    "002-arquitectura-roles-seguridad",
    "003-usuarios-materias-matriculas",
    "004-dba-asistencia-curriculo",
    "005-evaluaciones",
    "006-recursos-actividades",
    "007-entregas-estudiante",
    "008-calificaciones",
    "009-xali-rag-refuerzos",
    "010-presentaciones-imagenes",
    "011-reportes-analitica-impacto",
    "012-ia-jobs-produccion",
    "013-inventario-tecnico-exhaustivo",
    "014-alinear-autorizacion-superficies",
    "016-calificacion-explicable",
    "020-deepseek-vision",
    "017-decoracion-frontend",
    "018-recursos-calificacion-fluida",
    "021-configuracion-ia-docente",
    "022-recuperar-trabajos-ia",
    "023-calificacion-vision-rapida",
    "024-landing-publica-mapas",
    "025-recuperar-contrasena",
    "026-perfeccionar-recursos",
    "027-listas-botones-personalizados",
    "028-pulir-navegacion-presentaciones",
    "029-roles-permisos-modulares",
    "030-identidad-seo",
    "031-acelerar-pipelines-ia",
    "032-calificacion-impacto-docente",
    "033-centro-calificacion",
    "034-administracion-herramientas-ia",
    "035-modelos-dinamicos-api",
    "036-ollama-cloud-vision-fallback",
    "037-stabilize-backend-quality",
    "038-backend-hygiene",
    "039-modularizar-evidencia",
    "040-modularizar-cola-calificaciones",
    "041-estabilizar-e2e-multihoja",
    "043-corregir-scroll-navegacion",
    "043-flujo-docente-movil",
    "044-opencode-session",
    "045-rag-grading-fallback",
    "046-qwen-embeddings",
    "047-retroalimentacion-formativa",
    "048-retroalimentacion-animada",
    "049-reparar-npm-audit",
    "050-revision-por-excepciones",
    "051-nota-desglose-autoridad",
    "052-glm-independent-review",
    "053-fix-ai-stage-capabilities",
    "054-fix-digitalization-review-signals",
    "055-fast-json-routing",
    "056-avoid-redundant-arbitration",
    "057-drawn-answer-evidence",
    "058-grade-sum-review",
    "059-verifier-component-contract",
    "060-admin-grading-route-clarity",
    "061-importar-estudiantes-lista",
    "062-multimodal-grader-verifier",
    "063-mobile-grade-digitization",
    "064-matricular-todos",
    "064-calidad-imagen-claves",
    "065-retirar-foto-enviada",
    "067-privacidad-legal",
    "068-rutas-legales-publicas",
    "069-recuperar-respuestas-manuscritas",
    "070-calibrar-comprension-verificador",
    "071-respuesta-abierta-literal",
    "072-clave-literal-pregunta-quien",
    "073-fragmento-literal-respuesta-abierta",
    "074-optimizar-frontend",
    "074-aislar-flujo-estudiante",
    "075-revision-docente-compacta",
    "077-qwen-fast-verification",
    "078-asistencia-libro-notas",
    "079-captura-docente-directa",
    "080-evaluaciones-criterios-movil",
    "081-evaluacion-vista-word",
    "083-rag-preflight",
    "084-docente-mobile-first",
    "085-asistencia-autoguardado",
    "086-embedding-admin-check",
    "087-calificacion-clara",
    "088-revision-amplia",
    "089-inicio-docente-movil",
    "090-accesos-notas-exportacion",
    "091-estudiante-recursos-resultados",
    "092-boletin-mosaico",
    "093-recursos-vista-docente",
    "094-revision-docente-simple",
    "095-flujo-docente-ligero",
    "096-evaluacion-dos-pantallas",
    "097-escritura-docente-movil",
    "099-revision-docente-enfocada",
    "100-feedback-demo-movil",
    "101-digitalizacion-visual-completa",
    "102-camara-visor-completo",
    "103-camaras-iconos-admin",
    "104-xali-docente-visual",
    "105-materia-movil-cola",
    "106-recursos-vista-clara",
    "107-retroalimentacion-familiar",
    "109-encuesta-envio-seguro",
    "110-encuestas-crud",
    "112-evaluacion-multipagina",
    "113-digitalizacion-documento-completo",
    "114-recalificar-evidencia",
    "116-api-modelos-configurables",
    "117-foto-entrega-completa",
    "118-calificacion-salida-completa",
    "119-calificacion-lotes-resiliente",
    "120-retroalimentacion-entrega-clara",
    "122-retroalimentacion-lote-visual",
    "123-motivos-por-area",
    "125-edicion-impresion-evaluaciones",
    "126-retroalimentacion-unificada-chat",
    "127-camara-nativa-movil",
    "128-materias-notas-reutilizacion",
    "129-retroalimentacion-flujo-claro",
    "130-digitalizacion-secciones",
    "131-escaneo-evidencias",
    "132-listas-glm-flash",
    "133-lectura-recalificacion-configurable",
    "134-revision-visual-nota-directa",
    "135-retroalimentacion-entrega-simple",
    "136-revision-movil-calificada",
    "137-puntajes-reparto-seguro",
    "138-frontend-docente-claro",
    "139-envio-retroalimentacion-simple",
    "140-recalificar-puntajes-actuales",
    "141-revision-estudiante-clara",
    "142-exactitud-calificacion",
    "144-confirmar-reduccion-acceso",
    "145-nota-un-decimal",
    "146-estado-acciones-evaluaciones",
    "147-decision-empate-backend",
    "148-nota-presentada-lecturas",
    "149-revision-mosaico",
    "150-pregunta-empate",
    "151-calificador-sin-nota",
    "154-ci-playwright-apt",
    "153-reparto-sin-bloqueo",
    "155-puntaje-editable",
    "156-digitalizacion-clara",
    "157-escaner-digitalizar",
    "158-webkit-estable",
    "159-editar-hojas-pdf",
    "160-retroalimentacion-orientadora",
    "161-fijar-kombu",
    "162-validacion-objetiva-dibujo",
    "163-claude-console-ready",
    "168-organizacion-visual",
    "167-corregir-con-pendientes",
    "165-guardar-sin-rubrica",
    "166-editar-datos-version",
    "169-prueba-aviso-asignada",
    "171-confirmar-sin-despublicar",
    "170-errores-asistente",
    "173-e2e-editor-criterios",
    "174-revision-docente-clara",
    "172-ci-primer-fallo",
    "175-ubicar-respuesta-en-hoja",
    "176-revision-minimal",
    "177-identidad-visual",
    "178-pregunta-completa",
    "179-lectura-fiel-digitalizacion",
    "180-recuadro-pregunta",
    "181-ajuste-asistido",
    "182-ubicar-cuadricula",
    "183-hoja-sin-respuestas",
    "184-camara-varias-fotos",
    "185-correos-estudiantes",
    "186-editor-revision",
    "188-evidencia-reemplazada",
    "187-escaner-automatico",
    "189-revision-visual",
    "190-pantallas-claras",
    "192-navegacion-movil",
    "199-lectura-en-verificacion",
    "193-herramientas-recursos",
    "203-archivos-en-mas-campos",
    "200-xali-contexto-materia",
    "202-lista-desde-archivo",
    "201-ingreso-flexible",
    "204-ia-obedece-panel",
    "197-quiz-interactivo",
    "194-pdf-recursos",
    "195-contenido-recursos",
    "196-imagenes-ligeras",
    "191-ilustraciones-estados",
    "198-recursos-visuales",
    "205-revision-adicional-limite",
    "206-recalificar-respuestas-corregidas",
    "207-respuestas-fuera-de-fotos",
    "208-aviso-recorte",
    "209-criterio-accesibilidad",
    "210-accesibilidad-en-ci",
    "211-axe-wcag",
    "212-modelo-principal-desacuerdo",
    "213-notas-ia-por-pregunta",
    "214-lectura-preguntas-hoja-aparte",
    "215-marcar-varias-preguntas",
    "216-pie-legal-ingreso",
    "217-editar-hojas-facil",
    "218-datos-personales-repo",
    "219-acerca-de-xcalificator",
    "220-auditoria-frontend",
}
OWNED_SPECS = {
    name
    for name in ALL_SPECS
    if name.startswith(tuple(f"{number:03d}-" for number in range(2, 13)))
    or name.startswith("021-")
    or name.startswith("029-")
    or name.startswith("067-")
}


def test_baseline_contains_all_active_specs() -> None:
    found = {path.name for path in (ROOT / "specs").iterdir() if path.is_dir() and path.name[:3].isdigit()}
    assert found == ALL_SPECS


def test_each_spec_has_complete_core_artifacts_and_index_entry() -> None:
    index = (ROOT / "specs" / "README.md").read_text(encoding="utf-8")
    for name in ALL_SPECS:
        feature = ROOT / "specs" / name
        for artifact in ("spec.md", "plan.md", "tasks.md"):
            assert (feature / artifact).read_text(encoding="utf-8").strip()
        assert name in index


def test_established_baseline_specs_have_completed_tasks() -> None:
    for name in ALL_SPECS - {"013-inventario-tecnico-exhaustivo"}:
        tasks = (ROOT / "specs" / name / "tasks.md").read_text(encoding="utf-8")
        assert "- [ ] T" not in tasks


def test_active_specs_have_no_unresolved_markers() -> None:
    markers = ("[NÚMERO]", "[FECHA]", "[NNN-nombre]", "[NECESITA ACLARACIÓN]")
    for name in ALL_SPECS:
        content = (ROOT / "specs" / name / "spec.md").read_text(encoding="utf-8")
        assert not any(marker in content for marker in markers)


def test_every_requirement_is_mapped_to_a_task() -> None:
    pattern = re.compile(r"\bFR-\d{3}\b")
    for name in ALL_SPECS:
        feature = ROOT / "specs" / name
        requirements = set(pattern.findall((feature / "spec.md").read_text(encoding="utf-8")))
        task_links = set(pattern.findall((feature / "tasks.md").read_text(encoding="utf-8")))
        assert requirements
        missing = requirements - task_links
        assert not missing, f"{name}: requisitos sin tarea: {sorted(missing)}"


def test_inventory_ownership_is_limited_to_functional_domains() -> None:
    inventory = json.loads((ROOT / "specs/system-inventory/current.json").read_text(encoding="utf-8"))
    owners = {surface["owner_spec"] for surface in inventory["surfaces"]}
    assert owners == OWNED_SPECS
    assert "001-adopt-spec-kit" not in owners
    assert "013-inventario-tecnico-exhaustivo" not in owners


def test_each_functional_spec_links_its_generated_inventory() -> None:
    for name in OWNED_SPECS:
        spec = (ROOT / "specs" / name / "spec.md").read_text(encoding="utf-8")
        assert "./inventory.md" in spec
        assert (ROOT / "specs" / name / "inventory.md").is_file()


def test_ci_checks_inventory_drift() -> None:
    workflow = (ROOT / ".github/workflows/spec-governance.yml").read_text(encoding="utf-8")
    assert "python scripts/build_system_inventory.py --check" in workflow
