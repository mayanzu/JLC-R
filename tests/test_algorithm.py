"""Checks for the runnable algorithm package."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


class AlgorithmPackageTests(unittest.TestCase):
    def test_source_closure(self):
        from verify import verify_files
        manifest = verify_files()
        self.assertEqual(len(manifest['runtime_modules']), 30)
        self.assertEqual(len(manifest['frozen_parent_sha256']), 18)

    def test_configuration(self):
        from run import load_config
        config = load_config()
        self.assertEqual(config['nodes'], 100)
        self.assertEqual(config['round_seconds'], 900)
        self.assertEqual(config['guard_listen_s'], .02)
        self.assertEqual(config['deadline_rounds'], 4)

    def test_optimized_python_cannot_skip_integrity_checks(self):
        result = subprocess.run([sys.executable, '-O', '-B', str(ROOT/'verify.py')], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('optimization disables integrity checks', result.stderr)

    def test_weather_timestamps_and_invalid_ghi(self):
        import numpy as np
        from run import build_scenario, load_config
        config = load_config()
        baseline = build_scenario(config, 123, 1, 1.0)
        count = baseline.warm + baseline.rounds + baseline.tail
        with tempfile.TemporaryDirectory(prefix='jlcr-weather-') as tmp:
            path = Path(tmp)/'ghi.csv'
            numeric = 'time,ghi\n' + ''.join(f'{i},{float(i % 100)}\n' for i in range(count))
            dates = 'time,ghi\n' + ''.join(f'2026-01-01T00:00:00Z,{float(i % 100)}\n' for i in range(count))
            path.write_text(numeric, encoding='utf-8')
            a = build_scenario(config, 123, 1, 1.0, path)
            path.write_text(dates, encoding='utf-8')
            b = build_scenario(config, 123, 1, 1.0, path)
            np.testing.assert_array_equal(a.harvest, b.harvest)
            path.write_text(dates.replace(',0.0\n', ',-1.0\n', 1), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'nonnegative'):
                build_scenario(config, 123, 1, 1.0, path)

    def test_output_must_be_outside_repository(self):
        result = subprocess.run([sys.executable, '-B', str(ROOT/'run.py'), '--seed', '123', '--days', '1', '--output', str(ROOT/'invalid_output')], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((ROOT/'invalid_output').exists())


if __name__ == '__main__':
    unittest.main()
