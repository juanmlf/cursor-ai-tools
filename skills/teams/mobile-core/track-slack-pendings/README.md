# `track-slack-pendings`

**Tipo:** skill del equipo `mobile-core` (se instala con `./setup.sh --team mobile-core`).

## Instalación

Solo esta skill, en Cursor y para todos tus proyectos:

```bash
npx skills@latest add juanmlf/cursor-ai-tools --skill track-slack-pendings -g -a cursor
```

Esa instalación copia la carpeta de la skill. Esta skill lee `rules/teams/mobile-core/`; esas rules siguen necesitando `./setup.sh --team mobile-core` o esos archivos instalados de otra forma. La instalación completa del repo (agentes, rules y contexto de equipo) es `./setup.sh`; ver el [README principal](../../../../README.md).

## Para qué sirve

Mantiene un inventario accionable de pedidos abiertos hacia el EM o el equipo en Slack: combina un barrido fresco de menciones, canales y DMs con un registro local "must-track", para que ningún pedido se pierda aunque el barrido no lo vuelva a encontrar.

## Cuándo se activa

Cuando pedís "pendientes", "pedidos pendientes", "chequeo de Slack", "qué me deben", un análisis de las últimas N semanas, o cuando pasás un link de Slack para guardar o cerrar un pendiente.

## Requisitos

- MCP de Slack autenticado (incluye búsqueda en canales privados y DMs).
- `rules/teams/mobile-core/project-context.mdc` → "Recursos del equipo": `<SLACK_USER_ID_EM>`, `<CANAL_EQUIPO>`, `<CANAL_PEDIDOS>` y sus IDs. Si faltan, los pregunta.
- Registro local `docs/mobile-core/pendientes-slack.md` (se crea solo). Este repo ignora `docs/`; en otro proyecto depende de su `.gitignore`, y la skill lo chequea antes de escribir.

## Paso a paso

**Modo chequeo**

1. Lee el registro y toma todos los ítems abiertos.
2. Define la ventana (default: últimas 2 semanas).
3. Barre Slack en paralelo: menciones al EM, pedidos semánticos, canales clave y relectura de cada hilo abierto del registro.
4. Consolida cada ítem con tema, prioridad, quién tiene la pelota, próximo paso, link y fecha; separa los "en curso" y los cerrados.
5. Entrega una lista priorizada en el chat (siempre con los must-track).
6. Si hay novedades, ofrece actualizar el registro.

**Modo registro:** con un link de Slack, lee el hilo completo y agrega la fila y el detalle al registro.

**Modo cierre:** confirma que el tema se resolvió y lo mueve a "Cerrados" con fecha.

## Qué genera

Una lista priorizada en el chat y el registro `docs/mobile-core/pendientes-slack.md` actualizado.

## Límites

- No crea tickets ni responde en Slack salvo que se lo pidas.
- No da por cerrado un tema sin evidencia en el hilo o tu confirmación.
- Nunca guarda pendientes en las rules del equipo.
