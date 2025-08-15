from django.urls import path

from . import views

app_name = "darts"
urlpatterns = [
    path("", views.index, name="index"),
    path("Match/New", views.match_new, name="match_new"),
    path("Match/<uuid:match_id>", views.match_play, name="match_play"),
    path("Match/<uuid:match_id>/Details", views.match_details, name="match_details"),
]