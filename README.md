# django-perfume-math

Reusable MIT Django app providing mass-based perfumery formulation validators, forms, pure arithmetic helpers, and self-contained zero-credit-link template tags — developed by [Perfume Bench](https://perfumebench.com/).

> **Disclaimer:** Formulation arithmetic tool for educational and bench planning use only — verify safety, allergen, and regulatory compliance against official IFRA Standards and supplier SDS/IFRA certificates.

## Features

- **Zero frontend credit links:** Rendered widget HTML contains zero `<a>` tags and zero `http(s)://` URLs.
- **Strictly caller-supplied limits & costs:** Zero copyrighted IFRA Standards/RIFM tables or third-party retail prices embedded.
- **Django Validators:** `validate_positive_mass`, `validate_stock_strength`, `validate_transfer_loss`, `validate_cas_number`.
- **Django Forms:** `DilutionForm`, `BatchPlanForm`, `ConstituentLimitForm`.
- **Template Tags (`{% load perfume_math_tags %}`):**
  - `{% perfume_dilution_summary mass=50 source_percent=100 target_percent=10 mode="final" %}`
  - `{% perfume_batch_summary finished_mass=500 concentrate_percent=15 loss_percent=4 fill_mass=42.5 %}`
  - `{% perfume_limit_check formula_percent=20 stock_percent=100 constituent_percent=40 fragrance_percent=15 user_limit_percent=1.5 %}`
- **Optional CC0-1.0 Wikidata molecular identifiers:** 16 verified CAS / PubChem CID / Wikidata QID records with revision provenance.

## Documentation & Companion Web Tools

- [Perfume Bench Tools](https://perfumebench.com/tools)
- [Formula Builder](https://perfumebench.com/tools/formula-builder) · [Dilution Calculator](https://perfumebench.com/tools/dilution-calculator) · [Batch Calculator](https://perfumebench.com/tools/batch-calculator)
- [Safety Disclaimer](https://perfumebench.com/safety-disclaimer)
