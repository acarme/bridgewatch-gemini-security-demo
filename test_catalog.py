from unittest import TestCase

from catalog import read_catalog_title


class CatalogTests(TestCase):
    def test_utf16_export(self):
        title = "Seasonal catalog for Café North"
        self.assertEqual(read_catalog_title(title.encode("utf-16")), title)
