"""The reviewed core pin must match the module inherited from TailDNS."""
from pathlib import Path
import unittest

import core_manifest


class CoreManifestTest(unittest.TestCase):
    def test_reviewed_pin_matches_inherited_module(self):
        root=Path(__file__).resolve().parents[2]
        replace=next(line for line in (root/'go.mod').read_text(encoding='utf-8').splitlines()
                     if line.startswith('replace tailscale.com => '))
        module=replace.split()[-1]
        self.assertEqual(core_manifest.CORE_MODULE,module,'Inherited core advanced without review')
        self.assertTrue(module.endswith('-'+core_manifest.CORE[:12]))
        self.assertIn(f'github.com/Darkaxt/tailscale {module} {core_manifest.CORE_SUM}',
                      (root/'go.sum').read_text(encoding='utf-8').splitlines())


if __name__=='__main__':unittest.main()
