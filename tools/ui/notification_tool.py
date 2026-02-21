from plyer import notification
from tools.base_tool import BaseTool

class NotificationTool(BaseTool):
    name = "notification"

    def run(self, intent: dict) -> str:
        notification.notify(
            title="Pichuk",
            message=intent.get("message"),
            timeout=3
        )
        return "Notification shown."