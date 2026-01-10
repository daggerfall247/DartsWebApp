from django.db.models import Manager


# class MatchManager(Manager):
#     def from_post_request(self, request):
#         match = self.create(
#             num_sets=request.POST["num_sets"],
#             num_legs=request.POST["num_legs"],
#             type=request.POST["match_type"],
#         )
#
#         for order, player_id in enumerate(request.POST.getlist("players")):
#             match.add_player(player_id, order)
#
#         match.start()
#         return match
#
# class SetManager(Manager):
#     pass
#
# class LegManager(Manager):
#     pass
#
# class ThrowManager(Manager):
#     def create(self, **kwargs):
#         throw = super().create(**kwargs)
#         throw.update_cache()
#         return throw