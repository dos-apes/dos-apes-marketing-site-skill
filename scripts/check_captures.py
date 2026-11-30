"""Report file-level facts for local still screenshots before visual review."""

import argparse
import json
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", type=Path, nargs="+", help="Local screenshot paths")
    paths = parser.parse_args().images
    try:
        from PIL import Image
    except ImportError:
        parser.exit(2, "This optional check requires Pillow in the Python environment.\n")

    results = []
    failed = False
    for path in paths:
        result = {"file": str(path)}
        try:
            with Image.open(path) as image:
                result["size_px"] = list(image.size)
                if getattr(image, "n_frames", 1) > 1:
                    result["status"] = "multiple_frames_unchecked"
                else:
                    extrema = image.convert("RGBA").getextrema()
                    if extrema[3][1] == 0:
                        result["status"] = "fully_transparent"
                    elif all(low == high for low, high in extrema):
                        result["status"] = "single_color"
                    else:
                        result["status"] = "varying_pixels"
        except (OSError, ValueError, Image.DecompressionBombError) as error:
            result.update(status="unreadable", reason=str(error))
            failed = True
        results.append(result)
    print(json.dumps(results, indent=2))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
