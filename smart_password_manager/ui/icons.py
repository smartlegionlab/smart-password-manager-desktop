# Copyright (©) 2026, Alexander Suvorov. All rights reserved.
from pathlib import Path
from typing import Optional

from PyQt5.QtCore import QRectF, Qt
from PyQt5.QtGui import QColor, QIcon, QPainter, QPainterPath, QPen, QPixmap

ICON_SIZES = (16, 22, 24, 32, 48, 64, 96, 128, 256, 512)
PROJECT_ICON = Path(__file__).resolve().parent.parent.parent / "data" / "icons" / "icon.png"

TILE_COLOR = "#0b0e14"
TILE_EDGE_COLOR = "#161b26"
LOCK_BODY_COLOR = "#2f8fd8"
LOCK_SHACKLE_COLOR = "#4ea1ff"
KEYHOLE_COLOR = "#0b0e14"

_cache: Optional[QIcon] = None


def render(size: int) -> QPixmap:
    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.transparent)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.Antialiasing, True)
    painter.setPen(Qt.NoPen)

    rect = QRectF(0.0, 0.0, float(size), float(size))
    radius = size * 0.22
    painter.setBrush(QColor(TILE_COLOR))
    painter.drawRoundedRect(rect, radius, radius)

    inset = size * 0.012
    edge = rect.adjusted(inset, inset, -inset, -inset)
    gradient = QColor(TILE_EDGE_COLOR)
    gradient.setAlpha(0)
    painter.setBrush(gradient)
    painter.drawRoundedRect(edge, radius * 0.95, radius * 0.95)

    body_width = size * 0.50
    body_height = size * 0.38
    body_left = (size - body_width) / 2.0
    body_top = size * 0.47
    body_radius = size * 0.055

    shackle_width = size * 0.34
    shackle_height = size * 0.24
    shackle_left = (size - shackle_width) / 2.0
    shackle_top = size * 0.24
    stroke = size * 0.078

    path = QPainterPath()
    arch_rect = QRectF(shackle_left, shackle_top, shackle_width, shackle_height)
    path.moveTo(shackle_left, body_top + body_height * 0.20)
    path.lineTo(shackle_left, shackle_top + shackle_height / 2.0)
    path.arcTo(arch_rect, 180.0, -180.0)
    path.lineTo(shackle_left + shackle_width, body_top + body_height * 0.20)

    pen = QPen(QColor(LOCK_SHACKLE_COLOR))
    pen.setWidthF(stroke)
    pen.setCapStyle(Qt.RoundCap)
    pen.setJoinStyle(Qt.RoundJoin)
    pen.setCosmetic(False)
    painter.setPen(pen)
    painter.setBrush(Qt.NoBrush)
    painter.drawPath(path)
    painter.setPen(Qt.NoPen)

    painter.setBrush(QColor(LOCK_BODY_COLOR))
    painter.drawRoundedRect(
        QRectF(body_left, body_top, body_width, body_height),
        body_radius,
        body_radius,
    )

    hole_radius = size * 0.055
    hole_center_y = body_top + body_height * 0.40
    hole_center_x = size / 2.0
    painter.setBrush(QColor(KEYHOLE_COLOR))
    painter.drawEllipse(
        QRectF(
            hole_center_x - hole_radius,
            hole_center_y - hole_radius,
            hole_radius * 2.0,
            hole_radius * 2.0,
        )
    )
    tail_width = hole_radius * 0.85
    painter.drawRoundedRect(
        QRectF(
            hole_center_x - tail_width / 2.0,
            hole_center_y,
            tail_width,
            body_height * 0.30,
        ),
        tail_width / 2.0,
        tail_width / 2.0,
    )

    painter.end()
    return pixmap


def app_icon() -> QIcon:
    global _cache
    if _cache is None:
        icon = QIcon()
        if PROJECT_ICON.exists():
            loaded = QIcon(str(PROJECT_ICON))
            if not loaded.isNull():
                icon = loaded
        if icon.isNull():
            for size in ICON_SIZES:
                icon.addPixmap(render(size))
        _cache = icon
    return _cache


def write_icon_file(path: Path, size: int = 512) -> bool:
    path = Path(path)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        return bool(render(size).save(str(path), "PNG"))
    except (OSError, RuntimeError):
        return False
