from django.core.cache import cache

class MatchCache:

    @classmethod
    def get(cls, match_id):
        return cache.get(f"match_{match_id}")

    @classmethod
    def set(cls, match_id, value):
        return cache.set(f"match_{match_id}", value)

    @classmethod
    def add(cls, match_id, value):
        return cache.add(f"match_{match_id}", value)

    @classmethod
    def delete(cls, match_id):
        return cache.delete(f"match_{match_id}")
