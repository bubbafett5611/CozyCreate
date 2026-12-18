from qlib import *
import qlib

ch = Chapter('home', 'Home Sweet Home', qlib.G['cozy'], 2, 'handcrafted:oak_couch',
             subtitle='Decorate, furnish, make it yours')
ch.autofocus = 'root'

ch.q('root', 0, 0, deps=['welcome:welcome'], shape='gear', size=2.0, icon='minecraft:red_bed',
     title='Home Sweet Home', sub='Building blocks of cozy',
     desc=['A house becomes a home with furniture, lights and little touches. These quests show off the decoration mods in the pack.',
           '',
           'None of this is required. Build whatever makes you happy!'],
     tasks=[check('Let\'s decorate')], rewards=[r_xp(2)])
ch.q('capstone', 12, 0, deps=['furnished', 'lit', 'garden', 'trinkets'], shape='gear', size=1.75, icon='minecraft:flower_pot',
     title='Dream Home', sub='Show it off',
     desc=['Furniture, lighting, a garden and plenty of trinkets. Invite your friends over for a house tour!'],
     tasks=[check('My home is finished (for now)')], rewards=[r_crate('epic'), r_xp(15)])

# ---- Furniture ----
ch.q('mcw_chair', 2, -1.5, deps=['root'], icon='mcwfurnitures:oak_chair', title='Take a Seat', sub='Macaw\'s Furniture',
     desc=['&eMacaw\'s Furniture&r has chairs, tables, desks, wardrobes and kitchen cabinets in every wood. Right-click a chair to sit down.'],
     tasks=[item('mcwfurnitures:oak_chair'), item('mcwfurnitures:oak_table')], rewards=[r_item('minecraft:oak_planks', 32)])
ch.q('hc_couch', 4, -1.5, deps=['mcw_chair'], icon='handcrafted:oak_couch', title='Couch Potato', sub='Handcrafted',
     desc=['&eHandcrafted&r adds couches, chairs, cushions and fancy beds. Use a &eSheet&r or &eCushion&r on furniture to change its colour.'],
     tasks=[tag('handcrafted:couches', 1, title='Any couch', icon='handcrafted:oak_couch'), tag('handcrafted:cushions', 1, title='Any cushion', icon='handcrafted:red_cushion')],
     rewards=[r_item('minecraft:white_wool', 16)])
ch.q('hc_bed', 6, -1.5, deps=['hc_couch'], icon='handcrafted:oak_fancy_bed', title='Sweet Dreams', sub='Fancy bed',
     desc=['A &eFancy Bed&r is a proper bed with a frame. Dress it with a sheet in your favourite colour.'],
     tasks=[tag('handcrafted:fancy_beds', 1, title='Any fancy bed', icon='handcrafted:oak_fancy_bed')], rewards=[r_xp(5)])
ch.q('adorn', 4, -3, deps=['mcw_chair'], icon='adorn:red_sofa', title='Adorable', sub='Adorn',
     desc=['&eAdorn&r has sofas, kitchen counters, drawers, shelves, platforms and steps. Sofas link up into big corner sofas.'],
     tasks=[tag('adorn:sofas', 2, title='Any 2 sofas', icon='adorn:red_sofa'), item('adorn:oak_kitchen_counter')], rewards=[r_xp(5)])
ch.q('furnished', 8, -1.5, deps=['hc_bed', 'adorn'], shape='hexagon', icon='mcwfurnitures:oak_wardrobe', title='Fully Furnished', sub='Room by room',
     desc=['A wardrobe for the bedroom, a desk for the study, a bookshelf for the reading nook.'],
     tasks=[item('mcwfurnitures:oak_wardrobe'), item('mcwfurnitures:oak_desk'), item('mcwfurnitures:oak_bookshelf')], rewards=[r_crate('common')])
ch.q('comfy', 6, -3, deps=['adorn'], optional=True, icon='comforts:hammock_white', title='Nap Time', sub='Comforts',
     desc=['&eComforts&r adds &eHammocks&r for napping through the day and &eSleeping Bags&r for camping trips.'],
     tasks=[tag('comforts:hammocks', 1, title='Any hammock', icon='comforts:hammock_white'), tag('comforts:sleeping_bags', 1, title='Any sleeping bag', icon='comforts:sleeping_bag_red')],
     rewards=[r_xp(3)])

# ---- Building ----
ch.q('roof', 2, 1.5, deps=['root'], icon='mcwroofs:red_terracotta_roof', title='A Roof Overhead', sub='Macaw\'s Roofs',
     desc=['&eMacaw\'s Roofs&r has roof shapes in loads of materials. They make every build look finished.'],
     tasks=[item('mcwroofs:oak_planks_roof', 8)], rewards=[r_item('minecraft:oak_planks', 32)])
ch.q('doors', 4, 1.5, deps=['roof'], icon='mcwdoors:oak_cottage_door', title='Come On In', sub='Doors and windows',
     desc=['&eMacaw\'s Doors&r, &eWindows&r and &eTrapdoors&r give your house character: cottage doors, barn doors, arched windows...'],
     tasks=[item('mcwdoors:oak_cottage_door'), item('mcwwindows:oak_window', 2)], rewards=[r_item('minecraft:glass', 16)])
ch.q('paths', 6, 1.5, deps=['doors'], icon='mcwpaths:andesite_flagstone_path', title='Garden Path', sub='Paths, fences, bridges',
     desc=['Lead visitors up to your door with &eMacaw\'s Paths&r, fence the yard with &eMacaw\'s Fences&r, and cross the stream with &eMacaw\'s Bridges&r.'],
     tasks=[item('mcwpaths:andesite_flagstone_path', 16), item('mcwfences:oak_picket_fence', 8), item('mcwbridges:rope_oak_bridge', 4)], rewards=[r_xp(5)])
ch.q('quark_build', 2, 3, deps=['roof'], icon='quark:oak_post', title='Quark Bits', sub='Posts, vertical slabs, hedges',
     desc=['&eQuark&r adds handy building pieces: &eposts&r, &evertical slabs&r, &ehedges&r and lots of new stone types.'],
     tasks=[tag('quark:posts', 2, title='Any 2 posts', icon='quark:oak_post'), tag('quark:vertical_slabs', 4, title='Any 4 vertical slabs', icon='quark:birch_vertical_slab')],
     rewards=[r_xp(3)])
ch.q('beams', 4, 3, deps=['quark_build'], optional=True, icon='decorative_blocks:oak_beam', title='Timber Frame', sub='Beams and supports',
     desc=['&eDecorative Blocks&r adds beams, supports, seats, lattices and braziers, great for medieval builds.'],
     tasks=[item('decorative_blocks:oak_beam', 4), item('decorative_blocks:oak_support', 2)], rewards=[r_xp(3)])
ch.q('stone', 6, 3, deps=['quark_build'], optional=True, icon='stoneworks:andesite_bricks', title='Stonemason', sub='Stoneworks and Twigs',
     desc=['&eStoneworks&r adds bricks, pavers and pillars for every stone. &eTwigs&r adds tables, pebbles, paper lanterns and more.'],
     tasks=[item('stoneworks:andesite_bricks', 16), tag('twigs:tables', 1, title='Any Twigs table', icon='twigs:oak_table')], rewards=[r_xp(3)])
ch.q('glass', 8, 3, deps=['stone'], optional=True, icon='connectedglass:clear_glass', title='Crystal Clear', sub='Connected Glass',
     desc=['&eConnected Glass&r gives you glass that joins seamlessly into big windows.'],
     tasks=[item('connectedglass:clear_glass', 16)], rewards=[r_xp(3)])
ch.q('chisel', 8, 1.5, deps=['paths'], icon='chiselsandbits:chisel_iron', title='Bit by Bit', sub='Chisels & Bits',
     desc=['&eChisels & Bits&r lets you carve any block into tiny bits. Chisel away to make detailed shapes, and store bits in a &eBit Bag&r.'],
     tasks=[item('chiselsandbits:chisel_iron'), item('chiselsandbits:bit_bag')], rewards=[r_xp(5)])

# ---- Lighting ----
ch.q('lights', 2, -4.5, deps=['root'], icon='mcwlights:tavern_lantern', title='Let There Be Light', sub='Macaw\'s Lights',
     desc=['&eMacaw\'s Lights&r has lanterns, chandeliers, lamps and wall lights in many styles.'],
     tasks=[item('mcwlights:tavern_lantern', 2), item('mcwlights:iron_chandelier')], rewards=[r_item('minecraft:torch', 16)])
ch.q('fairy', 4, -4.5, deps=['lights'], icon='nightlights:fairy_lights_default', title='Twinkle Twinkle', sub='Fairy lights',
     desc=['&eNightlights&r adds &efairy lights&r and hanging lights to string across your rooms, plus cute night lights.'],
     tasks=[tag('nightlights:fairy_lights', 2, title='Any 2 fairy lights', icon='nightlights:fairy_lights_default')], rewards=[r_xp(3)])
ch.q('simplylight', 6, -4.5, deps=['fairy'], icon='simplylight:illuminant_block', title='Modern Lighting', sub='Simple lights',
     desc=['&eSimply Light&r adds clean modern light blocks, panels, bulbs and lamp posts.'],
     tasks=[item('simplylight:illuminant_panel', 4), item('simplylight:lamp_post')], rewards=[r_xp(3)])
ch.q('lit', 8, -4.5, deps=['simplylight'], shape='hexagon', icon='arcanelanterns:life_lantern', title='Arcane Lanterns', sub='Lanterns with a purpose',
     desc=['&eArcane Lanterns&r imbues lanterns at a &eLantern Maker&r: put the catalysts in, then place a lantern on top.',
           '',
           'The &eLife Lantern&r makes nearby crops grow faster; the &eLove Lantern&r makes animals fall in love; the &eCloud Lantern&r gives slow falling.'],
     tasks=[item('arcanelanterns:lantern_maker'), item('arcanelanterns:life_lantern')], rewards=[r_crate('common')])

# ---- Garden ----
ch.q('garden', 4, 4.5, deps=['quark_build'], icon='supplementaries:planter', title='Green Thumb', sub='Planters and hedges',
     desc=['Plant flowers in &ePlanters&r and line the garden with &ehedges&r (Quark or Macaw\'s Fences).'],
     tasks=[item('supplementaries:planter', 2), item('mcwfences:oak_hedge', 4)], rewards=[r_item('minecraft:bone_meal', 16)])
ch.q('chimes', 6, 4.5, deps=['garden'], optional=True, icon='chimes:bamboo_chimes', title='Wind Chimes', sub='Chimes',
     desc=['Hang some &eChimes&r on the porch and listen to them tinkle in the breeze.'],
     tasks=[item('chimes:bamboo_chimes')], rewards=[r_xp(3)])

# ---- Supplementaries & trinkets ----
ch.q('supp', 2, -6, deps=['lights'], icon='supplementaries:jar', title='Odds and Ends', sub='Supplementaries',
     desc=['&eSupplementaries&r adds lots of handy decor: &eJars&r to show off items, &eSacks&r for storage, &eSign Posts&r for directions, &eItem Shelves&r, and much more.'],
     tasks=[item('supplementaries:jar'), item('supplementaries:sack'), item('supplementaries:sign_post_oak')], rewards=[r_xp(5)])
ch.q('globe', 4, -6, deps=['supp'], icon='supplementaries:globe', title='Study Room', sub='Globe, clock and board',
     desc=['A &eGlobe&r spins when you poke it, a &eClock Block&r tells time on the wall, and a &eBlackboard&r can be drawn on.'],
     tasks=[item('supplementaries:globe'), item('supplementaries:clock_block'), item('supplementaries:blackboard')], rewards=[r_xp(5)])
ch.q('trinkets', 8, -6, deps=['globe', 'music', 'frames'], shape='hexagon', icon='supplementaries:hourglass', title='Knick-Knacks', sub='The little things',
     desc=['A home is full of little things that make it yours. A doormat, a pedestal for your best sword, a bear trophy over the fire...'],
     tasks=[item('supplementaries:doormat'), item('supplementaries:pedestal'), item('handcrafted:bear_trophy')], rewards=[r_crate('common')])
ch.q('music', 6, -7.5, deps=['globe'], icon='immersive_melodies:lute', title='Making Music', sub='Immersive Melodies',
     desc=['&eImmersive Melodies&r adds real instruments: lute, flute, piano, bagpipe and more. Pick one up and play a tune for your friends.'],
     tasks=[item('immersive_melodies:lute')], rewards=[r_xp(5)])
ch.q('frames', 6, -6, deps=['globe'], icon='waterframes:frame', title='Picture This', sub='WaterFrames',
     desc=['A &eWaterFrames&r frame shows an image (or video) from any URL. Hang your screenshots on the wall, or build a cinema with the &eProjector&r and &eTV&r.'],
     tasks=[item('waterframes:frame')], rewards=[r_xp(3)])
ch.q('painting', 2, 4.5, deps=['root'], optional=True, icon='minecraft:painting', title='Art Gallery', sub='Paintings',
     desc=['The pack adds lots of extra artwork. Hang a few paintings and see what you get!'],
     tasks=[item('minecraft:painting', 4)], rewards=[r_xp(3)])
