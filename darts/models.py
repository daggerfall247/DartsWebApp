import uuid

#from django.db import models
#from django.db.models import Q
#from django.utils.translation import gettext_lazy as _

from profiles.models import User
from .choices import *
from .managers import MatchManager


class Match(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
    )
    type = models.SmallIntegerField(
        blank=False,
        choices=MatchTypeChoices,
        default=MatchTypeChoices.T_501,
    )
    num_sets = models.PositiveSmallIntegerField(
        blank=False,
        default=1,
        help_text="Win condition, First to n sets wins the match",
    )
    num_legs = models.PositiveSmallIntegerField(
        blank=False,
        default=3,
        help_text="Win condition. First to n legs wins the set",
    )
    players = models.ManyToManyField(
        User,
        through="MatchUser",
        related_name="matches",
    )

    objects = MatchManager()

    def add_set(self):
        index = Set.objects.filter(match_id=self.id).count()
        _set = Set(match_id=self.id, index=index)
        _set.save()
        for player in self.players.all():
            _set.add_player(player.id)

        _set.add_leg()


    def add_player(self, player_id):
        order = MatchUser.objects.filter(match_id=self.id).count()
        MatchUser(match_id=self.id, player_id=player_id, order=order).save()

class MatchUser(models.Model):
    pk = models.CompositePrimaryKey("match_id", "player_id")
    match = models.ForeignKey(
        Match,
        on_delete=models.CASCADE
    )
    player = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    winner = models.BooleanField(
        blank=False,
        default=False,
    )
    order = models.PositiveSmallIntegerField(
        blank=False,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["match", "player"],
                name="unique_match_player"
            )
        ]

class Set(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
    )
    index = models.PositiveSmallIntegerField(
        blank=False,
        default=0,
    )
    match = models.ForeignKey(
        Match,
        models.CASCADE,
    )
    players = models.ManyToManyField(
        User,
        through="SetUser",
        related_name="sets",
    )

    def add_leg(self):
        index = Leg.objects.filter(set_id=self.id, match_id=self.match_id).count()
        leg = Leg(match_id=self.match_id, set_id=self.id, index=index)
        leg.save()
        for player in self.players.all():
            leg.add_player(player.id)

    def add_player(self, player_id):
        order = SetUser.objects.filter(set_id=self.id).count()
        SetUser(set_id=self.id, player_id=player_id, order=order).save()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['match_id', 'index'], name='unique_set_index_per_match')
        ]

class SetUser(models.Model):
    pk = models.CompositePrimaryKey("set_id", "player_id")
    set = models.ForeignKey(
        Set,
        on_delete=models.CASCADE
    )
    player = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    order = models.PositiveSmallIntegerField(
        blank=False,
    )
    winner = models.BooleanField(
        blank=False,
        default=False,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["set", "player"],
                name="unique_set_player"
            )
        ]

class Leg(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
    )
    index = models.PositiveSmallIntegerField(
        blank=False,
        default=0,
    )
    match = models.ForeignKey(
        Match,
        models.CASCADE,
        blank=False,
        related_name="legs",
    )
    set = models.ForeignKey(
        Set,
        models.CASCADE,
        related_name="legs",
    )
    players = models.ManyToManyField(
        User,
        through="LegUser",
        related_name="legs",
    )

    def add_throw(self):
        pass

    def add_player(self, player_id):
        order = LegUser.objects.filter(leg_id=self.id).count()
        LegUser(leg_id=self.id, player_id=player_id, order=order).save()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['match_id', 'set_id', 'index'], name='unique_leg_index_per_match_and_set')
        ]

class LegUser(models.Model):
    pk = models.CompositePrimaryKey("leg_id", "player_id")
    leg = models.ForeignKey(
        Leg,
        on_delete=models.CASCADE
    )
    player = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    order = models.PositiveSmallIntegerField(
        blank=False,
    )
    winner = models.BooleanField(
        blank=False,
        default=False,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["leg", "player"],
                name="unique_leg_player"
            )
        ]

class Throw(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
    )
    index = models.PositiveSmallIntegerField(
        blank=False,
        default=0,
    )
    score = models.PositiveSmallIntegerField(
        blank=True,
        null=True,
        default=None
    )
    arrow_1 = models.CharField(
        max_length=3,
        blank=True,
        choices=ArrowChoices,
        default=ArrowChoices.NS
    )
    arrow_2 = models.CharField(
        max_length=3,
        blank=True,
        choices=ArrowChoices,
        default=ArrowChoices.NS
    )
    arrow_3 = models.CharField(
        max_length=3,
        blank=True,
        choices=ArrowChoices,
        default=ArrowChoices.NS
    )
    match = models.ForeignKey(
        Match,
        models.CASCADE,
        related_name="throws",
    )
    set = models.ForeignKey(
        Set,
        models.CASCADE,
        related_name="throws",
    )
    leg = models.ForeignKey(
        Leg,
        models.CASCADE,
        related_name="throws",
    )
    player = models.ForeignKey(
        User,
        models.DO_NOTHING,
        related_name="throws",
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                name='unique_throw_index_per_match_set_and_leg',
                fields=['match_id', 'set_id', 'leg_id', 'index']
            ),
        ]
