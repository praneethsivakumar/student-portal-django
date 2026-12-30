from django.test import SimpleTestCase
from django.urls import reverse

class PortalPageTests(SimpleTestCase):
    def test_all_pages_load(self):
        for page in ("home", "about", "add_student", "courses", "contact"):
            response = self.client.get(reverse(page))
            self.assertEqual(response.status_code, 200)
