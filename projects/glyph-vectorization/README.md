# Preserving visible ink during vectorization

Small seal script images contain fine marks, irregular contours, and gaps. I built paired examples by compositing degraded glyphs onto document textures while retaining the damaged foreground as the SVG reference. SealGlyphPairs contains 104,432 training pairs and 11,600 training-validation pairs. I adapted OmniSVG and compared fixed checkpoints on 100 fresh degradation instances from fonts and characters covered during training.

Omitted reference ink dropped from 16.48% for DocRes + Potrace to 4.23% for the adapted model on that evaluation. The [original project gallery](https://github.com/KylinDLH/detail-preserving-glyph-vectorization) shows paired outputs, thin-stroke details, and optional contour regularization.

![Detail views of the same damaged strokes across methods](../../gallery/seal-detail.jpg)

[Full-resolution comparison in the original project](https://github.com/KylinDLH/detail-preserving-glyph-vectorization/blob/8f0f33ced32fbeb2fa02122065eae2716902f280/detail.png). Inspect the same stroke ending across columns before comparing aggregate scores.

### Run the contour comparison

[compare_rasters.py](compare_rasters.py) extracts the thresholding and overlap functions from the project's smoother evaluator and adds a standalone command. It reports ink intersection-over-union and the ratio of predicted to reference ink area. With Pillow installed, run:

```sh
python3 compare_rasters.py reference.png prediction.png --size 256 --threshold 128
```

Use aligned dark-on-light glyph images. Both inputs are resized to the specified square canvas. The original evaluator returns an area ratio of one for an empty reference, so interpret that ratio only for a nonempty reference.

Related development repositories include [OmniSVG training and inference](https://github.com/hanquansanren/OmniSVG-train) and [the glyph-data preparation pipeline](https://github.com/hanquansanren/hanjian_data) (collaborator access).

## Try the measurement on a tiny mask

[mask_errors.py](mask_errors.py) is a standalone teaching example created for this portfolio. One pixel of a reference stroke is erased and a speck appears elsewhere. The predicted mask has the same total amount of ink, yet makes two different mistakes. Run `python3 projects/glyph-vectorization/mask_errors.py` from the repository root to see both. The example uses binary masks and illustrates the distinction used in the research.
