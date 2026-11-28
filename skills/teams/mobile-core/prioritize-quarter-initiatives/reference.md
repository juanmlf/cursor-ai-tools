# Prioritize Quarter Initiatives — Reference

Material de soporte de `SKILL.md`. Usar cuando hace falta ejemplo concreto, justificación de scoring, o templates verbatim.

---

## 1. Ejemplo completo de scoring

Iniciativa: **Implementar core multitenant (Indiv + Emp)**

| KR | Score | Justificación |
|---|:-:|---|
| 1.1 Version Adoption ≥98% | 0 | No mueve adopción de versión. |
| 1.2 Crash Free ≥99.9% | 1 | Reescritura puede introducir bugs si no hay coverage; tangencial. |
| 1.3 App size | 1 | Core compartido reduce duplicación → posible reducción marginal. |
| 1.4 Flujos críticos uptime | 0 | No mueve uptime. |
| 2.1 Deployment cada 14 días | 2 | Habilita releases conjuntos Indiv/Emp con menor coordinación. |
| 2.2 Hotfix rate < 0.5 | 1 | Menos paths divergentes → menos fixes específicos por tenant. |
| 2.3 % Reutilización / TTM | **3** | KR objetivo directo de la iniciativa. |
| 2.4 % Adopción librerías core | **3** | Forzar adopción de UACD/Foundations en ambos tenants. |
| 2.5 Defect escape rate | 1 | Indirecto vía coverage. |
| 2.6 Webview LCP | 0 | No aplica. |
| 3.1 NPS interno squads | 2 | Reduce fricción de squads downstream que dependen de la app. |
| **KAS total** | **14** | (suma) |
| Confidence | 1.0 | POC ya funcionando en una rama de prueba. |
| T-shirt → SP | XL → 40 | (de tabla) |
| **PriorityScore** | **(14 × 1.0) / 40 = 0.35** | |

---

## 2. Mapping T-shirt ↔ SP (rápido)

| T-shirt | SP rango | SP central (para PriorityScore) | HH ref. |
|:-:|:-:|:-:|:-:|
| XS | 1 – 2 | 1.5 | ≤ 8 |
| S | 3 – 5 | 4 | ≤ 24 |
| M | 8 | 8 | ≤ 40 |
| L | 13 – 20 | 20 | ≤ 80 |
| XL | 40 | 40 | ≤ 160 |
| XXL | 80+ | 80 | > 160 |

> Si una iniciativa T-shirt **XXL** entra a Must, **partirla** en sub-iniciativas (Fase 1, Fase 2, …) cada una ≤ XL. Una XXL completa rara vez cabe en un solo quarter sin canibalizar capacidad.

---

## 3. Cálculo de capacidad (ejemplo)

Quarter Q3 2026 (julio–septiembre):

| Métrica | Cálculo | Valor |
|---|---|---|
| Sprints | 6 | 6 |
| SP/sprint promedio (histórico Q2) | media de últimos 3 sprints (excluyendo cancelados) | 65 SP |
| SP totales (bruto) | 6 × 65 | 390 SP |
| Reserva BAU (Tren de Release + soporte + métricas) | ~25% | -97 SP |
| **SP disponible para iniciativas** | | **~293 SP** |
| Buffer recomendado (Could) | ~5% | -15 SP |
| **SP comprometibles (Must + Should)** | | **~278 SP** |

> El % de BAU del equipo se calibra cada quarter mirando los sprints anteriores: tickets con label `tren_de_release`, `soporte_squads`, `whatsnew_ia`, `tickets_de_seguridad` y `soporte_productivo` (ver `project-context.mdc`).

---

## 4. Templates verbatim

### 4.1 Encabezado de `candidates.md`

```markdown
# Candidatos Q{N} {YYYY} — Mobile Core

> Generado el {YYYY-MM-DD} por el flujo `prioritize-quarter-initiatives`. Última fuente leída: Roadmap Mobile Core fila {NN}.

## Resumen

| Métrica | Valor |
|---|---|
| Candidatos totales | … |
| Carryover | … |
| Nuevos | … |
| WishList promovidos | … |
```

### 4.2 Mensaje a squad externo (dependencia no confirmada)

```
Hola <squad-lead>,

Estamos cerrando Q{N} en Mobile Core. Tenemos a **<iniciativa>** marcada como prioritaria
y depende de <componente/decisión/release> de tu squad.

Necesitaríamos confirmación de viabilidad antes de <fecha>:
- ¿Pueden absorberlo en su Q{N}?
- ¿Hay riesgo de slip que debamos contemplar?
- ¿Cuál es el contacto técnico para el handoff?

Si va, te paso una épica en Jira esta semana.

Gracias!
```

### 4.3 Aviso al equipo cuando una Must se cae a Should

```
Heads-up Mobile Core:

Después del workshop de priorización Q{N}, **<iniciativa>** baja de **Must → Should**.

Motivo: <dependencia X no confirmada / sizing real más alto al estimado / prioridad ajustada>.

Acción: <quién hace qué>.
Próximo checkpoint: <fecha mid-quarter review>.
```

---

## 5. Seguimiento durante el quarter

`prioritize-quarter-initiatives` se corre **una vez por quarter**, al inicio.

1. Última semana del quarter actual: correr este skill para definir Q+1.
2. Durante el quarter: contrastar las épicas de Jira con `<URL_ROADMAP_EQUIPO>` cuando haga falta detectar drift.
3. Mid-quarter: revisar los buckets MoSCoW. Promover Could a Should si sobra capacidad, o bajar Must a Should si hay slip.

---

## 6. Anti-patrones

| Anti-patrón | Por qué evitarlo |
|---|---|
| Mover una iniciativa a Must "porque siempre estuvo ahí" | Carryover por inercia canibaliza capacidad y enmascara deuda de priorización. |
| Score 3 en todos los KRs | Si una iniciativa "soluciona todo", probablemente no se puntuó con rigor; revisar. |
| Confidence 1.0 sin evidencia | Subir Confidence sin métrica/POC genera sobrepromesa. Default a 0.7 si no hay dato. |
| T-shirt asignado por consenso emocional | Forzar referencia: ¿se parece más a la última iniciativa S, M, o L que cerramos? |
| Dependencia externa "verbal" como confirmada | Solo cuenta como confirmada si hay registro escrito (Slack/email/ticket). |
