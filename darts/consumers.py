import json

from asgiref.sync import async_to_sync

from channels.generic.websocket import AsyncWebsocketConsumer

from .replay import MatchCache


class MatchConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.match_id = self.scope['url_route']['kwargs']['match_id']
        self.match_group_name = f"match_{self.match_id}"

        await self.channel_layer.group_add(self.match_group_name, self.channel_name)
        await self.accept()
        await self.send(text_data=json.dumps({"cached_data": MatchCache.get(self.match_id)}))

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.match_group_name, self.channel_name)

    async def throw_data(self, event):
        throw_data = event["throw_data"]

        # Send message to WebSocket
        await self.send(text_data=json.dumps({"throw_data": throw_data}))