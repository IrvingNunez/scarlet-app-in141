from django.test import TestCase


class GitHubSignInTests(TestCase):
    def test_homepage_offers_github_sign_in(self):
        response = self.client.get("/")

        self.assertContains(response, "Sign in with GitHub")
        self.assertContains(response, 'href="/accounts/login/"')

    def test_login_page_posts_to_github_provider(self):
        response = self.client.get("/accounts/login/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'action="/accounts/github/login/"')
