class BaseTool:
    name = "base"

    def run(self, intent: dict) -> str:
        raise NotImplementedError("Tool must implement run()")
