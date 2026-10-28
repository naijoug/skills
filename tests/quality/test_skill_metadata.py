import io
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path

from support import load_checker, make_skill

checker = load_checker()


class SkillMetadataTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.skill = make_skill(self.root)

    def problems(self):
        return checker.check_metadata(self.root, None)

    def test_complete_skill_passes(self):
        self.assertEqual(self.problems(), [])

    def test_metadata_only_skill_fails_with_actionable_cli_error(self):
        (self.skill / "SKILL.md").unlink()
        errors = io.StringIO()
        with redirect_stderr(errors):
            result = checker.main(["--skills-dir", str(self.root), "--category", "all"])
        self.assertEqual(result, 1)
        self.assertIn(str(self.skill), errors.getvalue())
        self.assertIn("missing SKILL.md", errors.getvalue())

    def test_instruction_only_skill_still_requires_metadata(self):
        (self.skill / "skill.yaml").unlink()
        self.assertTrue(any("missing skill.yaml" in problem.message for problem in self.problems()))

    def test_metadata_only_skill_respects_category_filter(self):
        orphan = make_skill(self.root, "auto/orphan", "orphan")
        (orphan / "SKILL.md").unlink()
        self.assertEqual(checker.check_metadata(self.root, "manual"), [])
        problems = checker.check_metadata(self.root, "auto")
        self.assertTrue(any(problem.skill_dir == orphan and "missing SKILL.md" in problem.message for problem in problems))

    def test_policy_must_be_boolean_under_policy(self):
        invalid = [
            "# allow_implicit_invocation: false\n",
            "interface:\n  allow_implicit_invocation: false\n",
            "policy:\n  allow_implicit_invocation: true # allow_implicit_invocation: false\n",
            'policy:\n  allow_implicit_invocation: "false"\n',
            "policy:\n  allow_implicit_invocation: false\n  allow_implicit_invocation: true\n",
            "policy:\n  allow_implicit_invocation: false\npolicy:\n  allow_implicit_invocation: true\n",
        ]
        for content in invalid:
            with self.subTest(content=content):
                (self.skill / "agents/openai.yaml").write_text(content)
                self.assertTrue(checker.validate_openai_policy(self.skill, "manual"))

    def test_policy_accepts_comment_after_boolean(self):
        (self.skill / "agents/openai.yaml").write_text("policy:\n  allow_implicit_invocation: false # manual\n")
        self.assertEqual(self.problems(), [])

    def test_nested_list_cannot_borrow_another_sections_keywords(self):
        path = self.skill / "skill.yaml"
        path.write_text(path.read_text().replace("triggers:\n  keywords:", "triggers:\nother:\n  keywords:"))
        self.assertTrue(any("triggers.keywords" in problem.message for problem in self.problems()))

    def test_identity_mismatch_and_duplicate_ids_fail(self):
        path = self.skill / "SKILL.md"
        path.write_text(path.read_text().replace("ng-plan-demo", "wrong-id"))
        self.assertTrue(any("differ" in problem.message for problem in self.problems()))
        make_skill(self.root, "manual/other/demo")
        self.assertTrue(any("duplicate" in problem.message for problem in self.problems()))

    def test_empty_description_does_not_consume_next_field(self):
        path = self.skill / "SKILL.md"
        path.write_text("---\nname: ng-plan-demo\ndescription:\nmetadata: present\n---\n")
        self.assertTrue(any("description" in problem.message for problem in self.problems()))

    def test_bundled_link_check_ignores_example_commands(self):
        path = self.skill / "SKILL.md"
        original = path.read_text()
        path.write_text(original + "\n```bash\npython3 scripts/example.py\n```\n")
        self.assertEqual(self.problems(), [])
        path.write_text(original + "\n[Examples](references/missing.md)\n")
        self.assertTrue(any("broken bundled link" in problem.message for problem in self.problems()))

    def test_missing_root_is_not_a_passing_audit(self):
        self.assertTrue(checker.check_metadata(self.root / "absent", None))

    def test_conditional_reference_links_are_checked(self):
        refs = self.skill / "references"
        refs.mkdir()
        (refs / "mode.md").write_text("[Missing resource](missing.md)\n")
        self.assertTrue(any("broken bundled link" in p.message for p in self.problems()))

    def test_existing_link_outside_package_is_not_portable(self):
        outside = self.root / "shared.md"
        outside.write_text("Repository-only resource\n")
        (self.skill / "SKILL.md").write_text((self.skill / "SKILL.md").read_text() +
                                             "\n[Shared](../../../shared.md)\n")
        self.assertTrue(any("nonportable" in p.message for p in self.problems()))
