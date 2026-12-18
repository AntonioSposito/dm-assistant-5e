# Stat block format

One layout for every stat block, so dm-table can show and compare them quickly. It changes the layout only: every value stays as printed in the source.

```markdown
### Creature Name
<!-- statblock: F02 p.47 -->
*Size type, alignment*

- **AC** 15 · **Initiative** +2 (12) · **HP** 27 (5d8 + 5) · **Speed** 30 ft.

| STR | DEX | CON | INT | WIS | CHA |
| --- | --- | --- | --- | --- | --- |
| 12 (+1) | 14 (+2) | 12 (+1) | 10 (+0) | 10 (+0) | 8 (-1) |

- **Saving Throws** Dex +4
- **Skills** Perception +2, Stealth +4
- **Resistances** ...
- **Immunities** ...
- **Senses** Darkvision 60 ft., Passive Perception 12
- **Languages** Common
- **CR** 1 (XP 200; PB +2)

**Traits**
- ***Trait name.*** Text.

**Actions**
- ***Action name.*** Text.

**Bonus Actions** / **Reactions** / **Legendary Actions**: same layout, only if present.
```

## Rules

- **Copy, do not compute.** Every number comes from the source. Do not recalculate modifiers, averages or XP, and do not fill a missing field from another source or from memory: leave the field out.
- **Edition differences.** 2024 stat blocks print Initiative and saving throws in the ability table; 2014 ones list saving throws separately and have no Initiative. Keep what the source has; do not convert between editions.
- **Ability table.** If the source prints modifier and save columns (2024), write each cell as printed, e.g. `14 (+2, save +4)`.
- **Citation.** The `<!-- statblock: Fxx p.N -->` line records where the block starts, so the block can be cited as `[Fxx p.N]` even after reformatting. Keep the page markers of the extracted text around it.
- **Partial blocks.** A stat block split across two pages keeps both page markers in place.
