"""Popup content must stay readable when the bar is transparent."""

from pathlib import Path
import unittest


PANEL = Path(__file__).resolve().parents[2] / "Panel.qml"


class PanelColorTests(unittest.TestCase):
    def test_popup_does_not_use_wallpaper_adaptive_bar_foreground(self):
        # barForeground follows the wallpaper behind a transparent bar and can
        # turn dark, while the popup keeps its own dark surface.
        source = PANEL.read_text(encoding="utf-8")
        popup = source[source.index("Ui.KeyboardPanel {"):]
        self.assertNotIn("barForeground", popup)
        self.assertIn("panelForeground", popup)


if __name__ == "__main__":
    unittest.main()
