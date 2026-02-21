# core/orchestrator.py

from core.intent_parser import parse_intent
from core.llm_client import LLMClient
from core.tts_engine import TTSEngine

# =========================
# SYSTEM TOOLS
# =========================
from tools.system.volume_tool import VolumeTool
from tools.system.brightness_tool import BrightnessTool
from tools.system.network_tool import NetworkTool
from tools.system.screenshot_tool import ScreenshotTool
from tools.system.screen_record_tool import ScreenRecordTool

# =========================
# APP TOOLS
# =========================
from tools.app.open_app_tool import OpenAppTool
from tools.app.close_app_tool import CloseAppTool
from tools.app.restart_app_tool import RestartAppTool
from tools.app.switch_app_tool import SwitchAppTool
from tools.app.check_app_running_tool import CheckAppRunningTool

# =========================
# TEXT / UI
# =========================
from tools.type_text_tool import TypeTextTool
from tools.clipboard_tool import ClipboardTool
from tools.ui.notification_tool import NotificationTool

# =========================
# BROWSER
# =========================
from tools.browser.browse_tool import BrowseTool
from tools.browser.url_open_tool import URLOpenTool

# =========================
# WRITING
# =========================
from tools.writing.generate_and_type_tool import GenerateAndTypeTool
from tools.writing.generate_and_clipboard_tool import GenerateAndClipboardTool

# =========================
# FILE SYSTEM
# =========================
from tools.filesystem.search_file_tool import SearchFileTool

# =========================
# MESSAGING
# =========================
from tools.messaging.whatsapp_tool import WhatsAppTool

# =========================
# NAVIGATION
# =========================
from tools.tab_control_tool import TabControlTool
from tools.navigation.desktop_nav_tool import DesktopNavTool
from tools.navigation.window_switch_tool import WindowSwitchTool

# =========================
# WEB
# =========================
from tools.web.google_search_tool import GoogleSearchTool
from tools.web.download_file_tool import DownloadFileTool


class Orchestrator:
    def __init__(self, gui=None):
        self.gui = gui
        self.llm = LLMClient()
        self.tts = TTSEngine()
        self.busy = False

        self.tools = {
            # Apps
            "open_app": OpenAppTool(),
            "close_app": CloseAppTool(),
            "restart_app": RestartAppTool(),
            "switch_app": SwitchAppTool(),
            "check_app_running": CheckAppRunningTool(),

            # Text / UI
            "type_text": TypeTextTool(),
            "clipboard": ClipboardTool(),
            "notify": NotificationTool(),

            # System
            "volume": VolumeTool(),
            "brightness": BrightnessTool(),
            "network": NetworkTool(),
            "screenshot": ScreenshotTool(),
            "screen_record": ScreenRecordTool(),

            # Browser
            "browse": BrowseTool(),
            "url_open": URLOpenTool(),

            # Writing
            "generate_and_type": GenerateAndTypeTool(self.llm),
            "generate_and_clipboard": GenerateAndClipboardTool(self.llm),

            # Files
            "search_file": SearchFileTool(),

            # Messaging
            "whatsapp": WhatsAppTool(),

            # Navigation
            "tab_control": TabControlTool(),
            "desktop_nav": DesktopNavTool(),
            "window_switch": WindowSwitchTool(),

            # Web
            "google_search": GoogleSearchTool(),
            "download_file": DownloadFileTool(),
        }

    def handle_input(self, user_text: str) -> None:
        if not user_text or self.busy:
            return

        self.busy = True

        try:
            if self.gui:
                self.gui.set_state("thinking")

            intent = parse_intent(user_text)
            intent_type = intent.get("type")

            if intent_type in self.tools:
                result = self.tools[intent_type].run(intent)
                self._speak(result)
                return

            # LLM fallback
            response = self.llm.generate(user_text)
            self._speak(response)

        finally:
            self.busy = False
            if self.gui:
                self.gui.set_state("idle")

    def _speak(self, text: str) -> None:
        if not text:
            return
        if self.gui:
            self.gui.set_state("speaking")
        self.tts.speak(text)
        if self.gui:
            self.gui.set_state("idle")