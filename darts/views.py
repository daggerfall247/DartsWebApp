from django.http import HttpResponse, HttpResponseRedirect
from django.template import loader
from django.views.generic import TemplateView, View

from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

from profiles.models import User

from .forms import NewMatchForm
from .models import Match, Set, Leg, Throw
from .choices import MatchTypeChoices
from .cache import MatchCache
from .services import start_match


# Create your views here.

class IndexView(View):
    def get(self, request, *args, **kwargs):
        str_var = "Hallo, dies ist ein Text innerhalb einer Variable."
        template = loader.get_template("darts/index.html")
        context = {"str_var": str_var}
        return HttpResponse(template.render(context, request))

class MatchNewView(View):
    def get(self, request, *args, **kwargs):
        def get_active_users():
            active_users = User.objects.filter(is_active=True)
            return [(x.id, x.username) for x in active_users]

        context = dict()
        template = loader.get_template("darts/match_new.html")
        context["match_types"] = MatchTypeChoices.choices
        context["active_users"] = get_active_users()
        return HttpResponse(template.render(context, request))

    def post(self, request, *args, **kwargs):
        match_id = start_match(
            request.POST["match_type"],
            request.POST["num_sets"],
            request.POST["num_legs"],
            request.POST.getlist('players')
        )
        return HttpResponseRedirect(f"/Match/{match_id}")

class MatchPlayView(View):
    def get(self, request, match_id, *args, **kwargs):
        try:
            _match = Match.objects.get(id=match_id)

        except Match.DoesNotExist:
            return HttpResponseRedirect("/")

        context = dict()
        match_handler = MatchCache.get(match_id)
        context["current_scoreline"] = match_handler.current_scoreline
        context['usernames'] = match_handler.usernames
        context["match_id"] = match_id

        template = loader.get_template("darts/match_play.html")
        return HttpResponse(template.render(context, request))

    def post(self, request, match_id, *args, **kwargs):
        match_handler = MatchCache.get(match_id)
        if match_handler is None:
            return HttpResponseRedirect("/")
        # assuming we need the score, not individual arrow values (TODO)
        score = int(request.POST["score"])
        #player_id = request.POST["player_id"]
        result = match_handler.parse_throw_data(score)

        return HttpResponse("Throw inserted")
