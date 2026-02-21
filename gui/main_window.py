import sys
import math
from PySide6.QtWidgets import QApplication, QWidget
from PySide6.QtCore import Qt, QTimer, QPointF
from PySide6.QtGui import (
    QPainter, QColor, QPainterPath,
    QRadialGradient, QPen, QConicalGradient
)

# =========================
# Assistant States
# =========================
STATE_IDLE = "idle"
STATE_LISTENING = "listening"
STATE_THINKING = "thinking"
STATE_SPEAKING = "speaking"


class PichukCore(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Pichuk AI")
        self.setFixedSize(600, 600)

        # Frameless, always on top, transparent
        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint
        )
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Initial state
        self.state = STATE_IDLE

        # Animation timer
        self.anim_timer = 0.0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_animation)
        self.timer.start(16)  # ~60 FPS

    # -------------------------
    # Animation loop
    # -------------------------
    def update_animation(self):
        self.anim_timer += 0.05
        self.update()

    def set_state(self, state):
        self.state = state

    # -------------------------
    # Graceful shutdown (CRITICAL FIX)
    # -------------------------
    def closeEvent(self, event):
        if self.timer.isActive():
            self.timer.stop()
        event.accept()

    # -------------------------
    # Halo effect
    # -------------------------
    def draw_halo(self, p, cx, cy):
        multiplier = 1.0
        if self.state == STATE_SPEAKING:
            multiplier = 1.8
        elif self.state == STATE_THINKING:
            multiplier = 1.4

        pulse = 45 * math.sin(self.anim_timer * multiplier)
        halo_size = 260 + pulse

        grad = QRadialGradient(cx, cy, halo_size)
        grad.setColorAt(0.0, QColor(255, 0, 50, 190))
        grad.setColorAt(0.35, QColor(180, 0, 30, 70))
        grad.setColorAt(1.0, QColor(0, 0, 0, 0))

        p.setBrush(grad)
        p.setPen(Qt.NoPen)
        p.drawEllipse(
            cx - halo_size,
            cy - halo_size,
            halo_size * 2,
            halo_size * 2
        )

    # -------------------------
    # Paint event (FULL UI)
    # -------------------------
    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)

        cx, cy = self.width() // 2, self.height() // 2

        # 1️⃣ Background halo
        self.draw_halo(p, cx, cy)

        # 2️⃣ THINKING vortex
        if self.state == STATE_THINKING:
            p.save()
            p.translate(cx, cy)

            sweep = QConicalGradient(0, 0, -self.anim_timer * 120)
            sweep.setColorAt(0.0, QColor(255, 0, 50, 60))
            sweep.setColorAt(0.15, QColor(255, 0, 50, 0))
            p.setBrush(sweep)
            p.drawEllipse(QPointF(0, 0), 160, 160)

            p.save()
            p.rotate(self.anim_timer * 50)
            for i in range(12):
                p.rotate(30)
                opacity = 120 + 135 * abs(math.sin(self.anim_timer + i))
                p.setBrush(QColor(255, 0, 60, opacity))
                p.drawRect(142, -2, 18, 4)
            p.restore()

            p.save()
            p.rotate(-self.anim_timer * 100)
            for i in range(8):
                p.rotate(45)
                p.setBrush(QColor(255, 180, 180, 220))
                p.drawRect(120, -1, 12, 2)
            p.restore()

            p.restore()

        # 3️⃣ Neon housing ring
        p.setPen(QPen(QColor(255, 0, 50, 80), 8))
        p.setBrush(QColor(12, 12, 12, 245))
        p.drawEllipse(cx - 135, cy - 135, 270, 270)

        p.setPen(QPen(QColor(255, 100, 110, 255), 2))
        p.setBrush(Qt.NoBrush)
        p.drawEllipse(cx - 135, cy - 135, 270, 270)

        # 4️⃣ Oscillating triangle
        p.save()
        p.translate(cx, cy)
        oscillation = 90 * math.sin(self.anim_timer * 0.7)
        p.rotate(oscillation)

        tri = QPainterPath()
        side = 110
        h = side * math.sqrt(3) / 2
        tri.moveTo(0, -h / 2 - 10)
        tri.lineTo(-side / 2, h / 2)
        tri.lineTo(side / 2, h / 2)
        tri.closeSubpath()

        p.setPen(QPen(QColor(255, 0, 60, 255), 4,
                      Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        p.setBrush(QColor(18, 18, 18))
        p.drawPath(tri)
        p.restore()

        # 5️⃣ LISTENING bars
        if self.state == STATE_LISTENING:
            for i in range(40):
                angle = i * 9
                bar_h = 10 + 35 * abs(
                    math.sin(self.anim_timer * 3 + i * 0.4)
                )
                p.save()
                p.translate(cx, cy)
                p.rotate(angle)
                p.setBrush(QColor(255, 50, 100, 230))
                p.drawRoundedRect(-2, -165, 4, bar_h, 2, 2)
                p.restore()

        # 6️⃣ SPEAKING shockwaves
        if self.state == STATE_SPEAKING:
            for i in range(2):
                pulse_r = 135 + (
                    50 * abs(math.sin(self.anim_timer * 4 - i * 0.5))
                )
                alpha = max(0, 180 - (pulse_r - 135) * 3.5)
                p.setPen(QPen(QColor(255, 50, 50, alpha), 3))
                p.drawEllipse(
                    cx - pulse_r,
                    cy - pulse_r,
                    pulse_r * 2,
                    pulse_r * 2
                )

        p.end()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = PichukCore()
    w.show()
    sys.exit(app.exec())