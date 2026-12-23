# audio/

Original music, as editable RGBDS asm. Four channels: two pulse, one wave, one noise.

The rule, from vision.md 7:

> Key each town's theme to its color's note in the My Chromatic Year mapping.
> **Routes are modulations** between the keys of the two towns they connect.

Doldrum to Ardor is not two songs; it is a modulation with a walk in the middle.
Write the city themes first and derive the route themes as transitions — the
overworld becomes a chromatic progression, and the rock opera stops sitting on
top of the game and starts being its level design.

## Layout

```
music/      city themes, route modulations, battle themes
sfx/        cries and effects
```

For the vertical slice: two city themes (Blanche, Slate) and one route
modulation (The Bleed).

`sung-kept/` holds sung verses the singing door no longer gives (`kept.json` says which and why, each beside its
`<id>.m4a`). `tools/singsong.py` puts them on its shelf before it asks for anything, so a book's recording made on
an empty cache still carries them.

`sung-kept/aside/` holds verses that were replaced and are only kept (`aside.json`): nothing reads them, so the
book does not sing them.
