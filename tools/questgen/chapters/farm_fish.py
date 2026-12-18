from qlib import *
import qlib

ch = Chapter('farm_fish', 'Farm & Fish', qlib.G['cozy'], 1, 'aquaculture:iron_fishing_rod',
             subtitle='Crops, critters and a quiet day by the lake')
ch.autofocus = 'root'

ch.q('root', 0, 0, deps=['welcome:welcome'], shape='gear', size=2.0, icon='minecraft:wheat',
     title='Farm & Fish', sub='The good life',
     desc=['Slow down and enjoy the countryside: grow hundreds of crops with &eCroptopia&r, run a farm with &eFarming for Blockheads&r and &eBotany Pots&r, keep villagers with &eEasy Villagers&r, and fish with &eAquaculture&r.'],
     tasks=[check('Time to farm')], rewards=[r_item('minecraft:bone_meal', 16)])
ch.q('capstone', 12, 1.5, deps=['pizza', 'hopper_pot', 'iron_farm', 'treasure'], shape='gear', size=1.75, icon='minecraft:hay_block',
     title='Country Living', sub='Farmer, fisher, villager whisperer',
     desc=['Crops, critters, villagers and fish: your homestead is thriving. Put your feet up!'],
     tasks=[check('Living the dream')], rewards=[r_crate('epic'), r_xp(15)])

# ---- Croptopia ----
ch.q('seeds', 2, -1.5, deps=['root'], icon='croptopia:tomato_seed', title='Seed Collector', sub='Croptopia',
     desc=['&eCroptopia&r adds dozens of crops. Break grass and wild plants for seeds, or check the market. Collect a handful!'],
     tasks=[tag('croptopia:advancements_seeds', 8, title='Any 8 Croptopia seeds', icon='croptopia:tomato_seed')], rewards=[r_item('minecraft:bone_meal', 16)])
ch.q('orchard', 4, -1.5, deps=['seeds'], icon='croptopia:cherry_sapling', title='Orchard', sub='Fruit trees',
     desc=['Croptopia fruit trees (apple, cherry, banana, lemon and many more) grow fruit you can pick again and again. Plant a little orchard!'],
     tasks=[tag('croptopia:advancements_saplings', 3, title='Any 3 fruit saplings', icon='croptopia:cherry_sapling')], rewards=[r_xp(5)])
ch.q('dairy', 6, -1.5, deps=['seeds'], icon='croptopia:cheese', title='Say Cheese', sub='Kitchen staples',
     desc=['Many Croptopia recipes need staples like &eButter&r, &eCheese&r and &eFlour&r. Make some to keep in the pantry.'],
     tasks=[item('croptopia:butter', 4), item('croptopia:cheese', 4)], rewards=[r_item('minecraft:milk_bucket')])
ch.q('pizza', 8, -1.5, deps=['dairy'], title='Pizza Party', sub='Extra cheese',
     desc=['Bake a &eCheese Pizza&r. Pizza night is a cozy tradition.'],
     tasks=[item('croptopia:cheese_pizza')], rewards=[r_crate('common')])
ch.q('coffee', 10, -1.5, deps=['pizza'], optional=True, title='Coffee Break', sub='Wake up and smell it',
     desc=['Grow coffee beans and brew a &eCoffee&r. It gives a nice speed boost.'],
     tasks=[item('croptopia:coffee')], rewards=[r_xp(5)])

# ---- Farming for Blockheads ----
ch.q('market', 2, 0, deps=['root'], title='Market Day', sub='Shopping for seeds',
     desc=['The &eMarket&r sells seeds, saplings and animals for emeralds. Great for finding crops you have not seen yet.'],
     tasks=[item('farmingforblockheads:market')], rewards=[r_item('minecraft:emerald', 8)])
ch.q('fertilizer', 4, 0, deps=['market'], icon='farmingforblockheads:green_fertilizer', title='Fertile Ground', sub='Three fertilizers',
     desc=['Use fertilizer on farmland: &cRed&r gives a chance of extra crops, &aGreen&r makes crops grow faster, and &eYellow&r stops the farmland being trampled.'],
     tasks=[item('farmingforblockheads:red_fertilizer'), item('farmingforblockheads:green_fertilizer'), item('farmingforblockheads:yellow_fertilizer')],
     rewards=[r_xp(3)])
ch.q('trough', 6, 0, deps=['fertilizer'], title='Feeding Time', sub='Automatic breeding',
     desc=['Fill a &eFeeding Trough&r with food and nearby animals will help themselves and breed.'],
     tasks=[item('farmingforblockheads:feeding_trough')], rewards=[r_item('minecraft:wheat', 16)])
ch.q('nest', 8, 0, deps=['trough'], title='Egg Hunt', sub='Chicken nest',
     desc=['Chickens near a &eChicken Nest&r lay their eggs straight into it. No more egg hunts!'],
     tasks=[item('farmingforblockheads:chicken_nest')], rewards=[r_item('minecraft:egg', 8)])

# ---- Botany Pots ----
ch.q('pot', 2, 1.5, deps=['root'], icon='botanypots:terracotta_botany_pot', title='Potted Plants', sub='Botany Pots',
     desc=['A &eBotany Pot&r grows a crop or sapling in a single block: add soil (dirt, farmland, sand...), then the seed. Right-click to harvest.'],
     tasks=[tag('botanypots:basic_botany_pots', 1, title='Any Botany Pot', icon='botanypots:terracotta_botany_pot')], rewards=[r_item('minecraft:dirt', 16)])
ch.q('hopper_pot', 4, 1.5, deps=['pot'], icon='botanypots:terracotta_hopper_botany_pot', title='Self-Watering', sub='Hopper Botany Pots',
     desc=['&eHopper Botany Pots&r harvest by themselves and push the crop into a chest or hopper below. A wall of these is a compact automatic farm.'],
     tasks=[tag('botanypots:hopper_botany_pots', 4, title='Any 4 Hopper Botany Pots', icon='botanypots:terracotta_hopper_botany_pot')], rewards=[r_crate('common')])

# ---- Easy Villagers ----
ch.q('villager', 2, 3, deps=['root'], icon='easy_villagers:villager', title='Pocket Villager', sub='Easy Villagers',
     desc=['Crouch and right-click a villager to pick it up as an item. Yes, really. Carry them wherever you like.'],
     tasks=[item('easy_villagers:villager')], rewards=[r_item('minecraft:emerald', 4)])
ch.q('trader', 4, 3, deps=['villager'], title='Shopkeeper', sub='Trader block',
     desc=['Put a villager and its workstation in a &eTrader&r block to trade in one compact space. The &eAuto Trader&r trades by itself.'],
     tasks=[item('easy_villagers:trader')], rewards=[r_item('minecraft:emerald', 8)])
ch.q('breeder', 6, 3, deps=['trader'], title='Villager Nursery', sub='Breeder and incubator',
     desc=['The &eBreeder&r makes baby villagers from two adults and some food; the &eIncubator&r grows them up quickly.'],
     tasks=[item('easy_villagers:breeder'), item('easy_villagers:incubator')], rewards=[r_item('minecraft:bread', 16)])
ch.q('iron_farm', 8, 3, deps=['breeder'], title='Iron Farm in a Box', sub='Golem not included',
     desc=['The &eIron Farm&r block makes iron like a full golem farm, using a villager inside. The &eFarmer&r block grows crops the same way.'],
     tasks=[item('easy_villagers:iron_farm'), item('easy_villagers:farmer')], rewards=[r_crate('common')])
ch.q('piglins', 10, 3, deps=['iron_farm'], optional=True, icon='easy_piglins:barterer', title='Bartering Made Easy', sub='Easy Piglins',
     desc=['&eEasy Piglins&r works the same way: pick up a piglin and put it in a &eBarterer&r to trade gold for Nether goodies.'],
     tasks=[item('easy_piglins:barterer')], rewards=[r_item('minecraft:gold_ingot', 8)])

# ---- Aquaculture ----
ch.q('rod', 2, -3, deps=['root'], icon='aquaculture:iron_fishing_rod', title='Gone Fishing', sub='Aquaculture',
     desc=['&eAquaculture&r adds loads of fish, sorted by biome. An &eIron Fishing Rod&r is a good start. Different rivers, oceans and jungles hide different fish.'],
     tasks=[item('aquaculture:iron_fishing_rod')], rewards=[r_item('aquaculture:worm', 8)])
ch.q('tackle', 4, -3, deps=['rod'], title='Tackle Box', sub='Customise your rod',
     desc=['Open a &eTackle Box&r to fit your rod with &ehooks&r, &elines&r, &ebobbers&r and bait. Hooks change what you catch or how; worms catch fish faster.'],
     tasks=[item('aquaculture:tackle_box'), item('aquaculture:iron_hook')], rewards=[r_item('aquaculture:fishing_line')])
ch.q('fillet', 6, -3, deps=['tackle'], title='Fresh Fillets', sub='Fillet knife',
     desc=['A &eFillet Knife&r turns fish into &eFish Fillets&r. Big fish give lots of fillets. Cook them up!'],
     tasks=[item('aquaculture:iron_fillet_knife'), item('aquaculture:fish_fillet_raw', 8)], rewards=[r_item('aquaculture:sushi', 2)])
ch.q('worms', 8, -3, deps=['tackle'], title='Worm Farm', sub='Endless bait',
     desc=['A &eWorm Farm&r turns compostable scraps into worms for bait.'],
     tasks=[item('aquaculture:worm_farm')], rewards=[r_xp(3)])
ch.q('treasure', 10, -3, deps=['fillet'], icon='aquaculture:neptunes_bounty', title='Sunken Treasure', sub='What\'s in the box?',
     desc=['Every so often you will fish up a &eBox&r, a &eLockbox&r, a &eTreasure Chest&r or even &eNeptune\'s Bounty&r. Open them for goodies.'],
     tasks=[item('aquaculture:treasure_chest')], rewards=[r_crate('common')])
ch.q('neptunium', 12, -3, deps=['treasure'], optional=True, title='Neptunium', sub='Treasure of the sea',
     desc=['&eNeptunium&r, from Neptune\'s Bounty, makes the best fishing rod and sea-themed gear. Neptunium armor is great underwater.'],
     tasks=[item('aquaculture:neptunium_ingot', 4)], rewards=[r_crate('rare')])
ch.q('big_catch', 4, -4.5, deps=['rod'], icon='aquaculture:tuna', title='The Big One', sub='Variety catch',
     desc=['Catch a &eTuna&r (oceans), a &eCatfish&r (swamps) and a &ePiranha&r (jungles). Each biome has its own fish!'],
     tasks=[item('aquaculture:tuna'), item('aquaculture:catfish'), item('aquaculture:piranha')], rewards=[r_xp(10)])
ch.q('mount', 6, -4.5, deps=['big_catch'], optional=True, icon='aquaculture:oak_fish_mount', title='Trophy Wall', sub='Mount your catch',
     desc=['Put your proudest catch on a &eFish Mount&r and hang it on the wall.'],
     tasks=[item('aquaculture:oak_fish_mount')], rewards=[r_xp(3)])

# ---- Naturalist ----
ch.q('bugs', 2, 4.5, deps=['root'], icon='naturalist:bug_net', title='Bug Catcher', sub='Naturalist',
     desc=['&eNaturalist&r fills the world with animals: deer, bears, birds, snails, butterflies and more. Use a &eBug Net&r to catch a butterfly.'],
     tasks=[item('naturalist:bug_net'), item('naturalist:butterfly')], rewards=[r_xp(3)])
ch.q('snail', 4, 4.5, deps=['bugs'], optional=True, title='Slow and Steady', sub='Snail in a bucket',
     desc=['Find a snail and scoop it up in a bucket.'],
     tasks=[item('naturalist:snail_bucket')], rewards=[r_xp(3)])
