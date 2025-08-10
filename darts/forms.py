from django import forms
from .choices import MatchTypeChoices
from profiles.models import User

class NewMatchForm(forms.Form):
    @staticmethod
    def get_active_users():
        active_users = User.objects.filter(is_active=True)
        return [(x.id, x.username) for x in active_users]

    match_type = forms.ChoiceField(choices=MatchTypeChoices, label="Match Type")
    num_sets = forms.IntegerField(min_value=1)
    num_legs = forms.IntegerField(min_value=1)
    players = forms.ModelMultipleChoiceField(queryset=User.objects.filter(is_active=True), label="Players")