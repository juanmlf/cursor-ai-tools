# `calculo-fte`

**Tipo:** skill global (se instala para todos los equipos).

## Instalación

Solo esta skill, en Cursor y para todos tus proyectos:

```bash
npx skills@latest add juanmlf/cursor-ai-tools --skill calculo-fte -g -a cursor
```

Esa instalación copia la carpeta de la skill. La instalación completa del repo (agentes, rules y contexto de equipo) es `./setup.sh`; ver el [README principal](../../README.md).

## Para qué sirve

Calcula el FTE y la capacidad de un sprint de Jira y valida si cada miembro puede cumplir las tareas asignadas o si hay sobrecarga, contemplando reuniones del calendar, BAU y días no laborables.

## Cuándo se activa

Cuando pedís calcular FTE, capacidad del sprint, carga del equipo o detectar sobrecarga por persona.

## Requisitos

- MCP de Jira con lectura del tablero.
- Opcional: MCP de Google Calendar u Outlook Calendar para contar reuniones.
- `resources/tablaEstimacion.txt` para convertir story points a horas.
- `resources/mapperUsuarios.txt` (local, gitignored): mapeo Jira → correo. Copiar desde `resources/mapperUsuarios.template.txt` y completar con datos del equipo.

## Paso a paso

1. **Valida argumentos:** `id tablero` y `nombre de sprint` (obligatorios); `calendar usado`, `bau` y `días no laborables` (opcionales).
2. **Obtiene el sprint** y calcula días laborables y tiempo bruto (× 8 hs).
3. **Lee tickets del sprint**, convierte estimaciones y agrupa por miembro (sin doblar epics/subtareas).
4. **Si hay calendar**, suma reuniones aceptadas por correo del mapper (máx. 8 hs/día laborable).
5. **Aplica BAU**, calcula tiempo restante / excedido y utilización por miembro.
6. **Lista tickets sin asignar y sin estimar**, y arma el resumen del equipo.

## Qué genera

Resumen en español por miembro (FTE correcto o excedido, tareas, reuniones, BAU, utilización) más tickets pendientes de asignar o estimar y una conclusión del equipo.

## Límites

- No modifica tickets ni calendarios; es solo lectura.
- Sin calendar o sin mapper completo, continúa con 0 hs de reuniones y lo declara.
- El mapper con correos reales no se versiona: solo el template va al repo.
