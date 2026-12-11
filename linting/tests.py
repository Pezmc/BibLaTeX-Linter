from django.contrib.auth.models import AnonymousUser, User
from django.test import RequestFactory, SimpleTestCase, TestCase
from django.urls import reverse

from .views import index


class SimpleTest(TestCase):
    def setUp(self):
        # Every test needs access to the request factory.
        self.factory = RequestFactory()

    def test_details(self):
        # Create an instance of a GET request.
        request = self.factory.get("/")
        request.user = AnonymousUser()

        # Test my_view() as if it were deployed at /customer/details
        response = index(request)
        self.assertEqual(response.status_code, 200)



class BraceLintTests(SimpleTestCase):
    def test_reports_unbalanced_braces_in_a_quoted_field(self):
        for title in ('"{Title"', '"Title}{"'):
            with self.subTest(title=title):
                response = self.client.post(
                    reverse("validate"),
                    {
                        "file": f"""@misc{{example,
    author = {{Ada Example}},
    title = {title},
    year = "2021"
}}"""
                    },
                )

                self.assertContains(response, "unbalanced braces in field values")
                self.assertContains(response, "# entries with unbalanced braces: 1")
                self.assertEqual(response.context["problemCount"], 1)

    def test_accepts_balanced_nested_braces_across_lines(self):
        response = self.client.post(
            reverse("validate"),
            {
                "file": r"""@misc{example,
    author = {Ada Example},
    title = "A {Title
        with {nested} groups}",
    howpublished = "\url{https://example.org}",
    year = "2021"
}"""
            },
        )

        self.assertNotContains(response, "unbalanced braces in field values")
        self.assertEqual(response.context["problemCount"], 0)
