from django.http import HttpResponse, HttpResponseRedirect
from django.template import loader

from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

from profiles.models import User

from .forms import NewMatchForm
from .models import Match, Set, Leg, Throw
from .choices import MatchTypeChoices


# Create your views here.
def index(request):
    str_var = "Hallo, dies ist ein Text innerhalb einer Variable."
    template = loader.get_template("darts/index.html")
    context = {"str_var": str_var}
    return HttpResponse(template.render(context, request))

def match_new(request):
    context = dict()
    if request.method == "POST":
        match = Match.objects.from_post_request(request)
        return HttpResponseRedirect(f"/Match/{match.id}")
    else:
        def get_active_users():
            active_users = User.objects.filter(is_active=True)
            return [(x.id, x.username) for x in active_users]

        form = NewMatchForm()
        template = loader.get_template("darts/match_new.html")
        context["form"] = form
        context["match_types"] = MatchTypeChoices.choices
        context["active_users"] = get_active_users()
        return HttpResponse(template.render(context, request))

def match_play(request, match_id):
    try:
        _match = Match.objects.get(id=match_id)
        _set = Set.objects.filter(match_id=_match.id).order_by("-index").first()
        if not _set:
            raise Set.DoesNotExist
        _leg = Leg.objects.filter(set_id=_set.id).order_by("-index").first()
        if not _leg:
            raise Leg.DoesNotExist

    except Match.DoesNotExist:
        return HttpResponseRedirect("/")
    except Leg.DoesNotExist:
        return HttpResponseRedirect("/")
    except Set.DoesNotExist:
        return HttpResponseRedirect("/")

    context = dict()
    if request.method == "POST":
        throw = Throw.objects.create(
            match_id=_match.id,
            set_id=_set.id,
            leg_id=_leg.id,
            score=request.POST["score"],
            player_id=_match.players.first().id,
            index = Throw.objects.filter(match_id=_match.id, set_id=_set.id, leg_id=_leg.id).count(),
        )
        async_to_sync(get_channel_layer().group_send)(f"match_{_match.id}", {"type": "throw_data", "throw_data":throw.get_cache_data()})

    elif request.method == "GET":
        context["match"] = _match
        context["set"] = _set
        context["leg"] = _leg

    template = loader.get_template("darts/match_play.html")
    return HttpResponse(template.render(context, request))

def match_details(request, match_id):
    context = dict()
    try:
        match = Match.objects.get(id=match_id)
    except Match.DoesNotExist:
        return HttpResponseRedirect("/")

    context["match"] = match
    template = loader.get_template("darts/match_details.html")
    return HttpResponse(template.render(context, request))