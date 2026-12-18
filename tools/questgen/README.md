# Cozy Create quest book generator

Builds the quest book for Minecraft 1.20.1 (FTB Quests 2001.4.22): everything in `config/ftbquests/quests/` except `data.snbt`.

**Edit the chapters here, not the `.snbt` files.** A build overwrites the generated files, including any changes made in the in-game quest editor.

Needs Python 3 and no extra packages. Run from the repo root:

```powershell
python -I tools/questgen/build.py --check
```

```powershell
python -I tools/questgen/build.py
```

The first only validates. The second validates, then writes to `config/ftbquests/quests`; pass a folder to write somewhere else. Nothing is written if validation fails (unknown IDs, bad dependencies, duplicate IDs, overlapping quests). Set `QPRUNE=1` to also delete chapter files that are no longer generated.

## Files

- `chapters/*.py`: one file per chapter. The chapter list, groups and loot crates are in `build.py`.
- `qlib.py`: task, reward and chapter helpers, and the SNBT writer. It escapes a literal `&` for you.
- `qdump.json`: the item, tag, entity, advancement, biome and structure IDs that quests are checked against.
- `old_ids.md`: quest IDs kept from the original book so existing progress carries over.
- `qfind.py <kind> <regex>`: search the dump, e.g. `qfind.py items "^create:brass"`.
- `qlang.py <jar-name> [key-regex]`: read a mod's own tooltips and text. Set `QUEST_JARS` to a mods folder if it isn't in a CurseForge "Cozy Create - ..." instance.
- `test.sh`: load the quests on a throwaway Forge server (Git Bash). It replaces that server's quests. Set `QUEST_TEST_SERVER`, and `JAVA` if Java 17 isn't on your PATH.
- `dump_registries.js`: run it on a test server after mod changes, then copy the server's `kubejs/qdump.json` here. Don't put it in the pack's own `kubejs/` folder.

Quest, task and reward IDs come from the chapter and quest key, so renaming a key resets that quest's progress. Changing its text or position doesn't. Task and reward IDs also depend on their order, so add new ones at the end.

## How chapters unlock

- `welcome:welcome` opens the side chapters, and `welcome:stone_pick` opens Create.
- `create:root` opens Deco, and `create:capstone` opens Brass.
- `create_brass:capstone` opens Trains, and `create_trains:root` opens Power.
