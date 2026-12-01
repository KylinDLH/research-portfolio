# Preserving visible ink during vectorization

Small seal script images contain fine marks, irregular contours, and gaps. I built paired examples by compositing degraded glyphs onto document textures while retaining the damaged foreground as the SVG reference. SealGlyphPairs contains 104,432 training pairs and 11,600 training-validation pairs. I adapted OmniSVG and compared fixed checkpoints on 100 fresh degradation instances from fonts and characters covered during training.

Omitted reference ink dropped from 16.48% for DocRes + Potrace to 4.23% for the adapted model on that evaluation. The [original project gallery](https://github.com/KylinDLH/detail-preserving-glyph-vectorization) shows paired outputs, thin-stroke details, and optional contour regularization.

## Try the measurement on a tiny mask

[mask_errors.py](mask_errors.py) is a standalone teaching example created for this portfolio. One pixel of a reference stroke is erased and a speck appears elsewhere. The predicted mask has the same total amount of ink, yet makes two different mistakes. Run `python3 projects/glyph-vectorization/mask_errors.py` from the repository root to see both. The example uses binary masks and illustrates the distinction used in the research.
