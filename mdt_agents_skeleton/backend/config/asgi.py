
import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from django.urls import path
from channels.generic.websocket import AsyncJsonWebsocketConsumer

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

class MDTConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        self.case = self.scope['url_route']['kwargs']['case_id']
        self.group = f"mdt.case.{self.case}.events"
        await self.channel_layer.group_add(self.group, self.channel_name)
        await self.accept()

    async def disconnect(self, code):
        await self.channel_layer.group_discard(self.group, self.channel_name)

    async def agent_message(self, event):
        await self.send_json(event["data"])

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": URLRouter([
        path("ws/case/<str:case_id>/", MDTConsumer.as_asgi())
    ]),
})
