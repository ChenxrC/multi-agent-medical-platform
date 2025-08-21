
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync

class EventBus:
    def publish(self, msg: dict):
        layer = get_channel_layer()
        group = f"mdt.case.{msg['case_id']}.events"
        async_to_sync(layer.group_send)(group, {"type":"agent.message", "data": msg})
