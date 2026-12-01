"""Compare aligned glyph rasterizations with the overlap functions used in our smoother evaluation."""

import argparse
from PIL import Image, ImageChops, ImageOps


def binary_mask(image: Image.Image, size: int, threshold: int) -> Image.Image:
    resized = image.convert("RGB").resize((size, size), Image.Resampling.LANCZOS)
    return resized.convert("L").point(
        lambda value: 0 if value < threshold else 255,
        mode="1",
    )


def overlap(source: Image.Image, target: Image.Image) -> tuple[float, float]:
    source_ink = ImageOps.invert(source.convert("L"))
    target_ink = ImageOps.invert(target.convert("L"))
    source_area = source_ink.histogram()[255]
    target_area = target_ink.histogram()[255]
    intersection = ImageChops.multiply(source_ink, target_ink).histogram()[255]
    union = source_area + target_area - intersection
    iou = intersection / union if union else 1.0
    area_ratio = target_area / source_area if source_area else 1.0
    return iou, area_ratio


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference")
    parser.add_argument("prediction")
    parser.add_argument("--size", type=int, required=True)
    parser.add_argument("--threshold", type=int, required=True)
    args = parser.parse_args()
    if args.size < 1 or not 0 <= args.threshold <= 255:
        parser.error("Use a positive size and a threshold between 0 and 255")
    with Image.open(args.reference) as ref, Image.open(args.prediction) as pred:
        iou, ratio = overlap(binary_mask(ref, args.size, args.threshold),
                             binary_mask(pred, args.size, args.threshold))
    print(f"Ink IoU: {iou:.4f}")
    print(f"Predicted/reference ink area: {ratio:.4f}")
