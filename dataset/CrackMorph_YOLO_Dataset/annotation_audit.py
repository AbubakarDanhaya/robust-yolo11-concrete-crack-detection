
from pathlib import Path
import math

ROOT = Path(__file__).resolve().parent
SPLITS = ["train", "val", "test"]
VALID_EXTENSIONS = {".jpg", ".jpeg", ".png"}

for split in SPLITS:
    image_dir = ROOT / "images" / split
    label_dir = ROOT / "labels" / split

    images = {
        p.stem for p in image_dir.iterdir()
        if p.is_file() and p.suffix.lower() in VALID_EXTENSIONS
    }

    labels = {p.stem: p for p in label_dir.glob("*.txt")}

    missing = images - labels.keys()
    orphan = labels.keys() - images

    empty = 0
    invalid = 0
    wrong_class = 0
    valid_boxes = 0

    for path in labels.values():
        if path.stat().st_size == 0:
            empty += 1
            continue

        for line_no, line in enumerate(path.read_text().splitlines(), 1):
            parts = line.split()

            if len(parts) != 5:
                invalid += 1
                continue

            try:
                class_id = int(parts[0])
                x, y, w, h = map(float, parts[1:])
            except ValueError:
                invalid += 1
                continue

            if not all(math.isfinite(v) for v in [x, y, w, h]):
                invalid += 1
                continue

            if class_id != 0:
                wrong_class += 1

            valid = (
                0 <= x <= 1
                and 0 <= y <= 1
                and 0 < w <= 1
                and 0 < h <= 1
                and x - w / 2 >= 0
                and y - h / 2 >= 0
                and x + w / 2 <= 1
                and y + h / 2 <= 1
            )

            if not valid:
                invalid += 1
                continue

            valid_boxes += 1

    print(f"\n{split.upper()} SPLIT")
    print("-" * 35)
    print(f"Images:             {len(images)}")
    print(f"Labels:             {len(labels)}")
    print(f"Missing labels:     {len(missing)}")
    print(f"Orphan labels:      {len(orphan)}")
    print(f"Empty labels:       {empty}")
    print(f"Invalid boxes:      {invalid}")
    print(f"Wrong class IDs:    {wrong_class}")
    print(f"Valid boxes:        {valid_boxes}")

print("\nAUDIT COMPLETE")
