"""Compare an example run with the reference synthetic run."""
from pathlib import Path
import argparse
import hashlib
import json
import math
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    expected = json.loads((ROOT/'examples/expected_one_day.json').read_text(encoding='utf-8'))
    actual = json.loads((args.output/'run.json').read_text(encoding='utf-8'))
    for key, value in expected['inputs'].items():
        if actual[key] != value:
            raise ValueError(f'Input mismatch: {key}')
    with np.load(args.output/'arrays.npz') as arrays:
        for key, spec in expected['integer_arrays'].items():
            arr = arrays[key]
            digest = hashlib.sha256(arr.tobytes(order='C')).hexdigest()
            if list(arr.shape) != spec['shape'] or str(arr.dtype) != spec['dtype'] or digest != spec['sha256']:
                raise ValueError(f'Example array mismatch: {key}')
    for key, value in expected['metrics'].items():
        actual_value = actual['metrics'][key]
        if not math.isclose(float(actual_value), value, rel_tol=1e-10, abs_tol=1e-10):
            raise ValueError(f'Example metric mismatch: {key}: {actual_value} != {value}')
    print('PASS: example inputs, arrays, and metrics match the reference run')


if __name__ == '__main__':
    main()
