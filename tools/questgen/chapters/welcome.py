from qlib import *
import qlib

ch = Chapter('welcome', 'Welcome to Cozy Create', qlib.G['start'], 0, 'minecraft:oak_sapling',
             cid='6FC0E33F90C54070', subtitle='Take your first steps!')
ch.autofocus = 'welcome'

def sight(p):
    need('potions', p, 'welcome sight')
    return r_item('minecraft:potion', nbt={'Potion': p})

ch.q('welcome', 0, 0, qid='6B4C3C6E412757D3', shape='gear', size=2.0,
     title='Welcome!', sub='Click here to get started!',
     desc=['Hello and welcome to &6Cozy Create&r! This pack is built around &eCreate&r, a mod full of spinning cogs, clanking machines and trains, plus a big pile of cooking, magic, decorating and adventuring mods to make your world feel like home.',
           '',
           'This book is your guide. Quests in the &aGetting Started&r tab walk you through the first day. Once you claim this one, the &dMagic&r, &dCozy Life&r and &dAdventure&r tabs open up too. Do them in any order you like!',
           '',
           'Here are a few things for the road. Use the string, leather and chest to &l&nmake a backpack&r.'],
     tasks=[check('Getting Started!')], tids={0: '4DC2870DAD901235'},
     rewards=[r_item('crafting_on_a_stick:crafting_table'), r_item('croptopia:blt', 4), r_item('minecraft:string', 4),
              r_item('minecraft:leather', 4), r_item('minecraft:chest')],
     rids={0: '5A12E10A639C7963', 1: '79D791F933413E71', 2: '34EA4920615C605B', 3: '24B355402ED58F58', 4: '277F46A887C2A549'})

# ---- tips row ----
ch.q('jei', -4.5, -2, deps=['welcome'], icon='minecraft:knowledge_book', shape='rsquare',
     title='Look It Up', sub='Recipes, recipes everywhere',
     desc=['Hover over any item and press &eR&r to see how it is made, or &eU&r to see what it is used in. The item list on the right of your inventory is searchable too: type &e@create&r to show only Create items.',
           '',
           'For Create blocks, hold &eW&r while hovering to open a &bPonder&r scene: a little animated lesson that shows exactly how the block works. You will be using it a lot!'],
     tasks=[check('Got it!')], rewards=[r_xp(2)])
ch.q('map', -3, -2, deps=['welcome'], icon='minecraft:filled_map', shape='rsquare',
     title='Where Am I?', sub='Never get lost again',
     desc=['The minimap in the corner is &eXaero\'s Minimap&r. Press &eY&r for its settings and &eB&r to drop a waypoint where you stand. The full world map lives on &eM&r.',
           '',
           'Tip: put a waypoint on your home before your first long walk.'],
     tasks=[check('Mapped out')], rewards=[r_item('minecraft:compass')])
ch.q('chunks', -1.5, -2, deps=['welcome'], icon='minecraft:oak_fence', shape='rsquare',
     title='Home Sweet Claim', sub='Mine, all mine',
     desc=['Open the &eFTB Chunks&r map from the little buttons at the top-left of your inventory. Drag across chunks with the left mouse button to &aclaim&r them; nobody else can break or place blocks there.',
           '',
           'Right-click a claimed chunk and pick &eforce load&r to keep machines running while you are away. Handy once your Create factory grows!'],
     tasks=[check('Claimed my home')], rewards=[r_xp(2)])
ch.q('ultimine', 1.5, -2, deps=['welcome'], icon='minecraft:iron_pickaxe', shape='rsquare',
     title='Vein Miner', sub='Why break one block when you can break twenty?',
     desc=['Hold the &eUltimine&r key (&e`&r by default, the key left of &e1&r) while breaking a block to break the whole connected group at once. Great for ore veins, trees and digging out a basement.',
           '',
           'It uses extra hunger, so bring snacks.'],
     tasks=[check('Mined a whole vein')], rewards=[r_item('minecraft:cooked_beef', 8)])
ch.q('graves', 3, -2, deps=['welcome'], icon='tombstone:grave_dust', shape='rsquare',
     title='Rest in Pieces', sub='Death is only a minor setback',
     desc=['If you die, your items wait for you in a &egrave&r where you fell. Only you (and your team) can open it: just walk up and right-click.',
           '',
           'Dungeon chests are &eLootr&r chests: everyone gets their own loot from them, so no need to race your friends.'],
     tasks=[check('Noted!')], rewards=[r_xp(2)])
ch.q('backpack', 4.5, -2, deps=['welcome'], icon='sophisticatedbackpacks:backpack', shape='rsquare',
     title='Pack Your Bags', sub='Pockets for your pockets',
     desc=['Craft a &eBackpack&r from the welcome gifts. Right-click it to open it, or wear it in your chest slot and open it with the backpack keybind (check Controls if a key clashes).',
           '',
           'Backpacks take &eupgrades&r: pickup, magnet, feeding, crafting and more. Check the Storage chapter for the fancy ones.'],
     tasks=[item('sophisticatedbackpacks:backpack')], rewards=[r_item('minecraft:iron_ingot', 4)])

# ---- main spine ----
ch.q('wood', 0, 2, qid='7CFAB3378E2D9EAB', deps=['welcome'], icon='minecraft:oak_log',
     title='Get Wood', sub='Go chop some trees!',
     desc=['Every adventure starts by punching a tree. Grab a few logs of any kind.'],
     tasks=[tag('minecraft:logs')], tids={0: '67938600E2CEAE6D'},
     rewards=[r_xp(5), r_item('minecraft:stone_axe')], rids={0: '65AAF7DE3A025FE5', 1: '5C233AE7FF866C45'})
ch.q('wool', 2, 2, qid='4D9F566C51A0B673', deps=['wood'], icon='minecraft:white_wool',
     title='Wool Collector', sub='Collect at least 3 wool.',
     desc=['Sheep are fluffy, friendly and full of wool. Gather three blocks of any colour for a bed.'],
     tasks=[tag('minecraft:wool', 3)], tids={0: '339F47EB7B949787'},
     rewards=[r_item('minecraft:shears')], rids={0: '577795DCA3B87126'})
ch.q('bed', 2, 3.5, qid='14A0078D7DE5BD93', deps=['wool', 'wood'], icon='minecraft:red_bed',
     title='Sleeping the Monsters Away!', sub='Craft a bed!',
     desc=['A bed sets your spawn point and skips the night. Here is a sleeping bag too: sleep in it out in the wild without moving your spawn.'],
     tasks=[tag('minecraft:beds')], tids={0: '179002DEC9474323'},
     rewards=[r_item('comforts:sleeping_bag_white')], rids={0: '7ECC2791C5A3A5E5'})
ch.q('stone', 0, 3.5, qid='4C5D011FF4471E8C', deps=['wood'], icon='minecraft:cobblestone',
     title='Gather Stone', sub='Collect some cobblestone!',
     desc=['Craft a wooden pickaxe and dig down a little. Cobblestone is the start of better tools, furnaces and a lot of Create parts.'],
     tasks=[tag('forge:cobblestone', 8, icon='minecraft:cobblestone')], tids={0: '7D7D4D4FB64E0482'},
     rewards=[r_item('minecraft:cobblestone', 16)], rids={0: '001B7EE8E4E5DD98'})
ch.q('torches', 2, 5, deps=['stone'], icon='minecraft:torch',
     title='Light It Up', sub='Monsters hate this one trick',
     desc=['Monsters spawn in the dark. Craft a stack of torches and light up your home and your mines. Press &eF7&r to toggle the light overlay: red crosses show where mobs can spawn.'],
     tasks=[item('minecraft:torch', 32)], rewards=[r_item('minecraft:coal', 8)])
ch.q('stone_pick', 0, 5, qid='39BDB2CB12A5D523', deps=['stone'], shape='hexagon',
     title='Start Mining!', sub='Begin mining down!',
     desc=['A stone pickaxe can mine iron, copper and zinc, the three metals Create cares about most.',
           '',
           'Once you have this, the &6Create&r tab unlocks. Go have a look when you are ready!'],
     tasks=[item('minecraft:stone_pickaxe')], tids={0: '4C37294A9F3F8DF6'},
     rewards=[r_item('minecraft:stone_axe'), r_item('minecraft:stone_shovel')],
     rids={0: '7A8AFF78504F8269', 1: '3ACF1D3128794B32'})
ch.q('meal', -2, 3.5, deps=['wood'], icon='minecraft:cooked_beef',
     title='A Proper Meal', sub='Raw chicken is a bad idea',
     desc=['Cook some meat or fish in a furnace or on a campfire. The bars next to your hunger show how filling each food is (thanks, AppleSkin).',
           '',
           'Eating lots of &edifferent&r foods gives you extra hearts over time. The Kitchen chapter has more on that.'],
     tasks=[tag('forge:foods/meat/cooked', 4, title='Any cooked meat', icon='minecraft:cooked_porkchop')],
     rewards=[r_item('farmersdelight:flint_knife')])
ch.q('iron_ingot', 2, 6.5, deps=['stone_pick'], icon='minecraft:iron_ingot',
     title='Hot Stuff', sub='Smelt some iron',
     desc=['Build a furnace and smelt raw iron into ingots. Iron is in nearly everything, so keep a pile handy.'],
     tasks=[item('minecraft:furnace'), item('minecraft:iron_ingot', 8)], rewards=[r_item('minecraft:iron_ingot', 4)])
ch.q('armor', 2, 8, deps=['iron_ingot'], icon='minecraft:iron_chestplate',
     title='Suit Up', sub='Fashion AND function',
     desc=['An iron chestplate makes caves far less scary. Bonus points for a shield in your offhand: hold right-click to block.'],
     tasks=[item('minecraft:iron_chestplate'), item('minecraft:shield')], rewards=[r_item('minecraft:iron_helmet')])
ch.q('iron_pick', 0, 8, qid='7D4557320F2C990B', deps=['stone_pick'],
     title='Better Mining :)', sub='Get an Iron Pickaxe',
     desc=['An iron pickaxe opens up diamonds, gold, redstone and emeralds.'],
     tasks=[item('minecraft:iron_pickaxe')], tids={0: '47C7715C7EF44D75'},
     rewards=[r_item('minecraft:iron_ingot', 3), r_item('minecraft:stick', 2)],
     rids={0: '10BCCB2CC793932B', 1: '1909F7154E8FF51C'})
ch.q('diamond_pick', 0, 10, qid='68AB1DD9947A39CE', deps=['iron_pick'],
     title='Ol\' Faithful!', sub='This baby can mine for days!',
     desc=['Diamonds! A diamond pickaxe mines obsidian, the way into the Nether.'],
     tasks=[item('minecraft:diamond_pickaxe')], tids={0: '1BB268D25AA78C34'},
     rewards=[r_item('minecraft:diamond', 3), r_item('minecraft:stick', 2)],
     rids={0: '4F7048E4B9A79C5E', 1: '38F81E9BC362D574'})
ch.q('enchant', 2, 10, deps=['diamond_pick'], icon='minecraft:enchanting_table',
     title='A Little Magic', sub='Sparkly tools',
     desc=['Build an enchanting table and surround it with bookshelves. Enchanting here is boosted by &eApotheosis&r: special shelves change what you can get. The Gear & Enchanting chapter digs deeper.'],
     tasks=[item('minecraft:enchanting_table')], rewards=[r_item('minecraft:lapis_lazuli', 16), r_item('minecraft:bookshelf', 4)])
ch.q('netherite_pick', 0, 12, qid='72428D49BE37CDB7', deps=['diamond_pick'], optional=True, shape='hexagon',
     title='Was it worth it?', sub='Does this mean I\'m mining with a stone pick again?',
     desc=['Netherite: the toughest stuff around. Mine ancient debris deep in the Nether, smelt it into scrap and combine it with gold.'],
     tasks=[item('minecraft:netherite_pickaxe')], tids={0: '43A9D3DC9AB9E966'},
     rewards=[r_item('minecraft:netherite_ingot'), r_item('minecraft:netherite_upgrade_smithing_template'), r_crate('rare')],
     rids={0: '1CA85110D71F9BBD', 1: '576BA7A29CED4FF9'})

# ---- ore sights (optional side column) ----
SIGHT_DESC = 'Bring back 16 and earn a &bsight potion&r: drink it to see that ore glowing through the stone for a while.'
def ore(key, qid, tid, rid0, rid1, y, dep, task, potion, title):
    ch.q(key, -2.5, y, qid=qid, deps=[dep], optional=True, title=title, desc=[SIGHT_DESC],
         tasks=[task], tids={0: tid}, rewards=[r_xp(5), sight(potion)], rids={0: rid0, 1: rid1})

ore('ore_copper', '3D6636B8683C385E', '7390F4A78448B01E', '40F69883B35C7B27', '1671957B3547A437', 5.0, 'stone_pick',
    item('minecraft:raw_copper', 16), 'potionsmaster:copper_sight', 'Copper Collector')
ore('ore_zinc', '10AE6AC8664EDA16', '31FDEA874F104878', '5093946DFF2AC6E4', '2384CACC85CEF225', 6.0, 'stone_pick',
    item('create:raw_zinc', 16), 'potionsmaster:zinc_sight', 'Zinc About It')
ore('ore_iron', '4356DBD2FCB732DA', '52A562D20ED799FA', '364AFA6139E15280', '39DE96147C9849F9', 7.0, 'stone_pick',
    item('minecraft:raw_iron', 16), 'potionsmaster:iron_sight', 'Pumping Iron')
ore('ore_gold', '11907CA4AE8853FE', '0EFD793759A9707C', '13945E69EC3CE568', '5363B94A960AAC1D', 8.0, 'iron_pick',
    item('minecraft:raw_gold', 16), 'potionsmaster:gold_sight', 'All That Glitters')
ore('ore_redstone', '5109EA792CC23CED', '5167E5690ACDEC5D', '6795D66A403966D7', '1D94DDF93906D9EB', 9.0, 'iron_pick',
    item('minecraft:redstone', 16), 'potionsmaster:redstone_sight', 'Seeing Red')
ore('ore_emerald', '25EC9DE79AB4D6DE', '2F53662ED741A57C', '0B223BB1A7CF132A', '01E511365160CB24', 10.0, 'iron_pick',
    item('minecraft:emerald', 16), 'potionsmaster:emerald_sight', 'Green With Envy')
ore('ore_diamond', '45CCB6D309D0445D', '35525D6CDE719A87', '0D2E70040E12578E', '4BF22C6AB98DA6A3', 11.0, 'iron_pick',
    item('minecraft:diamond', 16), 'potionsmaster:diamond_sight', 'Shine Bright')
ch.q('obsidian', -2.5, 12, qid='2B625C9A9CCC6F70', deps=['diamond_pick'], optional=True,
     title='Portal Material', sub='Ten blocks of purple-black',
     desc=['Ten obsidian is enough for a Nether portal. Light it with this flint and steel.'],
     tasks=[item('minecraft:obsidian', 10)], tids={0: '7B841EC786F9D8EE'},
     rewards=[r_xp(5), r_item('minecraft:flint_and_steel')], rids={0: '73317C0F75A98B07', 1: '4FB518701E3EBBFE'})
ch.q('ore_debris', -2.5, 13, qid='1DE0EBE15060345B', deps=['diamond_pick'], optional=True,
     title='Road to Netherite!', desc=['Ancient debris hides near the bottom of the Nether. ' + SIGHT_DESC.replace('16', '4')],
     tasks=[item('minecraft:ancient_debris', 4)], tids={0: '0DF7907CCC231D05'},
     rewards=[r_xp(5), sight('potionsmaster:netherite_sight')], rids={0: '2FF8637E03D119E4', 1: '6B5C3287359BDDC3'})
