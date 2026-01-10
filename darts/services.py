from .logic import MatchHandler

def start_match(type, num_sets, num_legs, player_id_list):
    match_handler = MatchHandler(type, num_sets, num_legs, player_id_list)
    return match_handler.match_id