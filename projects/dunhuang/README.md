# Dunhuang manuscripts | Generating glyphs and finding their sources

## Reference-conditioned generation

I investigated how to preserve the identity of a target character while taking handwriting cues from other glyphs in the same manuscript. In the raster-generation experiments, I fine-tuned FontDiffuser on 11,757 registered samples spanning 625 characters and 408 manuscripts. Training comprised 70,000 base updates and 30,000 style-contrastive updates. I compared single-reference and three-reference conditioning and inspected cases where a model copied too much structure from the input.

In a separate ManuscriptVec evaluation for native SVG generation, I organized 8,917 audited glyph records by manuscript. The fixed protocol contains 463 validation and 464 test episodes. Each episode pairs one target with three distinct reference characters from its manuscript. Keeping the reference identities fixed makes two checkpoints comparable on the same handwriting evidence.

## Visual database

I built a search application with React and TypeScript and read-only retrieval interfaces. It indexes 9,845 character labels and 2,231,419 image-to-provenance mappings. A user can open a character, select a glyph occurrence, and locate its region on the manuscript page.

[provenance.sql](provenance.sql) is a miniature example created for this portfolio. Its fictional records illustrate why a character label, a glyph occurrence, and a reference image need separate identifiers. Run `sqlite3 :memory: < projects/dunhuang/provenance.sql` to find two occurrences of the same character on different pages.
