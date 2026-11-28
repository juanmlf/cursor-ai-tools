# Review PRD Readiness — Reference

Material de soporte de `SKILL.md`: template canónico, rubrica de score y
señales de calibración a partir de PRDs reales.

---

## 1. Template canónico (verbatim)

Estructura esperada de un PRD. Los placeholders `{{…}}` deben estar
reemplazados por contenido real; si quedan literales, cuentan como gap.

```
Campo	Valor
Autor / Equipo	{{author_team}}
Tipo de Iniciativa	{{initiative_type}}
Q	{{quarter_year}}
Estado	{{status}}
PRD - {{initiative_title}}
1. Objetivo
{{general_objective}}

Observación: {{objective_observation}}

Puntos clave:

{{key_point_1}}
{{key_point_2}}
{{key_point_3}}
{{key_point_4}}
{{key_point_5}}
{{key_point_6}}
{{key_point_7}}
Nota: {{objective_scope_note}}

2. Contexto y Problemática
{{current_context_problem}}

{{proposed_solution_context}}

3. Propósito: El "Qué" y el "Para Qué"
El Qué: {{what_description}}
El Para Qué: {{why_description}}
4. Gestión de Herramientas y Permisos (Amplitude)
{{tools_management_intro}}

Alineación con Data: {{data_alignment_description}}
Visibilidad Compartida: {{shared_visibility_description}}
5. Mapeo y Plan de Migración (Pilar Central)
{{migration_pilar_intro}}

Inventario: {{inventory_description}}
Plan de Migración: {{migration_plan_description}}
6. Documentación y Promoción
Presentación Base: {{presentation_base_description}} ({{presentation_link_text}}).
Canales de Difusión: {{diffusion_channels_description}}
Guías: {{guides_description}}
7. Alcance
Dentro de alcance (Q4)
{{in_scope_item_1}}
{{in_scope_item_2}}
{{in_scope_item_3}}
{{in_scope_item_4}}
{{in_scope_item_5}}
Fuera de alcance (Q4)
{{out_of_scope_item_1}}
{{out_of_scope_item_2}}
{{out_of_scope_item_3}}
{{out_of_scope_item_4}}
8. Evolución Posterior
{{future_evolution_intro}}

{{future_evolution_item_1}}
{{future_evolution_item_2}}
{{future_evolution_item_3}}
9. Métricas de Éxito
Métrica	Objetivo
{{metric_1_name}}	{{metric_1_target}}
{{metric_2_name}}	{{metric_2_target}}
{{metric_3_name}}	{{metric_3_target}}
{{metric_4_name}}	{{metric_4_target}}
{{metric_5_name}}	{{metric_5_target}}
10. Definition of Done (DoD)
{{definition_of_done_intro}}

{{dod_item_1}}
{{dod_item_2}}
{{dod_item_3}}
{{dod_item_4}}
11. Roadmap Resumido
{{roadmap_phase_1_name}}: {{roadmap_phase_1_description}}
{{roadmap_phase_2_name}}: {{roadmap_phase_2_description}}
```

### Criterios mínimos por sección

| # | Sección | Completo si… | Notas |
|---|---|---|---|
| 0 | Metadata + título | Autor/Equipo, Tipo, Q, Estado y título claros | Formato tabla canónica preferible, no obligatorio si los campos están |
| 1 | Objetivo | Párrafo claro del outcome | **"Puntos clave"** = bullets bajo el Objetivo en el template. Opcionales si el párrafo ya desglosa bien; sugerirlos solo si el objetivo mezcla frentes o queda vago |
| 2 | Contexto y Problemática | Problema actual + por qué importa ahora | Ampliar el problema respecto al Objetivo **no** es redundancia |
| 3 | Qué / Para Qué | Qué = entregable/resultado; Para Qué = valor | Falta El Qué si solo está el Para Qué |
| 4 | Herramientas y permisos | Owners/herramientas/dependencias entre equipos de Producto cuando aplica | Sin Amplitude: equivalente (permisos, plataformas, owners de BFF/squads) |
| 5 | Pilar central | Núcleo acordable del “qué” (discovery, capacidades, inventario, etc.) | Distinto de un roadmap de fechas |
| 6 | Documentación y adopción | **Solo si** los stakeholders del **equipo activo** (o los que nombre el PRD) deben adoptar/enterarse | Demo, canales, guías. Si es transparente → N/A con una línea. Audiencia = sección Stakeholders del `project-context` del equipo; si no existe, inferir del PRD o preguntar — no hardcodear roles |
| 7 | Alcance | ≥1 dentro y ≥1 fuera, sin contradicción | “Dentro” debe dejar claro **qué compromete el Q** (aunque el cómo esté abierto) |
| 8 | Evolución posterior | Opcional | Útil si hay trabajo explícito post-Q; no inventar |
| 9 | Métricas | Nombre + target verificable | Sin placeholders tipo “X días” |
| 10 | DoD | Condiciones observables; sin bullets vacíos | Alineado a lo que el Q realmente compromete |
| 11 | Roadmap | **Opcional** si el cómo depende de Discovery/RFC | No exigir fases de implementación ni fechas. No confundir con “Proceso Discovery → RFC → Impl” (eso es marco, no roadmap). Gap solo si el PRD promete fases y están rotas |

Cantidad de métricas / ítems de alcance: no exigir los N slots del template —
exigir sustancia (≥2 métricas cuando haya éxito medible; ≥1 dentro + ≥1 fuera).

---

## 2. Rubrica de score (detalle)

### Completitud (0–50)

- Metadata (0–5)
- Secciones 1–3 (0–15)
- Secciones 4–5 (0–8); sección 6 (0–4) — **dar el máximo en 6 si N/A está justificado**
- Sección 7 (0–5); sección 8 (0–3) — **dar el máximo en 8 si no hay fase siguiente conocida**
- Secciones 9–10 (0–8); sección 11 (0–2) — **dar el máximo en 11 si el roadmap no aplica** (cómo abierto)

### Calidad PM (0–30)

- Problema y valor claros (0–10)
- Alcance del Q accionable — qué se cierra este quarter, aunque el how esté abierto (0–8)
- Métricas y DoD verificables y trazables al Objetivo (0–8)
- Dependencias / owners entre equipos de Producto cuando el PRD los implica (0–4)

### Coherencia (0–20)

Partir de 20 y restar:

- −3 a −5 por inconsistencia material
- −1 a −2 por inconsistencia menor
- −1 a −3 por redundancia (mismo concepto/frase en 2+ secciones sin número, matiz ni consecuencia nueva)

Desarrollar el problema una vez con más sustancia está bien; reiterar lo mismo sin aporte no.

### Status

| Score | Status | Lectura |
|---|---|---|
| ≥ 85 | Listo | Listo para alineación / aprobación de producto |
| 60–84 | Casi listo | Faltan precisiones de producto (típicamente alcance del Q o métricas) |
| < 60 | No listo | Insuficiente para decidir alcance y éxito |

---

## 3. PRD vs RFC (límite de esta skill)

| En el PRD (PM) | En el RFC (EM / técnico) |
|---|---|
| Problema, valor, Qué / Para Qué | Diseño de solución, diagramas, trade-offs |
| Alcance y fuera de alcance del Q | Cambios por repo, APIs, status codes, data model |
| Métricas de éxito de la iniciativa | SLOs de implementación, plan de rollout técnico |
| DoD de la fase/iniciativa | Plan de pruebas, migraciones, feature flags de deploy |
| Hipótesis o inputs para Discovery | Decisión arquitectónica (ADR) |

**Señal RFC:** solo si el how aparece como **decidido**. Si ya está marcado como
hipótesis / input a Discovery → `Ninguno.`

---

## 4. Calibración

El Paso 0 de `SKILL.md` es un gate: sin `docs/prd-calibracion.md` (o un OK explícito a revisar sin calibrar) no se evalúa el PRD. Lo que el usuario deje en ese archivo es el criterio que se aplica al puntuar.

Estos patrones son solo el respaldo genérico, para cuando el usuario pide seguir sin documentos propios. No copiarlos como hallazgos:

1. **PRD de plataforma cercano al template** (ej. una capacidad que van a usar otros squads): adopción y documentación **sí aplican**, porque otros equipos tienen que enterarse y usarla.
2. **PRD de Discovery** (títulos adaptados): el roadmap de implementación **no es exigible** mientras el cómo dependa del Discovery.
3. **PRD de mejora de plataforma transparente para otros squads** (ej. forzar una actualización de versión): la adopción suele ser **N/A** si no cambia contratos entre squads. Un proceso Discovery, RFC e implementación es un marco válido; no pedir el roadmap del cómo. Gap típico: qué cierra el Q frente a la "implementación definitiva" mientras se investiga la causa. Si las hipótesis técnicas ya están delimitadas, Señal RFC = Ninguno. Las preguntas abiertas se redactan completas (compromiso del Q, baseline de métricas, targets, segmentos, owners).

---

## 5. Carga de fuentes (recordatorio)

- **Google Doc:** `fileId` = segmento entre `/d/` y el siguiente `/` en la URL.
- **Confluence:** URL completa a `getConfluenceContent` (`content_url`).
- **Jira:** `getJiraIssue` por key; si solo linkea el PRD, seguir el link.
