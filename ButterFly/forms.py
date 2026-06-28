from django import forms
from .models import ButterflyVarity

class butterflyVarityForm(forms.Form):
    butterfly_variety = forms.ModelChoiceField(queryset=ButterflyVarity.objects.all(), label="Select Butterfly Variety")


