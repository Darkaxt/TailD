"""Keep the integration artwork identical to the owners' official marks."""
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[2]
ATTR = "{http://schemas.android.com/apk/res/android}"


# Original Control D paths, 44x33 viewport.
CONTROL_D = (
    "M1.43568 15.5C0.569739 15.5 -0.122974 14.7664 0.0184833 13.9121C1.27789 6.30615 7.95207 0.5 16.1713 0.5H19.5514C20.2615 0.5 20.8371 1.07563 20.8371 1.78571C20.8371 9.35991 14.697 15.5 7.1228 15.5H1.43568Z",
    "M1.43561 17.5C0.569673 17.5 -0.123043 18.2336 0.018416 19.0879C1.27783 26.6938 7.95207 32.5 16.1713 32.5H19.5514C20.2615 32.5 20.8371 31.9244 20.8371 31.2143C20.8371 23.6401 14.697 17.5 7.1228 17.5H1.43561Z",
    "M36.5513 17.5C28.9771 17.5 22.837 23.6401 22.837 31.2143C22.837 31.9244 23.4127 32.5 24.1227 32.5H27.5028C35.722 32.5 42.3962 26.6938 43.6556 19.0879C43.7971 18.2336 43.1044 17.5 42.2384 17.5H36.5513Z",
    "M42.2384 15.5C43.1044 15.5 43.7971 14.7664 43.6556 13.9121C42.3962 6.30615 35.722 0.5 27.5028 0.5H24.1227C23.4127 0.5 22.837 1.07563 22.837 1.78571C22.837 9.35991 28.9771 15.5 36.5513 15.5H42.2384Z",
)
# Tailscale dots: centre x, centre y, opacity; 26x26 viewport.
TAILSCALE_RADIUS = 3.07273
TAILSCALE = (
    (3.8696, 3.69865, "0.2"),
    (13.0879, 3.69865, "0.2"),
    (22.1919, 3.69865, "0.2"),
    (3.8696, 12.8599, "1"),
    (13.0879, 12.8599, "1"),
    (22.1919, 12.8599, "1"),
    (3.8696, 22.1919, "0.2"),
    (13.0879, 22.1919, "1"),
    (22.1919, 22.1919, "0.2"),
)


class AndroidIntegrationMarks(unittest.TestCase):
    def test_control_d_preserves_all_official_paths_and_proportions(self):
        vector = ET.parse(ROOT / "android/src/main/res/drawable/taild_brand_controld.xml").getroot()
        self.assertEqual((vector.get(ATTR + "viewportWidth"), vector.get(ATTR + "viewportHeight")), ("44", "33"))
        self.assertEqual([path.get(ATTR + "pathData") for path in vector], list(CONTROL_D))

    def test_tailscale_preserves_circle_geometry_and_dimmed_dots(self):
        vector = ET.parse(ROOT / "android/src/main/res/drawable/taild_brand_tailscale.xml").getroot()
        self.assertEqual(len(vector), len(TAILSCALE))
        for path, (cx, cy, alpha) in zip(vector, TAILSCALE):
            start = re.match(r"M([0-9.]+),([0-9.]+)a([0-9.]+),([0-9.]+)", path.get(ATTR + "pathData"))
            self.assertIsNotNone(start)
            x, y, rx, ry = map(float, start.groups())
            self.assertAlmostEqual(x + rx, cx, places=5)
            self.assertAlmostEqual(y, cy, places=5)
            self.assertEqual((rx, ry), (TAILSCALE_RADIUS, TAILSCALE_RADIUS))
            self.assertEqual(path.get(ATTR + "fillAlpha", "1"), alpha)
            self.assertEqual(path.get(ATTR + "fillColor"), "#FFFFFFFF")


if __name__ == "__main__":
    unittest.main()
