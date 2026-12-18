from qlib import *
import qlib

ch = Chapter('travel', 'Over the Hills and Far Away', qlib.G['adv'], 0, 'immersive_aircraft:biplane',
             subtitle='Vehicles, compasses and other worlds')
ch.autofocus = 'root'

ch.q('root', 0, 0, deps=['welcome:welcome'], shape='gear', size=2.0, icon='minecraft:filled_map',
     title='Over the Hills and Far Away', sub='Adventure awaits',
     desc=['There is a big world out there, and a few more besides. Build a plane, sail a ship, glide off a cliff, and visit every dimension in the pack.'],
     tasks=[check('Pack a lunch and go')], rewards=[r_item('minecraft:map', 2), r_item('minecraft:cooked_beef', 8)])
ch.q('capstone', 12, 0, deps=['vd_void', 'airship', 'galleon', 'dungeon_arise3'], shape='gear', size=1.75, icon='minecraft:globe_banner_pattern',
     title='World Traveller', sub='Been there, done that',
     desc=['By air, by sea and through portals: you have seen it all. Time to tell stories by the fire.'],
     tasks=[check('I have seen the world')], rewards=[r_crate('epic'), r_xp(20)])

# ---- Compasses ----
ch.q('nature', 2, 1.5, deps=['root'], icon='naturescompass:naturescompass', title='Which Way to the Cherry Grove?', sub='Nature\'s Compass',
     desc=['Right-click a &eNature\'s Compass&r to pick any biome, and it will point you to the nearest one.'],
     tasks=[item('naturescompass:naturescompass')], rewards=[r_xp(3)])
ch.q('explorer', 4, 1.5, deps=['nature'], icon='explorerscompass:explorerscompass', title='X Marks the Spot', sub='Explorer\'s Compass',
     desc=['The &eExplorer\'s Compass&r does the same for structures: villages, dungeons, temples and more.'],
     tasks=[item('explorerscompass:explorerscompass')], rewards=[r_xp(3)])
ch.q('biomes', 2, 3, deps=['nature'], optional=True, icon='minecraft:cherry_sapling', title='Sightseeing', sub='Pretty places',
     desc=['Visit a few of the prettiest spots in the world.'],
     tasks=[biome('minecraft:cherry_grove', 'Cherry Grove'), biome('minecraft:mushroom_fields', 'Mushroom Fields')], rewards=[r_xp(5)])

# ---- Structures ----
ch.q('dungeon_yung', 6, 1.5, deps=['explorer'], icon='minecraft:mossy_cobblestone', title='Into the Depths', sub='YUNG\'s structures',
     desc=['&eYUNG\'s&r mods rebuild classic structures: dungeons, mineshafts, strongholds, temples, witch huts and fortresses. Explore one of the new mineshafts.'],
     tasks=[struct('#minecraft:mineshaft', 'Any mineshaft', icon='minecraft:rail')], rewards=[r_crate('common')])
ch.q('dungeon_arise', 8, 1.5, deps=['dungeon_yung'], icon='minecraft:stone_bricks', title='When Dungeons Arise', sub='Big buildings',
     desc=['&eWhen Dungeons Arise&r adds huge structures full of loot and danger: towers, temples, pirate ships, sky fortresses. Start small: find a &eFishing Hut&r by the water.'],
     tasks=[struct('dungeons_arise:fishing_hut', 'Fishing Hut')],
     rewards=[r_crate('common')])
ch.q('dungeon_arise2', 10, 1.5, deps=['dungeon_arise'], icon='minecraft:iron_sword', title='Danger Zone', sub='A proper dungeon',
     desc=['Brave a big one: the &eIllager Fort&r or the &eBandit Towers&r. Bring friends and lots of food.'],
     tasks=[struct('dungeons_arise:illager_fort', 'Illager Fort')], rewards=[r_crate('rare')])
ch.q('dungeon_arise3', 10, 3, deps=['dungeon_arise2'], optional=True, icon='minecraft:elytra', title='Sky High', sub='Heavenly structures',
     desc=['Some structures float in the sky. Can you reach the &eHeavenly Challenger&r?'],
     tasks=[struct('dungeons_arise:heavenly_challenger', 'Heavenly Challenger')], rewards=[r_crate('rare')])

# ---- Gliders ----
ch.q('glider', 2, -1.5, deps=['root'], qid='49B406E791B0169C', icon='hangglider:hang_glider', title='Hang Time', sub='Hang Glider',
     desc=['A &eHang Glider&r lets you soar off cliffs and towers. Jump from somewhere high and glide down gently.',
           '',
           'Your reward is a &eParaglider&r, which uses stamina but can catch updrafts. Try both!'],
     tasks=[item('hangglider:hang_glider')], tids={0: '60AE6D895266BE66'},
     rewards=[r_item('paraglider:paraglider')], rids={0: '2684F129796729F1'})
ch.q('statue', 4, -1.5, deps=['glider'], optional=True, icon='paraglider:spirit_orb', title='Spirit Orbs', sub='Goddess statues',
     desc=['&eSpirit Orbs&r are hidden around the world. Offer them at a &eGoddess Statue&r to get &eHeart Containers&r or &eStamina Vessels&r.'],
     tasks=[item('paraglider:spirit_orb')], rewards=[r_xp(5)])
ch.q('reinforced', 4, -3, deps=['glider'], optional=True, title='Built to Last', sub='Reinforced Hang Glider',
     desc=['The &eReinforced Hang Glider&r is sturdier and better in every way.'],
     tasks=[item('hangglider:reinforced_hang_glider')], rewards=[r_xp(5)])

# ---- Aircraft ----
ch.q('gyrodyne', 2, 4.5, deps=['root'], icon='immersive_aircraft:gyrodyne', title='Pedal Power', sub='Immersive Aircraft',
     desc=['&eImmersive Aircraft&r lets you build flying machines. The &eGyrodyne&r needs no fuel: it is muscle-powered. Give it a good push and off it goes!',
           '',
           'Other aircraft burn fuel (coal, charcoal...) in their engine.'],
     tasks=[item('immersive_aircraft:gyrodyne')], rewards=[r_item('minecraft:coal', 16)])
ch.q('biplane', 4, 4.5, deps=['gyrodyne'], icon='immersive_aircraft:biplane', title='Wings', sub='Biplane',
     desc=['The &eBiplane&r is fast and rather reliable. Make sure your runway is long enough!'],
     tasks=[item('immersive_aircraft:biplane')], rewards=[r_crate('common')])
ch.q('airship', 6, 4.5, deps=['biplane'], shape='hexagon', icon='immersive_aircraft:airship', title='Up, Up and Away', sub='Airship',
     desc=['The &eAirship&r is slow but easy to steer, perfect for sightseeing. The &eCargo Airship&r carries a whole chest of storage.'],
     tasks=[item('immersive_aircraft:airship')], rewards=[r_crate('rare')])
ch.q('quadro', 6, 6, deps=['biplane'], optional=True, icon='immersive_aircraft:quadrocopter', title='Builder\'s Drone', sub='Quadrocopter',
     desc=['The &eQuadrocopter&r is perfect for building, and that\'s about it.'],
     tasks=[item('immersive_aircraft:quadrocopter')], rewards=[r_xp(5)])
ch.q('upgrades', 8, 4.5, deps=['airship'], optional=True, icon='immersive_aircraft:enhanced_propeller', title='Souped Up', sub='Aircraft upgrades',
     desc=['Upgrades like the &eEnhanced Propeller&r and &eEco Engine&r make your aircraft faster or thriftier. Put them in the aircraft\'s upgrade slots.'],
     tasks=[item('immersive_aircraft:enhanced_propeller')], rewards=[r_xp(5)])

# ---- Ships ----
ch.q('cog', 2, 6, deps=['root'], icon='smallships:oak_cog', title='Set Sail', sub='Small Ships',
     desc=['&eSmall Ships&r adds sailing ships. A &eCog&r is a fine first boat: place it on water, climb aboard and raise the sails.'],
     tasks=[item('smallships:oak_cog')], rewards=[r_item('minecraft:oak_planks', 32)])
ch.q('galleon', 4, 6, deps=['cog'], icon='smallships:oak_galleon', title='Ahoy!', sub='Galleon',
     desc=['A &eGalleon&r is a big ship with room for a crew. Add &eCannons&r if you are expecting pirates.'],
     tasks=[item('smallships:oak_galleon')], rewards=[r_crate('rare')])

# ---- Dimensions (old quests kept) ----
ch.q('nether', 2, -4.5, deps=['root'], qid='78923A313184EEE2', icon='minecraft:netherrack', title='Hot Stuff', sub='The Nether',
     desc=['Build an obsidian frame and light it to enter the &cNether&r. Bring fire resistance!'],
     tasks=[dim('minecraft:the_nether')], tids={0: '4888F440632ED5D1'}, rewards=[r_item('minecraft:gold_ingot', 4)])
ch.q('end', 4, -4.5, deps=['nether'], qid='4243FA2638487396', icon='minecraft:end_stone', title='The End?', sub='The End',
     desc=['Track down a stronghold with &eEyes of Ender&r and step through the End portal.'],
     tasks=[dim('minecraft:the_end')], tids={0: '557FD1344F6D640B'}, rewards=[r_crate('rare')])
ch.q('aether', 2, -6, deps=['root'], qid='0A7C0AD5D810B522', icon='aether:aether_grass_block', title='Head in the Clouds', sub='The Aether',
     desc=['Build a frame of &eGlowstone&r and pour a bucket of water into it to open a portal to the &bAether&r, a land of floating islands.'],
     tasks=[dim('aether:the_aether')], tids={0: '2810A492076C5AD7'}, rewards=[r_item('minecraft:glowstone', 8)])
ch.q('jamd_mining', 6, -4.5, deps=['nether'], qid='0C78AE22B3159B7F', icon='jamd:portal_block', title='Mine, All Mine', sub='Mining dimension',
     desc=['The &eMining Portal&r takes you to a dimension made for mining, so your home world stays pretty. Check JEI for the recipe.'],
     tasks=[dim('jamd:mining')], tids={0: '38086E72B1F400A1'}, rewards=[r_item('minecraft:torch', 32)])
ch.q('jamd_nether', 8, -4.5, deps=['jamd_mining'], qid='0817EF220D4F81CE', icon='jamd:nether_portal', title='Nether Quarry', sub='Nether mining dimension',
     desc=['The &eNether Mining Portal&r leads to a Nether made for mining.'],
     tasks=[dim('jamd:nether')], tids={0: '354FFB6C24E4CE16'}, rewards=[r_xp(5)])
ch.q('jamd_end', 8, -6, deps=['jamd_nether', 'end'], qid='407371515A813DD3', icon='jamd:end_portal', title='End Quarry', sub='End mining dimension',
     desc=['And the &eEnd Mining Portal&r leads to an End made for mining.'],
     tasks=[dim('jamd:end')], tids={0: '21368716D7DDD653'}, rewards=[r_xp(10)])
ch.q('vd_void', 10, -4.5, deps=['jamd_nether'], qid='25C398834A500FEC', icon='javd:portal_block', title='Into the Void', sub='Void dimension',
     desc=['The &eVoid Portal&r takes you to an empty void. A blank canvas for a sky base or a big farm.'],
     tasks=[dim('javd:void')], tids={0: '37E17DE9C3874B75'}, rewards=[r_xp(10)])
ch.q('paintings', 6, -6, deps=['nether'], qid='0710C57EC227A19B', optional=True, icon='dimpaintings:overworld_painting', title='Window to Another World', sub='Dimensional Paintings',
     desc=['&eDimensional Paintings&r are magic paintings linked to a dimension. Hang one and use it to travel.'],
     tasks=[item('dimpaintings:overworld_painting'), item('dimpaintings:nether_painting'), item('dimpaintings:end_painting')],
     tids={0: '346AE3A76516BB33', 1: '4DDB6C24E45B7A65', 2: '411E406FCF468523'}, rewards=[r_crate('common')])
