from qlib import *
import qlib

ch = Chapter('create_deco', 'Create: Deco & Style', qlib.G['create'], 4, 'createdeco:brass_catwalk',
             subtitle='Make your factory pretty')
ch.autofocus = 'root'

ch.q('root', 0, 0, deps=['create:root'], shape='gear', size=2.0, icon='create:cut_andesite',
     title='Industrial Chic', sub='Factories can be cozy too',
     desc=['A good factory works well. A great factory looks good too! This chapter covers Create\'s decorative blocks, &eCreate Deco&r, &eRechiseled&r and more.',
           '',
           'Most stone blocks here are made in a &eStonecutter&r. Have a browse in JEI.'],
     tasks=[item('create:cut_andesite', 16)], rewards=[r_item('minecraft:stonecutter'), r_xp(3)])

# ---- Create's own ----
ch.q('stones', 2, -1.5, deps=['root'], icon='create:asurine', title='Rock Collection', sub='New stones underground',
     desc=['Create adds stones like &eAsurine&r, &eCrimsite&r, &eOchrum&r, &eVeridium&r, &eLimestone&r and &eScoria&r. Look for them in bands underground. Each has cut, polished, brick and layered versions.'],
     tasks=[item('create:asurine', 16), item('create:limestone', 16)], rewards=[r_item('create:ochrum', 16), r_item('create:veridium', 16)])
ch.q('glass', 2, 0, deps=['root'], title='Window Shopping', sub='Framed glass and fancy windows',
     desc=['&eFramed Glass&r connects into clean panes, and wood or metal &ewindows&r give buildings character.'],
     tasks=[item('create:framed_glass', 8), item('create:ornate_iron_window', 4)], rewards=[r_xp(3)])
ch.q('seats', 2, 1.5, deps=['root'], icon='create:red_seat', title='Take a Seat', sub='Sit down, relax',
     desc=['&eSeats&r come in every colour. Right-click to sit. Animals and villagers sit on them too, which is handy for train drivers!'],
     tasks=[tag('create:seats', 2, title='Any Seat', icon='create:red_seat')], rewards=[r_xp(2)])
ch.q('copycat', 4, 0, deps=['glass'], title='Copycat', sub='Look like anything',
     desc=['&eCopycat Panels&r and &eSteps&r take on the look of any block you right-click them with. Perfect for thin walls and fine detail.'],
     tasks=[item('create:copycat_panel', 4), item('create:copycat_step', 4)], rewards=[r_item('create:copycat_panel', 8)])
ch.q('cloth', 4, 1.5, deps=['seats'], icon='create:red_table_cloth', title='Set the Table', sub='Table cloths',
     desc=['&eTable Cloths&r dress up any table. In Create 6 they can also act as a little shop counter: its Ponder scene shows how.'],
     tasks=[tag('create:table_cloths', 1, title='Any Table Cloth', icon='create:red_table_cloth')], rewards=[r_xp(2)])
ch.q('postbox', 4, -1.5, deps=['stones'], icon='create:red_postbox', title='You\'ve Got Mail', sub='Postboxes',
     desc=['&ePostboxes&r are colourful mailboxes for Create\'s packages. Check the Ponder scene to see how they fit into deliveries.'],
     tasks=[tag('create:postboxes', 1, title='Any Postbox', icon='create:red_postbox')], rewards=[r_item('create:cardboard', 4)])

# ---- Create Deco ----
ch.q('catwalk', 6, -1.5, deps=['postbox'], title='Catwalk', sub='Walk this way',
     desc=['&eCreate Deco&r adds metal &ecatwalks&r and &erailings&r in andesite, iron, copper, brass, zinc and industrial iron. Great for walkways above machines.'],
     tasks=[item('createdeco:andesite_catwalk', 8), item('createdeco:andesite_catwalk_railing', 4)], rewards=[r_item('createdeco:andesite_catwalk', 8)])
ch.q('supports', 6, 0, deps=['copycat'], title='Hold It Up', sub='Supports and hulls',
     desc=['&eSupports&r, &esupport wedges&r and &ehull&r blocks make great beams, pillars and boat or tank shells.'],
     tasks=[item('createdeco:brass_support', 4), item('createdeco:iron_hull', 4)], rewards=[r_xp(3)])
ch.q('bars', 6, 1.5, deps=['cloth'], title='Bars & Mesh', sub='Industrial fencing',
     desc=['Metal &ebars&r and &emesh fences&r in every Create metal. Bar overlays can be placed on top of other blocks.'],
     tasks=[item('createdeco:copper_bars', 8), item('createdeco:zinc_mesh_fence', 4)], rewards=[r_xp(2)])
ch.q('decals', 8, -1.5, deps=['catwalk'], title='Warning Signs', sub='Safety first',
     desc=['&eDecals&r are little warning and direction signs you hang on walls: arrows, fire, radioactive, no entry and more.'],
     tasks=[item('createdeco:decal_warning'), item('createdeco:decal_right')], rewards=[r_xp(2)])
ch.q('bricks', 8, 0, deps=['supports'], icon='createdeco:scarlet_bricks', title='Brick by Brick', sub='Coloured bricks',
     desc=['Create Deco adds bricks in new colours: &cScarlet&r, &8Dusk&r, &6Umber&r, &aVerdant&r, &fPearl&r and &eDean&r.'],
     tasks=[item('createdeco:scarlet_bricks', 16), item('createdeco:dusk_bricks', 16)], rewards=[r_item('minecraft:bricks', 16)])
ch.q('doors', 10, 0, deps=['bricks'], title='Locked Out', sub='Metal doors',
     desc=['Create Deco has &emetal doors&r and trapdoors. &eLocked&r doors only open with redstone. Perfect for a secret vault.'],
     tasks=[item('createdeco:brass_door'), item('createdeco:locked_brass_door')], rewards=[r_xp(3)])
ch.q('coins', 8, 1.5, deps=['bars'], optional=True, title='Pocket Change', sub='Shiny coins',
     desc=['Press sheets into &ecoins&r and stack them into &ecoin stacks&r. Purely decorative... or currency for your server shop!'],
     tasks=[item('createdeco:brass_coin', 8), item('createdeco:brass_coinstack')], rewards=[r_xp(3)])

# ---- Rechiseled & friends ----
ch.q('chisel', 2, 3, deps=['root'], title='Chisel It', sub='So many variants',
     desc=['The &eChisel&r from &eRechiseled&r opens a menu of decorative versions of a block. Put stone, planks or metal blocks in and pick a pattern.'],
     tasks=[item('rechiseled:chisel')], rewards=[r_item('minecraft:stone_bricks', 32)])
ch.q('rcc_windows', 4, 3, deps=['chisel'], icon='rechiseledcreate:acacia_window_large', title='Create Patterns', sub='Rechiseled: Create',
     desc=['&eRechiseled: Create&r adds chisel patterns for Create blocks: casings, windows and stones. The &econnecting&r versions merge into bigger shapes.'],
     tasks=[item('rechiseledcreate:acacia_window_large', 4)], rewards=[r_xp(3)])
ch.q('misc_bricks', 6, 3, deps=['rcc_windows'], icon='create_things_and_misc:brass_bricks', title='Misc & Things', sub='Brass bricks and neon',
     desc=['&eCreate: Misc & Things&r adds brass bricks and tiles, casing trapdoors, wooden sails in every wood and glowing &eneon tubes&r.'],
     tasks=[item('create_things_and_misc:brass_bricks', 8), item('create_things_and_misc:neon_tube', 4)], rewards=[r_xp(3)])
ch.q('sails', 8, 3, deps=['misc_bricks'], optional=True, title='Wooden Sails', sub='Windmills with style',
     desc=['Windmill sails made from any wood. They work just like Create\'s sails but match your build.'],
     tasks=[item('create_things_and_misc:oak_sail', 8)], rewards=[r_xp(3)])
ch.q('trapdoors', 10, 3, deps=['misc_bricks'], optional=True, title='Casing Trapdoors', sub='Matching hatches',
     desc=['Trapdoors made from andesite, brass and copper casing, to keep your machine housings tidy.'],
     tasks=[item('create_things_and_misc:brass_casing_trapdoor', 2)], rewards=[r_xp(2)])
