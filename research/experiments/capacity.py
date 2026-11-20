"""Calculate vector payload and proposed control-model sizes without dependencies."""

import argparse
import json


def main():
    """Keep payload arithmetic separate from unmeasured system overhead."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--units", type=int, default=100000)
    args = parser.parse_args()
    if args.units <= 0:
        parser.error("--units must be positive")
    per_unit = {
        "one_1024_float32": 1024 * 4,
        "two_1024_float32": 2 * 1024 * 4,
        "three_256_int8": 3 * 256,
        "three_256_int8_plus_1024_float16": 3 * 256 + 1024 * 2,
        "previous_plus_10pct_32x128_int8_tokens": 3 * 256 + 1024 * 2 + 0.1 * 32 * 128,
        "three_256bit_plus_1024_float16": 3 * 256 / 8 + 1024 * 2,
    }
    parameter_counts = {
        "ranker_32_64_1": 32 * 64 + 64 + 64 + 1,
        "router_256_64_5": 256 * 64 + 64 + 64 * 5 + 5,
        "adapter_1024_rank16": 2 * 1024 * 16,
    }
    print(json.dumps({
        "units": args.units,
        "excludes": "Text, IDs, metadata, quantizer overhead, ANN structures, runtime, and rebuild copies.",
        "vector_payload": {
            name: {"bytes": args.units * size, "decimal_mb": args.units * size / 1000000}
            for name, size in per_unit.items()
        },
        "models": {
            name: {"parameters": count, "float32_bytes": count * 4}
            for name, count in parameter_counts.items()
        },
    }, indent=2))


if __name__ == "__main__":
    main()
