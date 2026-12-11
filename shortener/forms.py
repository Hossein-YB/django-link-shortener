from django.forms import ModelForm
from .models import ShortLink


class ShortLinkForms(ModelForm):
    class Meta:
         model = ShortLink
         fields = ["orginal_link", ]

         