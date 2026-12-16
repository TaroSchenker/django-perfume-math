import os
import re
import django
from django.conf import settings

if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY="test-secret-key-perfume-math",
        INSTALLED_APPS=["django_perfume_math"],
        TEMPLATES=[
            {
                "BACKEND": "django.template.backends.django.DjangoTemplates",
                "APP_DIRS": True,
            }
        ],
    )
    django.setup()

from django.core.exceptions import ValidationError
from django.template import Context, Template
from django.test import SimpleTestCase

from django_perfume_math.calc import calculate_cost
from django_perfume_math.forms import BatchPlanForm, ConstituentLimitForm, DilutionForm
from django_perfume_math.identifiers import WIKIDATA_RECORDS, lookup_cas
from django_perfume_math.validators import (
    validate_cas_number,
    validate_positive_mass,
    validate_stock_strength,
    validate_transfer_loss,
)


class DjangoPerfumeMathTests(SimpleTestCase):
    def test_validators(self):
        validate_positive_mass(10.0)
        validate_stock_strength(15.0)
        validate_transfer_loss(4.0)
        validate_cas_number("78-70-6")
        validate_cas_number("121-33-5")
        with self.assertRaises(ValidationError):
            validate_positive_mass(0)
        with self.assertRaises(ValidationError):
            validate_stock_strength(120)
        with self.assertRaises(ValidationError):
            validate_transfer_loss(100)
        with self.assertRaises(ValidationError):
            validate_cas_number("78-70-9")  # bad check digit

    def test_dilution_form_benchmark(self):
        form = DilutionForm({"mass": 50, "source_percent": 100, "target_percent": 10, "mode": "final"})
        self.assertTrue(form.is_valid())
        res = form.compute()
        self.assertAlmostEqual(res["source_mass"], 5.0, places=6)
        self.assertAlmostEqual(res["diluent_mass"], 45.0, places=6)

        bad = DilutionForm({"mass": 50, "source_percent": 10, "target_percent": 20, "mode": "final"})
        self.assertFalse(bad.is_valid())

    def test_batch_form_benchmark(self):
        form = BatchPlanForm({"finished_mass": 500, "concentrate_percent": 15, "loss_percent": 4, "fill_mass": 42.5})
        self.assertTrue(form.is_valid())
        res = form.compute()
        self.assertAlmostEqual(res["concentrate_mass"], 78.125, places=6)
        self.assertEqual(res["bottles"], 11)
        self.assertAlmostEqual(res["remainder_mass"], 32.5, places=6)

    def test_constituent_limit_form_benchmark(self):
        form = ConstituentLimitForm(
            {
                "formula_percent": 20,
                "stock_percent": 100,
                "constituent_percent": 40,
                "fragrance_percent": 15,
                "user_limit_percent": 1.5,
            }
        )
        self.assertTrue(form.is_valid())
        res = form.compute()
        self.assertAlmostEqual(res["in_finished"], 1.2, places=6)
        self.assertTrue(res["within_user_limit"])
        self.assertAlmostEqual(res["max_fragrance_percent"], 18.75, places=6)

    def test_cost_benchmark(self):
        res = calculate_cost(65.0, 3.5, 2.0, 25.0, 20.0, 11, 60.0, mode="margin")
        self.assertAlmostEqual(res["batch_cost"], 173.5, places=6)
        self.assertAlmostEqual(res["margin"], 60.0, places=6)

    def test_template_tags_render_with_zero_links(self):
        tpl = Template(
            "{% load perfume_math_tags %}"
            "{% perfume_dilution_summary mass=50 source_percent=100 target_percent=10 mode='final' %}"
            "{% perfume_batch_summary finished_mass=500 concentrate_percent=15 loss_percent=4 fill_mass=42.5 %}"
            "{% perfume_limit_check formula_percent=20 stock_percent=100 constituent_percent=40 fragrance_percent=15 user_limit_percent=1.5 %}"
        )
        html = tpl.render(Context({}))
        self.assertIn("5.000 g", html)
        self.assertIn("78.125 g", html)
        self.assertIn("Within supplied limit", html)
        self.assertNotIn("<a ", html.lower())
        self.assertNotIn("<a>", html.lower())
        self.assertIsNone(re.search(r"https?://", html, re.IGNORECASE))

    def test_cc0_wikidata_lookup(self):
        self.assertEqual(len(WIKIDATA_RECORDS), 16)
        self.assertEqual(lookup_cas("78-70-6")["slug"], "linalool")
