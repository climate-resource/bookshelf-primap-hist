from pathlib import Path
from unittest import TestCase

from bookshelf.publisher.recipe import load_record_recipe


class DiscoveryTest(TestCase):
    """Check the fields the publisher resolves after applying book overrides."""

    def test_release_metadata(self) -> None:
        """Keep the source release and the narrower explorer coverage distinct."""
        root = Path(__file__).resolve().parents[1]
        recipe = load_record_recipe(root / "bookshelf.yaml")
        book = recipe.resolve("v2.8")
        record = book.discovery
        self.assertEqual(book.visibility, "public")
        self.assertEqual(record.doi, "10.5281/zenodo.22876287")
        self.assertEqual(record.release_url, f"https://doi.org/{record.doi}")
        self.assertEqual(book.license, "CC-BY-NC-SA-4.0")
        self.assertEqual(record.homepage_url, "https://primap.org/primap-hist/")
        self.assertEqual(
            record.documentation_url,
            "https://www.climate-resource.com/tools/primap-hist",
        )
        self.assertIn("1750 to 2025", record.description or "")
        self.assertIn("kilotonnes per year", record.description or "")
        self.assertIn("1850", record.intended_uses or "")
        self.assertIn("provisional", record.limitations or "")
        self.assertEqual(recipe.resolve("v2.6").license, "CC-BY-4.0")
