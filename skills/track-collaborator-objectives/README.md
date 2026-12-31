# `track-collaborator-objectives`

**Tipo:** skill global, pensada para el rol Engineering Manager. Complementa a `set-collaborator-objectives`.

## Instalación

Solo esta skill, en Cursor y para todos tus proyectos:

```bash
npx skills@latest add juanmlf/cursor-ai-tools --skill track-collaborator-objectives -g -a cursor
```

Esa instalación copia la carpeta de la skill. Esta skill lee `rules/`; esas rules siguen necesitando `./setup.sh` o esos archivos instalados de otra forma. La instalación completa del repo (agentes, rules y contexto de equipo) es `./setup.sh`; ver el [README principal](../../README.md).

## Para qué sirve

Hace el seguimiento mensual de los objetivos individuales ya definidos de un colaborador: confirma que sigan iguales a los cargados en la plataforma, fija la baseline de cada objetivo, registra el valor del mes con su fuente, revisa el accionable del mes anterior y define el del próximo (con ticket de Jira si hace falta).

## Cuándo se activa

Cuando pedís el seguimiento, control o check-in mensual de objetivos, cargar el avance de un colaborador, setear una baseline o revisar accionables entre meses.

## Requisitos

- Objetivos del colaborador en `reports/objetivos-colaboradores/<slug>-<año>.md` (los genera `set-collaborator-objectives`), o cargarlos a mano en el Paso 1b.
- Opcional: MCP de Atlassian (valores desde Jira/Confluence y creación de tickets) y MCP de Google Drive (documentos de soporte).

## Paso a paso

1. **Objetivos vigentes:** busca el archivo del colaborador y confirma que no cambiaron al cargarlos en la plataforma. Si no existe, los procesa desde texto, capturas o un documento al mismo formato de 5 campos.
2. **Baseline:** por objetivo, la muestra o la pide (valor de partida, fecha y fuente). Para "Selección simple" la baseline es Cumplido / No cumplido, nunca un porcentaje. Sin baseline no avanza.
3. **Mes a cargar:** pregunta una sola vez qué mes cerrado se carga.
4. **Carga por objetivo:** revisa el accionable anterior (Cumplido / Parcial / No cumplido), registra el valor del mes con su fuente y define el accionable siguiente. Si el accionable necesita ticket, lo arma con `jira-ticket-generator` (borrador + aprobación).
5. **Cierre:** muestra el resumen del mes y lo guarda tras tu aprobación.

## Qué genera

`reports/objetivos-colaboradores/<slug>-<año>-seguimiento.md` (este repo lo ignora; en otro proyecto depende de su `.gitignore` y la skill lo chequea antes de escribir) con baselines y entradas mensuales; opcionalmente tickets en Jira.

## Límites

- No inventa valores, fuentes ni accionables.
- Un mes por sesión para todos los objetivos del colaborador.
- No sincroniza con la plataforma de objetivos: esa carga la hacés vos.
