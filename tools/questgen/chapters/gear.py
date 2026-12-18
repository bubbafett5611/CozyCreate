from qlib import *
import qlib

ch = Chapter('gear', 'Gearing Up', qlib.G['adv'], 1, 'minecraft:diamond_sword',
             subtitle='Enchanting, loot, armor and trinkets')
ch.autofocus = 'root'
AE = 'apotheosis:enchanting/'
AA = 'apotheosis:affix/'

ch.q('root', 0, 0, deps=['welcome:welcome'], shape='gear', size=2.0, icon='minecraft:iron_chestplate',
     title='Gearing Up', sub='Ready for anything',
     desc=['Adventuring is more fun when you are well equipped. This chapter covers enchanting with &5Apotheosis&r, loot with affixes and gems, special armor, and handy &eArtifacts&r.'],
     tasks=[check('Suit up')], rewards=[r_item('minecraft:iron_ingot', 8)])
ch.q('capstone', 12, 0, deps=['ench80', 'mythic', 'adv_neth', 'artifacts3'], shape='gear', size=1.75, icon='minecraft:netherite_chestplate',
     title='Legendary Hero', sub='Armed to the teeth',
     desc=['Top-tier enchantments, mythic loot and a pocketful of artifacts. Monsters should be afraid of you now.'],
     tasks=[check('Nothing can stop me')], rewards=[r_crate('epic'), r_xp(25)])

# ---- Enchanting (Apotheosis) ----
ch.q('ench', 2, -1.5, deps=['root'], icon='minecraft:enchanting_table', title='The Secrets of Enchanting', sub='Apotheosis enchanting',
     desc=['&5Apotheosis&r reworks enchanting. Bookshelves now give three stats: &eEterna&r (max level), &eQuanta&r (randomness) and &eArcana&r (more and rarer enchantments). The table shows your stats, and JEI shows what each shelf adds.'],
     tasks=[adv(AE + '30ench', 'Enchant an item at level 30', icon='minecraft:enchanting_table')], rewards=[r_item('minecraft:lapis_lazuli', 16)])
ch.q('hellshelf', 4, -1.5, deps=['ench'], icon='apotheosis:hellshelf', title='Shelves from Hell', sub='Hellshelf and Seashelf',
     desc=['Better shelves mean higher levels. The &cHellshelf&r is made with Nether materials, the &bSeashelf&r with ocean ones.'],
     tasks=[item('apotheosis:hellshelf'), item('apotheosis:seashelf')], rewards=[r_xp(5)])
ch.q('ench60', 6, -1.5, deps=['hellshelf'], icon='apotheosis:infused_hellshelf', title='Mastering Hell and Sea', sub='Level 60',
     desc=['Infuse your shelves (enchant them in the table!) to push past level 30. Enchant something at level 60.'],
     tasks=[adv(AE + '60ench', 'Enchant at level 60', icon='apotheosis:infused_hellshelf')], rewards=[r_crate('rare')])
ch.q('ench80', 8, -1.5, deps=['ench60'], shape='hexagon', icon='apotheosis:deepshelf', title='From the Depths', sub='Level 80',
     desc=['The &eDeepshelf&r reaches even higher. Activate a Dormant Deepshelf and enchant at level 80.'],
     tasks=[adv(AE + '80ench', 'Enchant at level 80', icon='apotheosis:deepshelf')], rewards=[r_crate('rare')])
ch.q('ench100', 10, -1.5, deps=['ench80'], optional=True, icon='apotheosis:draconic_endshelf', title='Draconic Enchanting', sub='Level 100',
     desc=['The &eEndshelf&r needs Infused Dragon\'s Breath. With the best shelves you can enchant at level 100!'],
     tasks=[adv(AE + '100ench', 'Enchant at level 100', icon='apotheosis:draconic_endshelf')], rewards=[r_crate('epic')])
ch.q('library', 6, -3, deps=['ench60'], optional=True, icon='apotheosis:library', title='Enchantment Library', sub='Store your books',
     desc=['The &eEnchantment Library&r stores enchantments from books, so you can pull out exactly the book you want later.'],
     tasks=[item('apotheosis:library')], rewards=[r_xp(5)])
ch.q('infuser', 2, -3, deps=['ench'], icon='enchantinginfuser:enchanting_infuser', title='Pick and Choose', sub='Enchanting Infuser',
     desc=['The &eEnchanting Infuser&r lets you choose exactly which enchantments you want, for a price in levels. The &eAdvanced&r version can also modify, remove and repair.'],
     tasks=[item('enchantinginfuser:enchanting_infuser')], rewards=[r_xp(5)])
ch.q('infuser2', 4, -3, deps=['infuser'], optional=True, icon='enchantinginfuser:advanced_enchanting_infuser', title='Fine Tuning', sub='Advanced Enchanting Infuser',
     desc=['Choose, modify and remove enchantments, and repair your gear with levels.'],
     tasks=[item('enchantinginfuser:advanced_enchanting_infuser')], rewards=[r_xp(10)])

# ---- Affixes & gems (Apotheosis adventure) ----
ch.q('affix', 2, 1.5, deps=['root'], icon='apotheosis:common_material', title='Loot!', sub='Apothic affixes',
     desc=['Monsters and chests can drop gear with &eaffixes&r: bonus stats and special powers, sorted by rarity.'],
     tasks=[adv(AA + 'root', 'Find an item with an affix', icon='minecraft:iron_sword')], rewards=[r_xp(5)])
ch.q('salvage', 4, 1.5, deps=['affix'], icon='apotheosis:salvaging_table', title='Waste Not', sub='Salvaging Table',
     desc=['Break unwanted affix gear down at a &eSalvaging Table&r for rarity materials.'],
     tasks=[item('apotheosis:salvaging_table')], rewards=[r_xp(3)])
ch.q('reforge', 6, 1.5, deps=['salvage'], icon='apotheosis:reforging_table', title='Reforged', sub='Reforging Table',
     desc=['Use rarity materials at a &eReforging Table&r to reroll an item\'s affixes, or raise its rarity.'],
     tasks=[item('apotheosis:reforging_table')], rewards=[r_crate('common')])
ch.q('rare', 8, 1.5, deps=['reforge'], icon='apotheosis:rare_material', title='Rare Find', sub='Rare and epic loot',
     desc=['Get your hands on a &9Rare&r affix item, then an &5Epic&r one.'],
     tasks=[adv(AA + 'rare', 'Rare affix item', icon='apotheosis:rare_material'), adv(AA + 'epic', 'Epic affix item', icon='apotheosis:epic_material')],
     rewards=[r_crate('rare')])
ch.q('mythic', 10, 1.5, deps=['rare'], shape='hexagon', icon='apotheosis:mythic_material', title='Mythic', sub='The best of the best',
     desc=['&6Mythic&r loot is extremely rare and extremely powerful.'],
     tasks=[adv(AA + 'mythic', 'Mythic affix item', icon='apotheosis:mythic_material')], rewards=[r_crate('epic')])
ch.q('gem', 4, 3, deps=['affix'], icon='apotheosis:gem', title='Shiny Rocks', sub='Gems and sockets',
     desc=['&eGems&r drop from monsters. Put them into gear with &esockets&r for extra bonuses. A &eSigil of Socketing&r adds a socket.'],
     tasks=[adv(AA + 'gem', 'Find a gem', icon='apotheosis:gem'), adv(AA + 'socket', 'Socket a gem', icon='apotheosis:sigil_of_socketing')], rewards=[r_xp(10)])
ch.q('gem_cut', 6, 3, deps=['gem'], optional=True, icon='apotheosis:gem_cutting_table', title='Gem Cutter', sub='Upgrade your gems',
     desc=['The &eGem Cutting Table&r uses gem dust and rarity materials to upgrade gems.'],
     tasks=[item('apotheosis:gem_cutting_table')], rewards=[r_xp(5)])
ch.q('boss', 8, 3, deps=['rare'], optional=True, icon='minecraft:wither_skeleton_skull', title='Boss Fight', sub='Apothic bosses',
     desc=['Sometimes a monster spawns as a &cboss&r: tougher, decked out in affix gear and ready to drop it. Defeat one!'],
     tasks=[adv(AA + 'boss', 'Defeat a boss', icon='minecraft:wither_skeleton_skull')], rewards=[r_crate('rare')])

# ---- Armor ----
ch.q('imm_armor', 2, -4.5, deps=['root'], icon='immersive_armors:warrior_chestplate', title='Dress for Success', sub='Immersive Armors',
     desc=['&eImmersive Armors&r adds armor sets with special perks: bone, wooden, slime, heavy, warrior, robe, steampunk, prismarine, wither and divine. Craft any piece.'],
     tasks=[tag('immersive_armors:armor', 1, title='Any Immersive Armors piece', icon='immersive_armors:warrior_chestplate')], rewards=[r_xp(5)])
ch.q('divine', 4, -4.5, deps=['imm_armor'], optional=True, icon='immersive_armors:divine_chestplate', title='Divine Protection', sub='Divine armor',
     desc=['&eDivine&r armor can deflect a hit once a minute.'],
     tasks=[item('immersive_armors:divine_chestplate')], rewards=[r_crate('rare')])
ch.q('netherite', 2, -6, deps=['root'], icon='minecraft:netherite_ingot', title='Ancient Debris', sub='Netherite',
     desc=['Dig deep in the Nether for &eAncient Debris&r and make netherite.'],
     tasks=[item('minecraft:netherite_ingot')], rewards=[r_xp(10)])
ch.q('adv_neth', 4, -6, deps=['netherite'], shape='hexagon', icon='advancednetherite:netherite_diamond_ingot', title='Even Better Netherite', sub='Advanced Netherite',
     desc=['&eAdvanced Netherite&r upgrades netherite with iron, gold, emerald or diamond for better tools and armor with extra perks.'],
     tasks=[item('advancednetherite:netherite_iron_ingot')], rewards=[r_crate('rare')])

# ---- Artifacts ----
ch.q('artifacts', 2, 4.5, deps=['root'], icon='artifacts:flippers', title='Treasure Hunter', sub='Artifacts',
     desc=['&eArtifacts&r are magical trinkets hidden in chests and dungeons: flippers, running shoes, a cloud in a bottle and many more. Wear them in your accessory slots.'],
     tasks=[adv('artifacts:amateur_archaeologist', 'Find an artifact', icon='artifacts:flippers')], rewards=[r_crate('common')])
ch.q('mimic', 4, 4.5, deps=['artifacts'], icon='artifacts:mimic_spawn_egg', title='Chest Slayer', sub='Watch your fingers',
     desc=['Not every chest is a chest. Some are &cMimics&r! Defeat one for a chance at an artifact.'],
     tasks=[adv('artifacts:chest_slayer', 'Kill a mimic', icon='artifacts:mimic_spawn_egg')], rewards=[r_crate('common')])
ch.q('artifacts3', 6, 4.5, deps=['mimic'], shape='hexagon', icon='artifacts:cloud_in_a_bottle', title='Collector', sub='Three trinkets',
     desc=['Collect any three artifacts. Which one is your favourite?'],
     tasks=[tag('artifacts:artifacts', 3, title='Any 3 artifacts', icon='artifacts:cloud_in_a_bottle')], rewards=[r_crate('rare')])
ch.q('eat_artifact', 6, 6, deps=['artifacts3'], optional=True, icon='artifacts:eternal_steak', title='Adventurous Eater', sub='Wait, you can eat that?',
     desc=['Some artifacts are edible. Have a bite.'],
     tasks=[adv('artifacts:adventurous_eater', 'Eat an artifact', icon='artifacts:eternal_steak')], rewards=[r_xp(5)])
