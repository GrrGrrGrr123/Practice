from collections import defaultdict
from typing import Callable, Any

class EventBus:
    def __init__(self):
        self._subs = defaultdict(list)

    def subscribe(self, event_name: str, handler: Callable[[Any], Any]):
        self._subs[event_name].append(handler)

    async def publish(self, event_name: str, payload: Any):
        for handler in self._subs[event_name]:
            await handler(payload)

bus = EventBus()