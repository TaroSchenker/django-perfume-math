"""Django forms wrapping Perfume Bench mass-based formulation calculators."""

from __future__ import annotations

from django import forms
from .calc import calculate_batch, calculate_dilution, check_constituent_limit
from .validators import validate_positive_mass, validate_stock_strength, validate_transfer_loss


class DilutionForm(forms.Form):
    mass = forms.FloatField(validators=[validate_positive_mass], label="Mass (g)")
    source_percent = forms.FloatField(validators=[validate_stock_strength], label="Source strength (%)")
    target_percent = forms.FloatField(validators=[validate_stock_strength], label="Target strength (%)")
    mode = forms.ChoiceField(choices=[("final", "Target final mass"), ("source", "From source mass")], initial="final")

    def clean(self):
        cleaned = super().clean()
        src = cleaned.get("source_percent")
        tgt = cleaned.get("target_percent")
        if src is not None and tgt is not None and tgt > src:
            self.add_error("target_percent", "Target strength cannot exceed source strength by adding diluent.")
        return cleaned

    def compute(self):
        return calculate_dilution(
            mass=self.cleaned_data["mass"],
            source_percent=self.cleaned_data["source_percent"],
            target_percent=self.cleaned_data["target_percent"],
            mode=self.cleaned_data["mode"],
        )


class BatchPlanForm(forms.Form):
    finished_mass = forms.FloatField(validators=[validate_positive_mass], label="Finished mass (g)")
    concentrate_percent = forms.FloatField(min_value=0.0, max_value=100.0, label="Concentrate (%)")
    loss_percent = forms.FloatField(validators=[validate_transfer_loss], initial=0.0, label="Transfer loss (%)")
    fill_mass = forms.FloatField(validators=[validate_positive_mass], label="Bottle fill mass (g)")

    def compute(self):
        return calculate_batch(
            finished_mass=self.cleaned_data["finished_mass"],
            concentrate_percent=self.cleaned_data["concentrate_percent"],
            loss_percent=self.cleaned_data["loss_percent"],
            fill_mass=self.cleaned_data["fill_mass"],
        )


class ConstituentLimitForm(forms.Form):
    formula_percent = forms.FloatField(min_value=0.0, max_value=100.0, label="Material % in concentrate")
    stock_percent = forms.FloatField(min_value=0.0, max_value=100.0, initial=100.0, label="Stock strength (%)")
    constituent_percent = forms.FloatField(min_value=0.0, max_value=100.0, label="Constituent % in neat material")
    fragrance_percent = forms.FloatField(validators=[validate_stock_strength], label="Concentrate % in finished product")
    user_limit_percent = forms.FloatField(min_value=0.0, max_value=100.0, label="Caller-supplied finished-product limit (%)")

    def compute(self):
        return check_constituent_limit(
            sources=[
                {
                    "formula_percent": self.cleaned_data["formula_percent"],
                    "stock_percent": self.cleaned_data["stock_percent"],
                    "constituent_percent": self.cleaned_data["constituent_percent"],
                }
            ],
            fragrance_percent=self.cleaned_data["fragrance_percent"],
            user_limit_percent=self.cleaned_data["user_limit_percent"],
        )
