"""Tests unitarios para validaciones nuevas (YAML, estructura, rutas, higiene) y renderizado de feedback."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from feedback import (
    COMMENT_MARKER,
    Issue,
    build_payload,
    render_github_annotations,
    render_job_summary,
    render_pr_comment,
    sanitize_detail,
    validate_payload,
)
from helpers import FrontmatterError, parse_frontmatter_yaml
from test_hygiene import collect_hygiene_issues, scan_file_hygiene
from test_inventory import collect_inventory_issues
from test_structure import collect_skill_issues


class StrictYamlFrontmatterTests(unittest.TestCase):
    def test_unquoted_colon_space_in_description_fails_pyyaml_and_stdlib(self) -> None:
        # Patrón exacto visto en PR #9 (skills/status-por-iniciativa/SKILL.md)
        block = (
            "name: status-por-iniciativa\n"
            "description: Analiza el status a la fecha de ejecución: cumplimiento de estimaciones."
        )
        for use_pyyaml in (True, False):
            with self.subTest(use_pyyaml=use_pyyaml):
                with self.assertRaises(FrontmatterError) as ctx:
                    parse_frontmatter_yaml(block, use_pyyaml=use_pyyaml)
                self.assertIn("comillas", str(ctx.exception))
                self.assertEqual(ctx.exception.line, 3)

    def test_quoted_and_folded_descriptions_with_colon_pass(self) -> None:
        quoted = (
            "name: status-por-iniciativa\n"
            'description: "Analiza el status a la fecha de ejecución: cumplimiento de estimaciones."'
        )
        folded = (
            "name: status-por-iniciativa\n"
            "description: >-\n"
            "  Analiza el status a la fecha de ejecución: cumplimiento de estimaciones.\n"
        )
        for use_pyyaml in (True, False):
            with self.subTest(use_pyyaml=use_pyyaml):
                fm_q = parse_frontmatter_yaml(quoted, use_pyyaml=use_pyyaml)
                fm_f = parse_frontmatter_yaml(folded, use_pyyaml=use_pyyaml)
                self.assertIn("ejecución: cumplimiento", fm_q["description"])
                self.assertIn("ejecución: cumplimiento", fm_f["description"])

    def test_stdlib_fallback_rejects_unclosed_quote_and_tabs(self) -> None:
        with self.assertRaises(FrontmatterError):
            parse_frontmatter_yaml('name: "unclosed\n', use_pyyaml=False)
        with self.assertRaises(FrontmatterError):
            parse_frontmatter_yaml("name: demo\n\tdescription: x\n", use_pyyaml=False)


class SkillStructureAccumulationTests(unittest.TestCase):
    def test_pr10_pattern_reports_all_errors_without_masking(self) -> None:
        """PR #10: falta README.md + carpeta calculo-FTE (no kebab-case) != name: calculo-fte."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill_dir = root / "skills" / "calculo-FTE"
            skill_dir.mkdir(parents=True)
            (skill_dir / "SKILL.md").write_text(
                "---\n"
                "name: calculo-fte\n"
                "description: Calcula el FTE de un sprint.\n"
                "---\n\n"
                "# Cálculo de FTE\n",
                encoding="utf-8",
            )

            issues = collect_skill_issues(skill_dir, repo_root=root)
            rule_ids = {issue.rule_id for issue in issues}
            self.assertIn("missing_required_file", rule_ids)
            self.assertIn("invalid_kebab_case", rule_ids)
            self.assertIn("skill_name_mismatch", rule_ids)
            self.assertGreaterEqual(len(issues), 3)

    def test_pr9_pattern_detects_yaml_error_missing_readme_and_absolute_resource_path(self) -> None:
        """PR #9: falta README.md + ': ' sin comillas en description + '/resources/tablaEstimacion.txt'."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill_dir = root / "skills" / "status-por-iniciativa"
            (skill_dir / "resources").mkdir(parents=True)
            (skill_dir / "resources" / "tablaEstimacion.txt").write_text("1 = 2 hs\n", encoding="utf-8")
            (skill_dir / "SKILL.md").write_text(
                "---\n"
                "name: status-por-iniciativa\n"
                "description: Analiza a la fecha de ejecución: cumplimiento y carry over.\n"
                "---\n\n"
                "## Requisitos\n"
                "- Archivo `/resources/tablaEstimacion.txt` para convertir estimaciones.\n"
                "- También mirar `resources/noExiste.txt`.\n",
                encoding="utf-8",
            )

            issues = collect_skill_issues(skill_dir, repo_root=root)
            rule_ids = {issue.rule_id for issue in issues}
            self.assertIn("missing_required_file", rule_ids)
            self.assertIn("invalid_yaml_frontmatter", rule_ids)
            self.assertIn("absolute_resource_path", rule_ids)
            self.assertIn("missing_resource_file", rule_ids)

    def test_relative_existing_and_documented_local_resources_pass(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill_dir = root / "skills" / "calculo-fte"
            (skill_dir / "resources").mkdir(parents=True)
            (skill_dir / "resources" / "tablaEstimacion.txt").write_text("1 = 2 hs\n", encoding="utf-8")
            (skill_dir / "README.md").write_text("# Calculo FTE\n", encoding="utf-8")
            (skill_dir / "SKILL.md").write_text(
                "---\n"
                "name: calculo-fte\n"
                'description: "Calcula el FTE: capacidad y carga."\n'
                "---\n\n"
                "- Usar `resources/tablaEstimacion.txt`.\n"
                "- Guardar mapeo privado en `resources/mapper.local.txt` (git ignora archivos locales).\n"
                "```bash\n"
                "cat /resources/ejemplo-en-bloque-de-codigo.txt\n"
                "```\n",
                encoding="utf-8",
            )

            issues = collect_skill_issues(skill_dir, repo_root=root)
            self.assertEqual(issues, [])


class HygieneValidationTests(unittest.TestCase):
    def test_detects_real_email_masks_it_and_allows_placeholders(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            res = root / "skills" / "calculo-fte" / "resources"
            res.mkdir(parents=True)
            mapper = res / "mapperUsuarios.txt"
            mapper.write_text(
                "Ejemplo placeholder -> usuario@dominio.com\n"
                "Otro ejemplo -> persona@example.com\n"
                "Placeholder angular -> <alguien@gmail.com>\n"
                "Real -> persona.real@gmail.com\n",
                encoding="utf-8",
            )

            issues = scan_file_hygiene(mapper, repo_root=root)
            self.assertEqual(len(issues), 1)
            self.assertEqual(issues[0].rule_id, "pii_email_detected")
            self.assertEqual(issues[0].line, 4)
            self.assertNotIn("persona.real@gmail.com", issues[0].detail)
            self.assertIn("p***@gmail.com", issues[0].detail)

    def test_detects_secrets_and_org_atlassian_urls_while_allowing_placeholders(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill_dir = root / "skills" / "demo"
            skill_dir.mkdir(parents=True)
            fake_aws = "AKIA" + "IOSFODNN7EXAMPLE"
            fake_slack = "xoxb-" + "1234567890-abcdef12345"
            doc = skill_dir / "SKILL.md"
            doc.write_text(
                "Sitio placeholder: https://<ORG>.atlassian.net/browse/MOB-1\n"
                "Sitio ejemplo: https://mi-empresa.atlassian.net\n"
                "Sitio filtrado: https://mi-org-real.atlassian.net/browse/ABC-1\n"
                f"aws={fake_aws}\n"
                f"slack={fake_slack}\n",
                encoding="utf-8",
            )

            issues = scan_file_hygiene(doc, repo_root=root)
            rule_ids = [i.rule_id for i in issues]
            self.assertIn("org_specific_url_detected", rule_ids)
            self.assertEqual(rule_ids.count("secret_or_token_detected"), 2)
            for issue in issues:
                self.assertNotIn(fake_aws, issue.detail)
                self.assertNotIn(fake_slack, issue.detail)

    def test_ignores_local_files_and_local_directories(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            local_rule = root / "rules" / "teams" / "demo" / "project-context.local.mdc"
            local_rule.parent.mkdir(parents=True)
            local_rule.write_text("real.user@gmail.com\nhttps://corp-real.atlassian.net\n", encoding="utf-8")

            local_skill = root / "skills" / "local" / "privada" / "SKILL.md"
            local_skill.parent.mkdir(parents=True)
            local_skill.write_text("otra.persona@gmail.com\n", encoding="utf-8")

            self.assertEqual(collect_hygiene_issues(root), [])


class InventoryDiffTests(unittest.TestCase):
    def test_inventory_diff_reports_added_skill_clearly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "skills" / "nueva-skill").mkdir(parents=True)
            inv_path = root / "tests" / "inventory.json"
            inv_path.parent.mkdir(parents=True)
            inv_path.write_text(
                json.dumps(
                    {
                        "agents": [],
                        "global_skills": [],
                        "team_skills": {},
                        "core_rules": [],
                        "role_rules": [],
                        "configured_teams": [],
                        "pending_teams": [],
                        "required_team_rule_files": ["project-context.mdc", "jira-standards.mdc"],
                    }
                ),
                encoding="utf-8",
            )

            issues = collect_inventory_issues(repo_root=root, inventory_path=inv_path)
            self.assertEqual(len(issues), 1)
            self.assertEqual(issues[0].rule_id, "inventory_out_of_sync")
            self.assertIn("nueva-skill", issues[0].detail)


class FeedbackSchemaAndSanitizationTests(unittest.TestCase):
    def test_rejects_unknown_rule_id_and_bad_schema_version(self) -> None:
        with self.assertRaises(ValueError):
            validate_payload(
                {
                    "schema_version": 99,
                    "pr_number": 10,
                    "passed": False,
                    "issues": [],
                }
            )
        with self.assertRaises(ValueError):
            validate_payload(
                {
                    "schema_version": 1,
                    "pr_number": 10,
                    "passed": False,
                    "issues": [{"rule_id": "injected_rule", "file": "README.md", "detail": "x"}],
                }
            )
        with self.assertRaises(ValueError):
            validate_payload(
                {
                    "schema_version": 1,
                    "pr_number": 10,
                    "passed": False,
                    "issues": [{"rule_id": "missing_required_file", "file": "../../etc/passwd", "detail": "x"}],
                }
            )

    def test_sanitizes_mentions_html_markers_and_markdown_links(self) -> None:
        untrusted = (
            "Hola @juanmlf y @org-team! <script>alert(1)</script> "
            "<!-- ai-tools-ci-feedback --> "
            "[click](https://evil.test) | `code`\nsegunda línea"
        )
        sanitized = sanitize_detail(untrusted)
        self.assertNotIn("@juanmlf", sanitized)
        self.assertIn("@\u200bjuanmlf", sanitized)
        self.assertNotIn("<script>", sanitized)
        self.assertIn("&lt;script&gt;", sanitized)
        self.assertNotIn("<!--", sanitized)
        self.assertNotIn("[click](https://evil.test)", sanitized)
        self.assertNotIn("\n", sanitized)

    def test_renders_failure_and_green_sticky_comments_and_summary(self) -> None:
        issues = [
            Issue(
                rule_id="missing_required_file",
                file="skills/calculo-FTE/README.md",
                detail="calculo-FTE: falta README.md.",
            ),
            Issue(
                rule_id="inventory_out_of_sync",
                file="tests/inventory.json",
                detail="global_skills (agregados: calculo-FTE)",
            ),
        ]
        fail_payload = build_payload(issues, passed=False, pr_number=10)
        fail_comment = render_pr_comment(
            fail_payload,
            run_url="https://github.com/juanmlf/cursor-ai-tools/actions/runs/12345",
        )
        self.assertTrue(fail_comment.startswith(COMMENT_MARKER))
        self.assertIn("python3 tests/test_inventory.py --update", fail_comment)
        self.assertIn("python3 tests/run.py -v", fail_comment)
        self.assertIn("https://github.com/juanmlf/cursor-ai-tools/actions/runs/12345", fail_comment)

        summary = render_job_summary(fail_payload)
        self.assertIn("| Archivo | Regla | Detalle | Cómo arreglarlo |", summary)

        annotations = render_github_annotations(issues)
        self.assertEqual(len(annotations), 2)
        self.assertTrue(annotations[0].startswith("::error file=skills/calculo-FTE/README.md,"))

        green_payload = build_payload([], passed=True, pr_number=10)
        green_comment = render_pr_comment(green_payload)
        self.assertTrue(green_comment.startswith(COMMENT_MARKER))
        self.assertIn("en verde", green_comment)


if __name__ == "__main__":
    unittest.main()
