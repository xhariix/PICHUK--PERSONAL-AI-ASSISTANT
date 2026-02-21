from tools.base_tool import BaseTool

class ScreenRecordTool(BaseTool):
    name = "screen_record"

    def run(self, intent: dict) -> str:
        return "Screen recording feature coming soon."