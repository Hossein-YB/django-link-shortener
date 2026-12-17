from django import forms
from .models import ShortLink


class ShortLinkForm(forms.ModelForm):
    class Meta:
        model = ShortLink
        fields = ["original_link"]
        widgets = {
            "original_link": forms.URLInput(attrs={
                "placeholder": "https://example.com/your-long-link...",
                "class": (
                    "flex-1 w-full rounded-xl border border-alabaster-grey bg-alabaster-grey/25 "
                    "px-4 py-3 text-sm text-prussian-blue placeholder:text-prussian-blue/45 "
                    "focus:bg-white focus:outline-none focus:ring-2 focus:ring-orange focus:border-orange transition"
                ),
            })
        }
