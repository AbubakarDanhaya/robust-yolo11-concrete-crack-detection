
from pathlib import Path
import math
from collections import Counter

ROOT = Path(__file__).resolve().parent
SPLITS = ["train", "val", "test"]

for split in SPLITS:
    label_dir = ROOT / "labels" / split
    issues = Counter()
    samples = []
    total_rows = 0
    valid_rows = 0

    for path in sorted(label_dir.glob("*.txt")):
        for line_no, line in enumerate(path.read_text().splitlines(), 1):
            if not line.strip():
                continue

            total_rows += 1
            parts = line.split()
            problems = []

            if len(parts) != 5:
                issues["Malformed rows"] += 1
                samples.append((path.name, line_no, "Wrong number of values"))
                continue

            try:
                class_id = int(parts[0])
                x, y, w, h = map(float, parts[1:])
            except ValueError:
                issues["Non-numeric values"] += 1
                samples.append((path.name, line_no, "Non-numeric value"))
                continue

            if not all(math.isfinite(v) for v in [x, y, w, h]):
                issues["Non-finite values"] += 1
                samples.append((path.name, line_no, "NaN or infinity"))
                continue

            if class_id != 0:
                issues["Wrong class ID"] += 1
                problems.append("class ID is not 0")

            if not (0 <= x <= 1 and 0 <= y <= 1):
                issues["Center outside normalized range"] += 1
                problems.append("center outside [0, 1]")

            if not (0 < w <= 1 and 0 < h <= 1):
                issues["Invalid width/height"] += 1
                problems.append("width or height outside (0, 1]")

            if 0 <= x <= 1 and 0 <= y <= 1 and 0 < w <= 1 and 0 < h <= 1:
                if (
                    x - w / 2 < -1e-9
                    or y - h / 2 < -1e-9
                    or x + w / 2 > 1 + 1e-9
                    or y + h / 2 > 1 + 1e-9
                ):
                    issues["Boxes crossing image boundaries"] += 1
                    problems.append("box crosses image boundary")

            if problems:
                if len(samples) < 15:
                    samples.append((path.name, line_no, "; ".join(problems)))
            else:
                valid_rows += 1

    print(f"\n{'=' * 55}")
    print(f"{split.upper()} DIAGNOSTIC")
    print("=" * 55)
    print(f"Total annotation rows: {total_rows}")
    print(f"Valid rows: {valid_rows}")

    for issue, count in issues.items():
        print(f"{issue}: {count}")

    print("\nExamples of flagged annotations:")
    for filename, line_no, reason in samples:
        print(f"{filename}, line {line_no}: {reason}")

print("\nDIAGNOSTIC COMPLETE")
