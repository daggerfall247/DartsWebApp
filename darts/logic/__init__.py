from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

from profiles.models import User

from ..cache import MatchCache
from ..models import Match, MatchUser, Set, SetUser, Leg, LegUser, Throw


class MatchHandler:
    def __init__(self, type, num_sets, num_legs, player_id_list):
        self.channel_layer = get_channel_layer()
        self.type = type  # TODO: Start with 501, then use strategy pattern?
        self.num_sets = num_sets
        self.num_legs = num_legs
        self.player_ids = player_id_list
        self.usernames = [User.objects.get(id=x).username for x in player_id_list]
        self.current_player = 0

        match = Match.objects.create(
            num_sets=num_sets,
            num_legs=num_legs,
            type=type,
        )
        first_set = Set.objects.create(
            match_id=match.id,
            index=0
        )
        first_leg = Leg.objects.create(
            match_id=match.id,
            set_id=first_set.id,
            index=0
        )
        for order, player_id in enumerate(player_id_list):
            MatchUser.objects.create(match_id=match.id, player_id=player_id, order=order)
            SetUser.objects.create(set_id=first_set.id, player_id=player_id, order=order)
            LegUser.objects.create(leg_id=first_leg.id, player_id=player_id, order=order)

        self.match_id = match.id
        self.current_set_id = first_set.id
        self.current_set_index = first_set.index
        self.current_leg_id = first_leg.id
        self.current_leg_index = first_leg.index
        #...
        self.current_scoreline = {x: 501 for x in self.usernames}
        self.history = [{'current_player': self.usernames[self.current_player], 'scoreline': self.current_scoreline}]
        self.current_throw_index = 0

        self.cache()

    def parse_throw_data(self, score):
        if self.current_scoreline[self.usernames[self.current_player]] > score:
            throw = Throw.objects.create(
                match_id=self.match_id,
                set_id=self.current_set_id,
                leg_id=self.current_leg_id,
                player_id=self.player_ids[self.current_player],
                index=self.current_throw_index,
                score=score,
            )
            self.current_scoreline[self.usernames[self.current_player]] -= int(score)
        else:
            throw = Throw.objects.create(
                match_id=self.match_id,
                set_id=self.current_set_id,
                leg_id=self.current_leg_id,
                player_id=self.player_ids[self.current_player],
                index=self.current_throw_index,
                score=0,
            )
        self.current_throw_index += 1
        self.current_player = self.get_next_player()
        self.history.append({'current_player': self.usernames[self.current_player], 'scoreline': self.current_scoreline})
        self.cache()
        self.send_update()

    def get_next_player(self):
        return (self.current_player + 1) % len(self.player_ids)

    def send_update(self):
        async_to_sync(self.channel_layer.group_send)(
            f'score_{self.match_id}',
            {
                'type': 'scoreline.update',
                'data': self.history[-1]
            }
        )

    def cache(self):
        MatchCache.set(self.match_id, self)

    def close_match(self):
        MatchCache.delete(self.match_id)


