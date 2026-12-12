from django.test import SimpleTestCase
from django.urls import reverse


class SeparatorLintTests(SimpleTestCase):
    def test_accepts_optional_end_commas_and_trailing_whitespace(self):
        for trailing_comma, separator, blank_line in (
            (",", "\n", ""),
            (",", " \n", ""),
            ("", "\n", "\n"),
        ):
            with self.subTest(
                trailing_comma=trailing_comma,
                separator=separator,
                blank_line=blank_line,
            ):
                entry = separator.join(
                    (
                        "@article{reference,",
                        "  author = {Carter, Jo},",
                        "  title = {A Sample Article},",
                        "  journal = {Journal of Examples},",
                        "  year = {2026}" + trailing_comma,
                        blank_line + "}",
                    )
                )
                response = self.client.post(reverse("validate"), {"file": entry})
                self.assertNotContains(response, "missing comma")

    def test_entry_preview_preserves_submitted_whitespace(self):
        title_line = "  title = {A Sample Article}, \t  "
        whitespace_line = " \t  "
        entry = "\n".join(
            (
                "@article{reference,",
                "  author = {Carter, Jo},",
                title_line,
                whitespace_line,
                "  journal = {Journal of Examples},",
                "  year = {2026}",
                "}",
            )
        )
        response = self.client.post(reverse("validate"), {"file": entry})
        self.assertContains(
            response, title_line + "<br />" + whitespace_line + "<br />"
        )
        self.assertNotContains(response, "missing comma")

    def test_reports_missing_comma_between_fields(self):
        entry = """@article{reference,
  author = {Carter, Jo},
  title = {A Sample Article}
  journal = {Journal of Examples},
  year = {2026}
}"""
        response = self.client.post(reverse("validate"), {"file": entry})
        self.assertContains(
            response, "missing comma at end of line, at 'title' field definition."
        )
