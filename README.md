# PipNPips Media

Bilder für geplante Instagram-Posts von @pipnpips.

## Automatischer Tagespost

- `tools/build_post.py <lektion> <datum>` baut ein Karussell aus Gold Desk (`tools/goldesk.html`) und legt Bilder plus `post.json` unter `posts/<datum>-lektion-NN/` ab.
- `state.json` merkt sich die nächste Lektion und den Verlauf.
- Ein geplanter Claude-Task baut jeden Tag die nächste Lektion, lädt sie hier hoch und plant sie über Buffer für 19:00 Uhr.
