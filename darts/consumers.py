import json

from asgiref.sync import async_to_sync

from channels.generic.websocket import AsyncWebsocketConsumer

from .cache import MatchCache


class MatchConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.match_id = self.scope['url_route']['kwargs']['match_id']
        self.match_group_name = f"score_{self.match_id}"

        await self.channel_layer.group_add(self.match_group_name, self.channel_name)
        await self.accept()
        match_handler = MatchCache.get(self.match_id)
        await self.send(text_data=json.dumps({"msgtype": "initial", "scoreline_history": match_handler.history, 'players': match_handler.usernames}))

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.match_group_name, self.channel_name)

    async def scoreline_update(self, event):
        data = event["data"]

        # Send message to WebSocket
        await self.send(text_data=json.dumps({"msgtype": "update", "data": data}))