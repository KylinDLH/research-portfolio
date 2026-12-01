# Dunhuang manuscripts | Generating glyphs and finding their sources

## Reference-conditioned generation

I investigated how to preserve the identity of a target character while taking handwriting cues from other glyphs in the same manuscript. In the raster-generation experiments, I fine-tuned FontDiffuser on 11,757 registered samples spanning 625 characters and 408 manuscripts. Training comprised 70,000 base updates and 30,000 style-contrastive updates. I compared single-reference and three-reference conditioning and inspected cases where a model copied too much structure from the input.

In a separate ManuscriptVec evaluation for native SVG generation, I organized 8,917 audited glyph records by manuscript. The fixed protocol contains 463 validation and 464 test episodes. Each episode pairs one target with three distinct reference characters from its manuscript. Keeping the reference identities fixed makes two checkpoints comparable on the same handwriting evidence.

![Same-manuscript comparison showing a standard character, generated handwriting and the original manuscript occurrence](../../gallery/dunhuang-generation.jpg)

In this P.2537 comparison, read each row from the standard form to the generated glyph and then to a historical occurrence of the same character. The manuscript occurrence served as a visual comparison after generation.

## Visual database

I built a search application with React and TypeScript and read-only retrieval interfaces. It indexes 9,845 character labels and 2,231,419 image-to-provenance mappings. A user can open a character, select a glyph occurrence, and locate its region on the manuscript page.

### Follow one character through the collection

| Find a character | Inspect its occurrences |
| --- | --- |
| [![Character lookup showing the radical and matching characters](../../gallery/dunhuang-index.jpg)](../../gallery/dunhuang-index.jpg) | [![The source records for 佛 with thumbnail images and manuscript identifiers](../../gallery/dunhuang-sources.jpg)](../../gallery/dunhuang-sources.jpg) |

Selecting **佛** opens its [character record](../../gallery/dunhuang-character.jpg). The sources tab lists individual occurrences. The example below follows the image link on that screen to **CUHK 1981.0112, image 12**. The red box marks the region requested by the original crop coordinates.

![The selected glyph beside its full manuscript image, with the source region outlined in red](../../gallery/dunhuang-source-page.jpg)

Manuscript image credit: CUHK 1981.0112, served by the Dunhuang document image collection. [Open the source image](https://dlcdata.mgk.org.cn/iiif/469ebd88c24a4ff1905d6aaa922b07d1/v3/CHN.CUHK@1981.0112@WX.Chs@12/full/800,/0/default.jpg) · [Open the exact glyph crop](https://dlcdata.mgk.org.cn/iiif/469ebd88c24a4ff1905d6aaa922b07d1/v3/CHN.CUHK@1981.0112@WX.Chs@12/169,2739,165,154/full/full/0.jpg)

### Browse by manuscript

![Manuscript browser showing the search and manuscript-selection panes](../../gallery/manuscript-browser.png)

This screen starts from a manuscript identifier. Selecting a volume lets the reader explore its character records. Before a glyph enters the index, the project also checks its vector representation. [inspect_svg.py](inspect_svg.py) exposes the original audit parser with a small command-line interface. Run `python3 inspect_svg.py sample.svg` to inspect the viewBox, explicit command letters, and empty paths. [Original resource repository](https://github.com/KylinDLH/DunhuangRescources) (collaborator access).

[provenance.sql](provenance.sql) is a miniature example created for this portfolio. Its fictional records illustrate why a character label, a glyph occurrence, and a reference image need separate identifiers. Run `sqlite3 :memory: < projects/dunhuang/provenance.sql` to find two occurrences of the same character on different pages.
