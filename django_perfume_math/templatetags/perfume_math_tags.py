"""Zero-credit-link Django template tags for perfumery formulation summaries."""

from __future__ import annotations

from django import template
from django_perfume_math.calc import calculate_batch, calculate_dilution, check_constituent_limit

register = template.Library()


@register.inclusion_tag("django_perfume_math/dilution_card.html")
def perfume_dilution_summary(mass=50.0, source_percent=100.0, target_percent=10.0, mode="final"):
    res = calculate_dilution(float(mass), float(source_percent), float(target_percent), str(mode))
    return {"result": res}


@register.inclusion_tag("django_perfume_math/batch_card.html")
def perfume_batch_summary(finished_mass=500.0, concentrate_percent=15.0, loss_percent=4.0, fill_mass=42.5):
    res = calculate_batch(float(finished_mass), float(concentrate_percent), float(loss_percent), float(fill_mass))
    return {"result": res}


@register.inclusion_tag("django_perfume_math/limit_card.html")
def perfume_limit_check(formula_percent=20.0, stock_percent=100.0, constituent_percent=40.0, fragrance_percent=15.0, user_limit_percent=1.5):
    res = check_constituent_limit(
        sources=[
            {
                "formula_percent": float(formula_percent),
                "stock_percent": float(stock_percent),
                "constituent_percent": float(constituent_percent),
            }
        ],
        fragrance_percent=float(fragrance_percent),
        user_limit_percent=float(user_limit_percent),
    )
    return {"result": res}
