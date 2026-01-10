from django.urls import path

from . import views

app_name = "darts"
urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    path("Match/New", views.MatchNewView.as_view(), name="match_new"),
    path("Match/<uuid:match_id>", views.MatchPlayView.as_view(), name="match_play"),

]