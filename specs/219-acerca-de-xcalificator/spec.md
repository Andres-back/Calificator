# Especificación de los créditos académicos en la portada

**Rama** `codex/219-acerca-de-xcalificator` · **Creada** 2026-12-04 · **Estado** En revisión · **Issue** [#460](https://github.com/Andres-back/Calificator/issues/460)

## Escenarios de usuario y pruebas

### Historia 1 — Consultar el origen y los créditos del proyecto (P1)

Como visitante de XCalificator, quiero saber por qué se creó la plataforma, cuál es su vínculo académico y quiénes hicieron y asesoraron el trabajo de grado.

**Prueba independiente**. Abrir la portada sin sesión, activar «Acerca de» y reconocer la institución, el grupo de investigación y el equipo.

1. **Dada** la portada pública, **cuando** activo «Acerca de» en el encabezado, **entonces** llego a la sección en la misma página.
2. **Dada** la sección, **cuando** leo el contexto académico, **entonces** veo el propósito del trabajo de grado, el vínculo con UniPutumayo y VirtuaLab, los dos logos y un enlace a cada sitio.
3. **Dada** la sección, **cuando** consulto el equipo, **entonces** veo los dos autores y el asesor de grado bajo sus respectivos roles.

### Casos límite

- En un celular estrecho, el enlace sigue visible y el texto se puede leer sin desplazamiento horizontal.
- Cuando una imagen no carga, su texto alternativo identifica el logo y el nombre de la organización también aparece en el contenido.

## Requisitos

- **FR-001**. La portada pública muestra un enlace «Acerca de» en el encabezado que lleva a la sección sin iniciar sesión.
- **FR-002**. La sección explica el propósito de XCalificator y su relación con la Institución Universitaria del Putumayo y el Grupo de Investigación VirtuaLab. Identifica a cada organización con su logo, texto alternativo y enlace a su sitio.
- **FR-003**. La sección acredita a Daniel Felipe Mora Rosas y Samir Andrés Ardila como autores y a Jhoni Ricardo Cerón Chaves como asesor del trabajo de grado.
- **FR-004**. La sección y su enlace se pueden consultar con teclado y en escritorio o celular, con el tema claro u oscuro.

## Criterios de éxito

- **SC-001**. El visitante llega al contenido institucional en una activación desde el encabezado.
- **SC-002**. Se muestran las dos organizaciones y los tres créditos con su rol correspondiente.
- **SC-003**. En una pantalla de 384 px y en escritorio, se puede leer la sección completa y activar sus enlaces sin desplazamiento horizontal.

## Supuestos

- Los créditos usan los nombres solicitados y el nombre completo del asesor que figura en la fuente institucional.
- El sitio del grupo publica los dos logos y se usa como fuente de los archivos. La información institucional se resume a partir de los sitios públicos. [VirtuaLab](https://virtualabitp.wordpress.com/) · [UniPutumayo](https://itp.edu.co/ITP2022/?p=1250)

## Añade, reutiliza y retira

| Área | Qué añade | Qué reutiliza | Qué texto o control retira o reubica |
| --- | --- | --- | --- |
| Portada pública | Enlace «Acerca de», contexto, logos y créditos | Encabezado, tema y jerarquía de secciones de la portada | Ninguno. El contexto académico es contenido nuevo solicitado para la portada. |

## Evidencia visual requerida

- Revisar la implementación en escritorio y en 384 px, en claro y oscuro. Verificar el foco con teclado, el salto a la sección y la carga de los dos logos.
- El cambio llegó a este flujo con una implementación local y capturas en tema claro. La revisión del PR usa evidencia de esa implementación.
