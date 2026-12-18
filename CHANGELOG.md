# Changelog

## 1.0.0 — The Create 6 Update

> **Back up your world before updating.** This update moves to Create 6 and removes a few mods, so existing worlds will change.
>
> **Allocate at least 6 GB of RAM (8 GB recommended).** The pack will crash while loading on CurseForge's default 4 GB.

### Highlights
- **Create 6.0.8** (from 0.5.1j), with every Create addon updated to match.
- **Forge 47.4.28** (from 47.3.0).
- **130 mods updated.**
- **Faster loading.** Added **ModernFix** and **ImmediatelyFast**. In testing, the client started about 45% faster and the server about twice as fast.

### New quest book
- **Rebuilt from scratch: 17 chapters and 496 quests** in five groups: Getting Started, Create, Magic, Cozy Life and Adventure.
- **Create is the main path.** Kinetics leads to Brass & Automation, then All Aboard (trains), then Power & Industry. Deco opens alongside Kinetics.
- **The other chapters are open from the start**: Ars Nouveau, Iron's Spells, Botania, Witchcraft & Seeds, the Kitchen, Farm & Fish, Home Sweet Home, Storage, Travel and Gear.
- **Teams share quest progress, but each player claims their own rewards.** Rewards are modest: items, XP and three tiers of loot crates.
- **Progress from the old quest book carries over.** The welcome, quality-of-life and dimension quests keep their IDs. The dimension quests now live in the Travel chapter.

### Fixes
- **Archwood slabs can be crafted again.**
- **The server pack works again.** It's rebuilt from scratch, client-only mods are removed, and it includes `start.bat`/`start.sh` scripts that install Forge on first run.
- **World conversion.** Blocks whose IDs changed between mod versions are converted automatically instead of disappearing:
  - Macaw's doors, windows, trapdoors and paths in Biomes O' Plenty woods
  - Create: New Age energisers, which become Basic, Advanced or Reinforced
  - Diagonal Fences' Create Deco mesh fences, which become Create Deco's own mesh fences

### Added
- ModernFix and ImmediatelyFast (performance)
- Create: Dragons Plus (required by Create: Enchantment Industry)
- Iron's Lib (required by Iron's Spells 'n Spellbooks)

### Removed
These mods don't support Create 6, or depend on one that doesn't. **Their blocks and items will be removed from existing worlds.**
- CC: Tweaked (ComputerCraft)
- Advanced Peripherals
- CC:C Bridge
- Little Contraptions
- Create Recycle Everything

### Other changes in existing worlds
- **Create 6** can change or break some contraptions. Check your builds after updating.
- **Create: Enchantment Industry 2.5** is a rewrite. The Disenchanter, Hyper Experience and Ink were removed by the mod itself.
- A few items were removed by their own mods, including Farmer's Delight's basket and Corail Tombstone's Easter egg items.

### Version notes
These mods are held at specific versions for compatibility: JEI 15.32 (for Controllable), Polymorph 0.49.10, Watermedia 2.1.37 (for WaterFrames) and the release build of Steam 'n' Rails 1.7.4.
