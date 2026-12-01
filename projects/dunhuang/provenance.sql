-- Fictional teaching records. Coordinates are in pixels from the top left.
PRAGMA foreign_keys = ON;
CREATE TABLE page (
    id TEXT PRIMARY KEY, manuscript TEXT NOT NULL, page_number INTEGER NOT NULL,
    UNIQUE (manuscript, page_number)
);
CREATE TABLE glyph (
    id TEXT PRIMARY KEY, label TEXT NOT NULL, page_id TEXT NOT NULL REFERENCES page(id),
    x INTEGER NOT NULL CHECK (x >= 0), y INTEGER NOT NULL CHECK (y >= 0),
    width INTEGER NOT NULL CHECK (width > 0), height INTEGER NOT NULL CHECK (height > 0)
);
CREATE INDEX glyph_by_label ON glyph(label);
INSERT INTO page VALUES ('a1','demo-A',1), ('b2','demo-B',2);
INSERT INTO glyph VALUES ('g1','山','a1',12,34,16,22), ('g2','山','b2',28,9,11,21);
SELECT label, glyph.id, manuscript, page_number, x, y, width, height
FROM glyph JOIN page ON glyph.page_id = page.id
WHERE label = '山' ORDER BY manuscript, page_number, y, x;
