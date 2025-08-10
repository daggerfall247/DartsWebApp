from django.contrib import admin
from .models import Match, Set, Leg, Throw
# Register your models here.
admin.site.register(Match)
admin.site.register(Set)
admin.site.register(Leg)
admin.site.register(Throw)