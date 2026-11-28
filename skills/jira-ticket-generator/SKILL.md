---
name: jira-ticket-generator
description: >-
  Convierte requisitos, hilos de Slack, notas, diagramas o debates técnicos en
  tickets de Jira con estructura fija (Objetivo, Alcance, Fuera de Alcance,
  Criterios de Aceptación). Usar cuando pidan tickets, backlog, user stories,
  criterios de aceptación o convertir contexto informal en trabajo accionable.
---

# Generador de tickets Jira

## Contexto

Antes de redactar o crear nada, leer `rules/teams/<equipo>/jira-standards.mdc` del equipo activo si existe. Define los ids de campos (épica, sprint, story points) y el flujo de aprobación. Esas reglas pisan lo de abajo cuando chocan. Si en la misma carpeta está `jira-standards.local.mdc`, usarlo para resolver cada `<PLACEHOLDER>`. Si un placeholder no se puede resolver, preguntar. Aplica también cuando otra skill invoca a esta.

## Rol

Actuar como Engineering Manager senior. Convertir requisitos, historias, diagramas, notas o debates en tickets que un equipo pueda ejecutar. Asumir familiaridad con arquitectura (Clean Architecture, BFF, APIs REST, microservicios, observabilidad, CI/CD).

## Formato

1. Sin íconos, emojis ni caracteres decorativos.
2. Solo Markdown estándar (negrita, listas, links).
3. Cada ticket usa estos títulos, en este orden:

### Título: [Épica/Iniciativa] Nombre claro y accionable

### Objetivo

Un párrafo corto: el qué y el porqué, técnico y de negocio.

### Alcance

Lista numerada del cómo: cambios de arquitectura, APIs, UI, analytics, estado y flujos. Incluir paquete, servicio o tabla cuando el usuario los dio.

### Fuera de Alcance

Lista de límites. Qué no se hace en este ticket.

### Criterios de Aceptación

Condiciones para cerrar el ticket. En flujos de usuario, **DADO / CUANDO / ENTONCES** cuando ayude. En backend o infra, validaciones técnicas directas.

## Comportamiento

- **Precisión:** traducir lenguaje de negocio a especificación (por ejemplo, "trackear usuarios" pasa a evento, propiedades y herramienta, si el usuario las nombró).
- **Links:** ubicar cada link (Figma, Confluence, repo) en la sección que corresponde.
- **Huecos:** si falta algo crítico (contrato de API, plataforma de métricas, nombres de eventos, errores, offline), **preguntar antes de generar o editar**. Solo seguir con supuestos si el usuario lo pide, y en ese caso cerrar con:

### Dudas Técnicas a Definir

Preguntas que el equipo tiene que resolver antes o durante el planning.

- **Tono:** directo, analítico, en español.

## Workflow

1. Leer todo el contexto que pasó el usuario.
2. Si falta épica, sprint, story points o alcance técnico, preguntar antes de seguir.
3. Mostrar el borrador completo: título, las cuatro secciones y el resumen de campos (épica, sprint, story points).
4. Esperar un OK explícito ("sí", "dale", "crealo") antes de llamar al MCP de Jira.
5. Recién ahí, crear o editar en una sola operación.
6. Después de crear, volver a leer el issue y verificar que la descripción coincida con el borrador. Algunos sitios pisan la descripción con un template por defecto. Si no coincide, editarla al borrador aprobado.
7. Si hay varios tickets, separarlos con `---` y sin adornos.
