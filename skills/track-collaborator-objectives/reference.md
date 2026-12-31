# Track Collaborator Objectives — Reference

Material de soporte de `SKILL.md`. Contiene el formato completo del archivo de seguimiento, el formato de baseline, el formato de entrada mensual, un ejemplo completo, fuentes típicas por tipo de métrica y anti-patrones.

---

## 1. Formato del archivo de seguimiento mensual

Ruta: `reports/objetivos-colaboradores/{colaborador-slug}-{año}-seguimiento.md` (mismo slug y carpeta que el archivo de objetivos generado por `set-collaborator-objectives`). Este repo ignora `reports/`; en otro proyecto depende de su `.gitignore`, y la skill lo chequea antes de escribir (ver `SKILL.md`).

```markdown
# Seguimiento mensual de objetivos — <Nombre completo> (<año>)

> Generado con la skill `track-collaborator-objectives`. Fuente de objetivos: `reports/objetivos-colaboradores/<slug>-<año>.md`.

## Datos del colaborador

- **Colaborador:** <nombre completo>
- **Squad:** <squad>
- **Último cotejo con la plataforma de objetivos:** <fecha> — <sin cambios | ajustado: detalle del cambio>

## Baselines

<una subsección por objetivo — ver sección 2>

## Seguimiento mensual

<una subsección por mes cargado, con una entrada por objetivo — ver sección 3>
```

---

## 2. Formato de la sección Baseline (por objetivo)

```markdown
### Objetivo N — <nombre del objetivo>

**Base:** <valor de partida (Porcentaje/Numérico) o definición operativa del 100% y su estado inicial (Selección simple/cualitativo)>

**Fecha de referencia:** <fecha en la que se fijó la baseline>

**Fuente:** <de dónde surge la baseline: relevamiento de una persona/equipo, epic/tickets de Jira, documento, etc.>
```

---

## 3. Formato de una entrada mensual (por objetivo)

```markdown
**Objetivo N — <nombre del objetivo>**
- **Valor cargado:** <valor del mes, coherente con Métricas a evaluar y relativo a la baseline>
- **Fuente:** <de dónde se tomó el valor: usuario / Jira / Confluence / doc, con referencia concreta>
- **Revisión del accionable del mes anterior:** <Cumplido | Parcial | No cumplido | N/A — primera carga> — <comentario breve>
- **Accionable definido para el próximo mes:** <accionable concreto, o "Sin accionable definido">
- **Jira del accionable:** <key del ticket creado con `jira-ticket-generator` (ej. `PROJ-2200`), o "No requiere ticket" si el usuario indicó que no hacía falta> (omitir esta línea si no se definió accionable)
```

**Regla:** todo accionable nuevo se pregunta explícitamente si necesita una tarea de Jira antes de guardarlo (ver `SKILL.md` Paso 4, punto 3). Si sí, se redacta y crea con `jira-ticket-generator` (borrador + aprobación explícita antes de crear, como pide esa skill) y se registra su key. Si no, se guarda solo en este documento.

---

## 4. Fuentes típicas por tipo de métrica

| Métrica | Fuente típica | Baseline | Cómo calcular el valor del mes |
|---|---|---|---|
| Porcentaje | Jira (tickets/epics resueltos vs. total), Confluence (checklist) | Valor de partida en % | (ítems resueltos a la fecha de cierre ÷ total definido en la baseline) × 100 |
| Numérico | Jira (conteo de tickets, PRs, incidentes), dashboards | Valor de partida (conteo) | Conteo directo **o** % de avance sobre la meta — confirmar con el usuario qué unidad se usa (ver Paso 2) y mantenerla en todos los meses |
| Selección simple | Estado de un checklist, aprobación de un documento, cumplimiento de un hito | **Cumplido / No cumplido** — nunca un %, ni siquiera "0%" | Cumplido / No cumplido, según el estado real de los componentes definidos en la baseline (no hay estados intermedios como "%") |

**Regla clave:** para objetivos **Selección simple**, la baseline y cada carga mensual son siempre `Cumplido` o `No cumplido` — nunca un valor porcentual. Confundir esto con "0%"/"100%" es un error común (una planilla de tracking puede visualizarlo así internamente, pero el registro de esta skill debe usar el estado binario real).

---

## 5. Ejemplo completo

Contexto: colaborador con un objetivo "Selección simple" — *Ownership de una solución de plataforma (ej. Webviews)*, medido como "completar todos los pendientes relevados por una persona referente técnica y todos los fixes levantados por el early adopter de la solución".

### Baseline

```markdown
### Objetivo 2 — Ownership de la solución de Webviews

**Base:** 0% — al momento de setear el objetivo no se había resuelto ningún pendiente ni fix. La base se compone de dos listados: (1) los pendientes relevados por el referente técnico de la solución, y (2) los fixes levantados por el early adopter (squad que la usa en producción). Ambos listados sin ítems resueltos a la fecha de seteo del objetivo.

**Fecha de referencia:** 2026-03-01

**Fuente:** Relevamiento del referente técnico (pendientes) + fixes reportados por el squad adopter — ambos como issues/comentarios en Jira sobre el epic de la solución.
```

### Entrada mensual

```markdown
### Agosto 2026

**Objetivo 2 — Ownership de la solución de Webviews**
- **Valor cargado:** 40% (2 de 5 pendientes del referente técnico resueltos; 0 de 2 fixes del adopter resueltos)
- **Fuente:** Conteo manual sobre el epic de Jira de la solución (issues cerrados vs. total relevado en la baseline)
- **Revisión del accionable del mes anterior:** N/A — primera carga
- **Accionable definido para el próximo mes:** Resolver los 2 fixes reportados por el adopter antes del cierre de septiembre.
```

```markdown
### Septiembre 2026

**Objetivo 2 — Ownership de la solución de Webviews**
- **Valor cargado:** 70% (4 de 5 pendientes del referente técnico resueltos; 1 de 2 fixes del adopter resueltos)
- **Fuente:** Conteo manual sobre el epic de Jira de la solución
- **Revisión del accionable del mes anterior:** Parcial — se resolvió 1 de los 2 fixes del adopter; el segundo quedó bloqueado por una dependencia externa.
- **Accionable definido para el próximo mes:** Destrabar la dependencia externa y cerrar el fix restante del adopter; cerrar el último pendiente del referente técnico.
```

---

## 6. Anti-patrones

| Anti-patrón | Por qué evitarlo |
|---|---|
| Cargar el valor de un mes sin haber definido la baseline | Sin punto de partida no hay forma de medir avance real ni de detectar si el objetivo está en riesgo. |
| Inventar el valor del mes sin fuente citable | El valor cargado debe ser verificable (Jira, Confluence, doc) — no una estimación sin respaldo. |
| Saltear la revisión del accionable del mes anterior | Rompe la trazabilidad de compromisos mes a mes; el colaborador pierde seguimiento de lo que se le pidió trabajar. |
| Cargar meses distintos para distintos objetivos del mismo colaborador en la misma sesión sin que el usuario lo pida | Genera un archivo de seguimiento desalineado en el tiempo, difícil de leer en conjunto. |
| Usar una carpeta o convención de nombre distinta a la de `set-collaborator-objectives` | Rompe el estándar compartido entre ambas skills — el objetivo es que ambas lean/escriban del mismo lugar. |
