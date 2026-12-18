from qlib import *
import qlib

ch = Chapter('quality_of_life', 'Quality of Life', qlib.G['start'], 1, 'buildinggadgets2:gadget_building',
             cid='65ED6DF985A57900', subtitle='Little luxuries that make life easier')

ch.q('hub', 0, 0, deps=['welcome:welcome'], icon='toolbelt:belt', shape='gear', size=1.5,
     title='Little Luxuries', sub='Work smarter, not harder',
     desc=['This chapter is a grab bag of handy gadgets. None of them are required, but all of them save you time. Pick whatever looks fun!'],
     tasks=[check('Show me the goodies')], rewards=[r_xp(2)])

# building
ch.q('wand', -1.5, -1.5, deps=['hub'], title='Wand of Building', sub='Place a whole row at once',
     desc=['A &eConstruction Wand&r extends the surface you click on, placing blocks from your inventory. Perfect for walls and floors. Shift-scroll or press the wand key to change its mode.'],
     tasks=[item('constructionwand:stone_wand')], rewards=[r_item('minecraft:cobblestone', 64)])
ch.q('wand2', -3, -1.5, deps=['wand'], title='Bigger, Better Wand', sub='More blocks per click',
     desc=['Higher-tier wands place more blocks at once and last longer. The diamond wand never breaks. Add an &eAngel Core&r to place blocks in mid-air.'],
     tasks=[item('constructionwand:diamond_wand')], rewards=[r_item('constructionwand:core_angel')])
ch.q('gadgets', -1.5, 0, qid='29752A4C30A082F4', deps=['hub'], icon='buildinggadgets2:gadget_building',
     title='Building Gadgets!', sub='Build a full set of Direwolf20\'s Building Gadgets!',
     desc=['The &eBuilding Gadgets&r place, swap, copy, cut and remove whole areas at a time. They run on power (FE), so you will want a way to charge them.',
           '',
           'Scroll with the gadget key held to change size and mode. The Copy-Paste gadget plus a Template Manager lets you save builds as templates.'],
     tasks=[item('buildinggadgets2:gadget_building'), item('buildinggadgets2:gadget_exchanging'),
            item('buildinggadgets2:gadget_copy_paste'), item('buildinggadgets2:gadget_cut_paste'),
            item('buildinggadgets2:gadget_destruction')],
     tids={0: '176F4ECC8B775B8E', 1: '2D379DC7A22FC0A6', 2: '338808D478509D09', 3: '1DEC8E6458D22F1F', 4: '50A6FCBE24CF8241'},
     rewards=[r_item('buildinggadgets2:template_manager'), r_item('minecraft:paper', 10), r_crate('rare')],
     rids={0: '667C8BE5D98718C5', 1: '029B47FF2111561D'})
ch.q('charging', -3, 0, deps=['gadgets'], title='Juice Box', sub='Recharge your gadgets',
     desc=['The &eCharging Station&r burns coal (or any furnace fuel) to make power and charges whatever you put in its slot. A simple way to top up your gadgets and scanner before Create electricity comes along.'],
     tasks=[item('charginggadgets:charging_station')], rewards=[r_item('minecraft:coal_block', 4)])
ch.q('statues', -1.5, 1.5, qid='5D879FC95E6042F0', deps=['hub'], icon='strawstatues:straw_statue',
     title='Statues!', sub='If I only had a brain!',
     desc=['Armor Stands and Straw Statues can be posed by crouching and right-clicking them. Bring your builds to life!'],
     tasks=[item('strawstatues:straw_statue'), item('minecraft:armor_stand')], tids={0: '6A8BE7CC4D0C42AA', 1: '3FA3935B87CB0AF5'},
     rewards=[r_xp(5)], rids={0: '2B1139CB65764C22'})
ch.q('yurting', -3, 1.5, deps=['statues'], title='Pack Up the House', sub='Moving day made easy',
     desc=['The &eBag of Yurting&r scoops up a small area of blocks (chests and all) and puts it back down somewhere else. Perfect for a camping tent or moving a starter hut.'],
     tasks=[item('bagofyurting:bag_of_yurting')], rewards=[r_xp(5)])

# middle
ch.q('block_runner', 0, -1.5, qid='068AD143115E880E', deps=['hub'], icon='minecraft:dirt_path',
     title='Block Runner', sub='Gotta go fast!',
     desc=['Certain blocks, like dirt paths, speed you up while you walk on them. Lay paths between your buildings and zoom!'],
     tasks=[check('Block Runner!')], tids={0: '374C28D4BF9CD612'},
     rewards=[r_item('minecraft:splash_potion', nbt={'Potion': 'minecraft:long_swiftness'})], rids={0: '2578B819CE61CB1D'})
ch.q('redstone_pen', 0, 1.5, qid='4B8D5C9AA8D26EBF', deps=['hub'], icon='redstonepen:quill',
     title='Better Redstone!', sub='Draw with redstone!',
     desc=['The &eRedstone Quill&r uses redstone from your inventory and lets you draw redstone on walls and ceilings. The Pen holds its own redstone supply.'],
     tasks=[item('redstonepen:quill')], tids={0: '2C8B5A9DEB10D70B'},
     rewards=[r_item('minecraft:redstone_block', 2, bonus=3)], rids={0: '1D9A2BA8AEB121A5'})
ch.q('megatorch', 0, 3, deps=['redstone_pen'], title='Monster Repellent', sub='A torch so big it scares monsters',
     desc=['A &eMega Torch&r stops hostile mobs spawning naturally in a huge area around it. Put one in the middle of your base and enjoy peaceful nights.',
           '',
           'The &eDread Lamp&r does the same for animals, if you are tired of cows wandering into your factory.'],
     tasks=[item('torchmaster:megatorch')], rewards=[r_crate('common')])

# right
ch.q('toolbelt', 1.5, -1.5, qid='7ED3B65CB9BDD50F', deps=['hub'], icon='toolbelt:belt',
     title='Fashion Statement!', sub='Make a Tool Belt!',
     desc=['&eTool Belts&r store tools in a radial menu you can open with a keybind (look for &eTool Belt&r in Controls). Add pouches for more slots.'],
     tasks=[item('toolbelt:belt')], tids={0: '4D57AC38587BCAB6'},
     rewards=[r_item('toolbelt:pouch', 2)], rids={0: '77A1AD5627E200F1'})
ch.q('magnet', 1.5, 0, qid='1C8E0D0FCE0160FD', deps=['hub'], icon='simplemagnets:basicmagnet',
     title='Pulling Items!', sub='Just remember to turn it off around your friends!',
     desc=['Magnets pull nearby items to you. Right-click to toggle. The Advanced Magnet has a bigger range and a filter.'],
     tasks=[item('simplemagnets:basicmagnet')], tids={0: '03BE9DF2CB61B5C5'},
     rewards=[r_item('simplemagnets:advancedmagnet')], rids={0: '5C43B7038D2FE036'})
ch.q('lasso', 1.5, 1.5, qid='3F204AE5A93BEF78', deps=['hub'], icon='moblassos:golden_lasso',
     title='Catching Animals!', sub='Be nice to your Pals!',
     desc=['Lassos catch animals so you can carry them home. The Golden Lasso is the starter; the Diamond Lasso holds more. There are also Aqua and Hostile lassos for fish and monsters.'],
     tasks=[item('moblassos:diamond_lasso')], tids={0: '44A14C69B6CE65F9'},
     rewards=[r_item('minecraft:lead')], rids={0: '6FE4C6E00E143C1E'})
ch.q('scanner', 3, 0, deps=['magnet'], title='Ore Radar', sub='Ping!',
     desc=['The &eScanner&r shows ores, chests, mobs and more through walls once you fit it with modules. Charge it in a Charging Station, put modules in it, and right-click to scan.'],
     tasks=[item('scannable:scanner'), item('scannable:common_ores_module')], rewards=[r_item('scannable:rare_ores_module')])

# Gadgets Against Grind
ch.q('pouch', 3, -1.5, qid='2DAE4307D7C05489', deps=['toolbelt'], icon='gag:time_sand_pouch',
     title='Time in a... Bag?', sub='Make a Temporal Pouch!',
     desc=['A Temporal Pouch is like a time-in-a-bottle: it fills with time while it sits in your inventory. Use it on a block to speed it up. Crops, furnaces, machines... it all goes faster.'],
     tasks=[item('gag:time_sand_pouch')], tids={0: '5EA8E53724D5B8AF'},
     rewards=[r_cmd('/gag give_time @p 12000')], rids={0: '4468692CF4FCF324'})
ch.q('hearthstone', 4.5, -1.5, deps=['pouch'], title='There and Back Again', sub='Home in an instant',
     desc=['The &eHearthstone&r takes you back to your bed or respawn point after a short channel. The &eEscape Rope&r pulls you up out of a deep cave to the surface.'],
     tasks=[item('gag:hearthstone')], rewards=[r_item('gag:escape_rope', 2)])
ch.q('no_solicitors', 3, 1.5, qid='15B2FD2E00DF9CBD', deps=['lasso'], icon='gag:no_solicitors',
     title='Wanderer No More!', sub='For when you have enough leads.',
     desc=['This sign stops Wandering Traders from spawning around your base. Sacred Salt does something similar for monsters: sprinkle it to keep a spot spawn-free.'],
     tasks=[item('gag:no_solicitors')], tids={0: '7014615078411383'},
     rewards=[r_item('gag:sacred_salt', 1, bonus=3)], rids={0: '28687C74E98E67ED'})
ch.q('dynamite', 4.5, 1.5, deps=['no_solicitors'], optional=True, title='Boom, Baby', sub='For the impatient miner',
     desc=['&eMining Dynamite&r blows up stone but leaves ores behind. &eFishing Dynamite&r... well, you can guess. Throw responsibly.'],
     tasks=[item('gag:mining_dynamite', 4)], rewards=[r_item('gag:fishing_dynamite', 2)])
