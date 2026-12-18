from qlib import *
import qlib

ch = Chapter('kitchen', 'The Kitchen', qlib.G['cozy'], 0, 'farmersdelight:cooking_pot',
             subtitle='Good food, warm hearth')
ch.autofocus = 'root'
FD = 'farmersdelight:main/'

ch.q('root', 0, 0, deps=['welcome:welcome'], shape='gear', size=2.0, icon='farmersdelight:flint_knife',
     title='The Kitchen', sub='Every cozy home needs one',
     desc=['&6Farmer\'s Delight&r turns cooking into a proper hobby: knives, cutting boards, cooking pots, skillets and a huge menu. Its add-ons bring Nether, End and ocean dishes, and &eCooking for Blockheads&r gives you a real kitchen.',
           '',
           'Start with a &eKnife&r. A flint one is fine.'],
     tasks=[tag('forge:tools/knives', 1, title='Any knife', icon='farmersdelight:flint_knife')], rewards=[r_item('minecraft:bread', 4), r_xp(2)])

# ---- spine ----
ch.q('board', 2, 0, deps=['root'], title='Chop Chop', sub='Cutting Board',
     desc=['Place an item on a &eCutting Board&r and hit it with a knife to slice it: meat into cuts, cabbage into leaves, logs into bark. Axes and pickaxes work on some things too.'],
     tasks=[item('farmersdelight:cutting_board'), adv(FD + 'use_cutting_board', 'Use the cutting board')], rewards=[r_xp(3)])
ch.q('stove', 4, -1.5, deps=['board'], title='Fired Up', sub='Stove',
     desc=['A &eStove&r is a campfire you can cook on and put pots and skillets on top of. Light it with flint and steel. A campfire works too.'],
     tasks=[item('farmersdelight:stove')], rewards=[r_item('minecraft:coal', 8)])
ch.q('pot', 4, 0, deps=['board'], shape='hexagon', title='What\'s Cooking?', sub='Cooking Pot',
     desc=['The &eCooking Pot&r makes soups, stews and meals. Put it over heat (a stove, campfire or fire), open it, add ingredients and wait. Meals that need a bowl will take one from the container slot.'],
     tasks=[item('farmersdelight:cooking_pot'), adv(FD + 'place_cooking_pot', 'Place a cooking pot')], rewards=[r_item('minecraft:bowl', 8)])
ch.q('skillet', 6, -1.5, deps=['stove'], title='Sizzle', sub='Skillet',
     desc=['A &eSkillet&r on a stove cooks food placed into it, one item at a time. You can also hold it and right-click to cook in your hand, or swing it at monsters. Bonk!'],
     tasks=[item('farmersdelight:skillet')], rewards=[r_item('farmersdelight:fried_egg', 4)])
ch.q('meals', 6, 0, deps=['pot'], icon='farmersdelight:beef_stew', title='Hearty Meals', sub='Comfort food',
     desc=['Meals give &eNourishment&r (no hunger loss while you eat well) or &eComfort&r (regeneration while you rest). Cook five different meals.'],
     tasks=[tag('farmersdelight:meals', 5, title='Any 5 meals', icon='farmersdelight:beef_stew'), adv(FD + 'eat_nourishing_food', 'Eat a nourishing meal')],
     rewards=[r_crate('common')])
ch.q('feast', 8, 0, deps=['meals'], icon='farmersdelight:roast_chicken_block', title='Feast!', sub='Dinner for everyone',
     desc=['&eFeasts&r are placed as blocks. Each guest takes a serving with a bowl. Perfect for multiplayer dinners!'],
     tasks=[adv(FD + 'place_feast', 'Place a feast', icon='farmersdelight:roast_chicken_block')], rewards=[r_xp(10)])
ch.q('master', 12, 0, deps=['feast', 'cfb_table', 'delights'], shape='gear', size=1.75, icon='farmersdelight:honey_glazed_ham_block',
     title='Master Chef', sub='The whole menu',
     desc=['Cook every meal Farmer\'s Delight has to offer. A true master chef!'],
     tasks=[adv(FD + 'master_chef', 'Master Chef', icon='farmersdelight:honey_glazed_ham_block')], rewards=[r_crate('epic'), r_xp(20)])

# ---- dishes ----
ch.q('burger', 2, 3, deps=['board'], title='Burger Time', sub='With all the fixings',
     desc=['Mince beef into a patty, cook it, and stack it with bread, cabbage, tomato and onion.'],
     tasks=[item('farmersdelight:hamburger')], rewards=[r_xp(5)])
ch.q('pasta', 4, 3, deps=['pot'], title='Mamma Mia', sub='Pasta night',
     desc=['Make &eRaw Pasta&r from wheat dough, then cook it with meatballs and tomato sauce.'],
     tasks=[item('farmersdelight:pasta_with_meatballs')], rewards=[r_xp(5)])
ch.q('pie', 6, 3, deps=['meals'], icon='farmersdelight:apple_pie', title='Sweet Tooth', sub='Pies and cakes',
     desc=['Bake a pie, any pie! Place it to cut slices. Sweet berry cheesecake is a crowd favourite.'],
     tasks=[tag('farmersdelight:pies', 1, title='Any pie', icon='farmersdelight:apple_pie')], rewards=[r_item('minecraft:sugar', 16)])
ch.q('pets', 8, 3, deps=['meals'], optional=True, title='Pet Treats', sub='For the good boys and girls',
     desc=['&eDog Food&r heals and buffs tamed wolves; &eHorse Feed&r does the same for horses.'],
     tasks=[item('farmersdelight:dog_food'), item('farmersdelight:horse_feed')], rewards=[r_item('minecraft:bone', 16)])
ch.q('ham', 10, 3, deps=['feast'], optional=True, title='The Big Ham', sub='Honey glazed',
     desc=['Hunt a hog for &eHam&r and turn it into the legendary &eHoney Glazed Ham&r feast.'],
     tasks=[item('farmersdelight:honey_glazed_ham_block')], rewards=[r_crate('common')])

# ---- farming ----
ch.q('wild', 2, 1.5, deps=['root'], icon='farmersdelight:wild_cabbages', title='Wild Crops', sub='Foraging',
     desc=['Wild cabbages, tomatoes, onions, rice and more grow out in the world. Break them for seeds and crops you can farm.'],
     tasks=[adv(FD + 'get_fd_seed', 'Find a Farmer\'s Delight crop', icon='farmersdelight:cabbage_seeds')], rewards=[r_item('minecraft:bone_meal', 16)])
ch.q('crops', 4, 1.5, deps=['wild'], icon='farmersdelight:tomato', title='Veggie Patch', sub='Grow them all',
     desc=['Grow &eCabbage&r, &eTomatoes&r, &eOnions&r and &eRice&r. Rice grows in shallow water; tomatoes climb ropes for a bigger harvest.'],
     tasks=[item('farmersdelight:cabbage', 4), item('farmersdelight:tomato', 4), item('farmersdelight:onion', 4), item('farmersdelight:rice', 4)],
     rewards=[r_item('farmersdelight:rope', 16)])
ch.q('soil', 6, 1.5, deps=['crops'], title='Rich Soil', sub='The good dirt',
     desc=['&eOrganic Compost&r slowly turns into &eRich Soil&r. Crops on rich soil farmland grow faster, and mushrooms on it become colonies.'],
     tasks=[item('farmersdelight:organic_compost'), adv(FD + 'get_rich_soil', 'Get rich soil', icon='farmersdelight:rich_soil')], rewards=[r_xp(5)])
ch.q('straw', 8, 1.5, deps=['crops'], optional=True, title='Straw and Canvas', sub='Farm crafts',
     desc=['Cut grass and wheat with a knife for &eStraw&r. Straw makes canvas, rugs, tatami mats and bales.'],
     tasks=[item('farmersdelight:straw', 8), item('farmersdelight:canvas', 2)], rewards=[r_xp(3)])

# ---- pantry ----
ch.q('cabinet', 2, -1.5, deps=['root'], icon='farmersdelight:oak_cabinet', title='Pantry Space', sub='Cabinets and crates',
     desc=['&eCabinets&r are kitchen storage that match every wood. Crop &ecrates&r and bags pack nine of a crop into one block.'],
     tasks=[tag('farmersdelight:cabinets', 1, title='Any cabinet', icon='farmersdelight:oak_cabinet'), item('farmersdelight:cabbage_crate')], rewards=[r_xp(3)])

# ---- add-on delights ----
ch.q('delights', 10, 0, deps=['nether_d', 'end_d', 'ocean_d'], icon='delightful:matcha_latte', title='World Cuisine', sub='Every Delight',
     desc=['You have cooked across the Nether, the End and the oceans. Impressive range, chef!'],
     tasks=[check('Bon appétit!')], rewards=[r_crate('rare')])
ch.q('nether_d', 4, -3, deps=['pot'], icon='nethersdelight:blackstone_stove', title='Nether\'s Delight', sub='Spicy',
     desc=['&eNether\'s Delight&r adds Nether cooking: a blackstone stove, hoglin and strider dishes, and the &eMachete&r.'],
     tasks=[item('nethersdelight:blackstone_stove'), item('nethersdelight:hoglin_loin')], rewards=[r_xp(5)])
ch.q('end_d', 6, -3, deps=['nether_d'], icon='ends_delight:end_stove', title='End\'s Delight', sub='Out of this world',
     desc=['&eEnd\'s Delight&r adds chorus, shulker and even dragon dishes, plus the End Stove. Start with some chorus fruit grain.'],
     tasks=[item('ends_delight:end_stove'), item('ends_delight:chorus_fruit_grain')], rewards=[r_xp(5)])
ch.q('ocean_d', 8, -3, deps=['pot'], icon='oceansdelight:guardian_soup', title='Ocean\'s Delight', sub='Fresh from the sea',
     desc=['&eOcean\'s Delight&r cooks up squid, guardians and even pufferfish. Try a &eTentacle on a Stick&r.'],
     tasks=[item('oceansdelight:tentacle_on_a_stick')], rewards=[r_item('minecraft:cooked_cod', 8)])
ch.q('delightful', 2, -3, deps=['root'], icon='delightful:jam_jar', title='Delightful', sub='Jams, teas and treats',
     desc=['&eDelightful&r adds more snacks and drinks: jams, matcha, ice cream and more. Make a jar of jam.'],
     tasks=[item('delightful:jam_jar')], rewards=[r_item('minecraft:sweet_berries', 16)])

# ---- Cooking for Blockheads ----
ch.q('cfb_book', 2, -4.5, deps=['root'], icon='cookingforblockheads:recipe_book', title='Cookbook', sub='Cooking for Blockheads',
     desc=['&eCooking for Blockheads&r builds a real kitchen. The &eRecipe Book&r shows every food you can make from what you are carrying.'],
     tasks=[item('cookingforblockheads:recipe_book')], rewards=[r_xp(2)])
ch.q('cfb_table', 4, -4.5, deps=['cfb_book'], shape='hexagon', title='The Cooking Table', sub='Kitchen multiblock',
     desc=['The &eCooking Table&r is the heart of the kitchen: it can see into every connected fridge, counter, cabinet and sink, and craft any food from their contents.'],
     tasks=[item('cookingforblockheads:cooking_table')], rewards=[r_crate('common')])
ch.q('cfb_fridge', 6, -4.5, deps=['cfb_table'], title='Cool It', sub='Fridge and counters',
     desc=['&eFridges&r, &eCounters&r and &eCabinets&r connected to the Cooking Table become part of your kitchen storage.'],
     tasks=[item('cookingforblockheads:fridge'), item('cookingforblockheads:counter', 2)], rewards=[r_xp(3)])
ch.q('cfb_oven', 8, -4.5, deps=['cfb_fridge'], title='Bake Off', sub='Oven',
     desc=['The &eOven&r cooks nine things at once. Put a &eHeating Unit&r under it and the Cooking Table can bake with it too.'],
     tasks=[item('cookingforblockheads:oven')], rewards=[r_item('minecraft:coal', 16)])
ch.q('cfb_sink', 10, -4.5, deps=['cfb_oven'], title='Endless Water', sub='Sink and cow in a jar',
     desc=['A &eSink&r gives infinite water to the kitchen. A &eCow in a Jar&r (yes, really) gives infinite milk: drop an anvil on a cow over a milk jar. Moo.'],
     tasks=[item('cookingforblockheads:sink')], rewards=[r_xp(5)])
ch.q('cfb_extras', 10, -3, deps=['cfb_sink'], optional=True, icon='cookingforblockheads:toaster', title='Gadgets', sub='Toaster and spice rack',
     desc=['A &eToaster&r toasts bread, the &eSpice Rack&r holds your spices on the wall, and the &eTool Rack&r shows off your knives.'],
     tasks=[item('cookingforblockheads:toaster'), item('cookingforblockheads:spice_rack')], rewards=[r_xp(3)])

# ---- Spice of Life ----
ch.q('diet', 0, 3, deps=['root'], icon='solcarrot:food_book', title='Variety Is the Spice', sub='Spice of Life: Carrot Edition',
     desc=['Every &enew&r food you eat counts towards your next milestone, and each milestone gives you &cextra hearts&r. Craft the &eFood Book&r to see what you have tried.'],
     tasks=[item('solcarrot:food_book')], rewards=[r_item('minecraft:golden_carrot', 4)])
ch.q('diet2', 0, 4.5, deps=['diet'], icon='minecraft:golden_apple', title='Foodie', sub='Earn a heart',
     desc=['Reach your first diet milestone and gain a heart. Keep trying new foods for more!'],
     tasks=[check('I gained a heart from new foods')], rewards=[r_crate('common')])
