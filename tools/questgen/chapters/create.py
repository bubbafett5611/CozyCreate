from qlib import *
import qlib

ch = Chapter('create', 'Create: Kinetics 101', qlib.G['create'], 0, 'create:cogwheel',
             cid='389AF0FFEBEC11B5', subtitle='Shafts, cogs and your first machines')
ch.autofocus = 'root'
PONDER = 'Hold &eW&r while hovering over it to watch the Ponder scene.'

ch.q('root', 0, 0, deps=['welcome:stone_pick'], shape='gear', size=2.0, icon='create:andesite_alloy',
     title='Create!', sub='Everything starts with alloy',
     desc=['&6Create&r is all about &erotation&r. Things like water wheels make rotation, shafts and cogs carry it, and machines use it to press, mix, crush and move things.',
           '',
           '&eAndesite Alloy&r is the first thing you need: mix andesite with iron nuggets (or zinc nuggets) in a crafting table. You will use it in almost every early machine.',
           '',
           'Stuck on anything? Hover over a Create item and hold &eW&r to open its &bPonder&r scene.'],
     tasks=[item('create:andesite_alloy', 8)], rewards=[r_item('create:andesite_alloy', 8), r_xp(3)])

# ---- left extras ----
ch.q('toolbox', -2, 0, deps=['root'], icon='create:brown_toolbox', title='Organised Chaos', sub='Tools within reach',
     desc=['A &eToolbox&r holds stacks of tools and parts. Place it in your workshop, then use the toolbox keybind (see Controls) to grab items from it while you are nearby. Dye it to match your build!'],
     tasks=[tag('create:toolboxes', title='Any Toolbox', icon='create:brown_toolbox')], rewards=[r_xp(3)])
ch.q('sandpaper', -2, 1.5, deps=['root'], title='Smooth Operator', sub='Polish it up',
     desc=['Hold right-click with &eSand Paper&r and something to polish in your offhand. Polished Rose Quartz is used in electron tubes later on, so start a little stockpile.'],
     tasks=[item('create:sand_paper'), item('create:polished_rose_quartz', 4)], rewards=[r_item('create:rose_quartz', 4)])

# ---- y=-1.5 ----
ch.q('wrench', 0, -1.5, deps=['root'], title='The Right Tool', sub='Every engineer needs one',
     desc=['The &eWrench&r rotates Create blocks with right-click and picks them up instantly with shift-right-click. It is the fastest way to fix a cog facing the wrong way.'],
     tasks=[item('create:wrench')], rewards=[r_xp(2)])
ch.q('crank', 2, -1.5, deps=['shaft_cog'], title='Elbow Grease', sub='Human-powered rotation',
     desc=['The &eHand Crank&r makes rotation while you hold right-click on it. It is weak and tiring, but great for testing a machine before you build a real power source.'],
     tasks=[item('create:hand_crank')], rewards=[r_item('minecraft:bread', 4)])
ch.q('goggles', 4, -1.5, deps=['water_wheel'], title='Engineer\'s Goggles', sub='See the stress',
     desc=['Wear these and look at any kinetic block to see its speed (&eRPM&r) and &eStress&r.',
           '',
           'Every power source has a &aStress Capacity&r; every machine has a &cStress Impact&r. If machines ask for more than your sources give, the whole network stops (it is &coverstressed&r). Add more sources or slow things down.'],
     tasks=[item('create:goggles')], rewards=[r_xp(3)])
ch.q('stressometer', 6, -1.5, deps=['goggles'], title='Measure Twice', sub='Gauges for your network',
     desc=['The &eSpeedometer&r shows RPM and the &eStressometer&r shows how much of your network\'s capacity is in use. Pop them inline on a shaft somewhere you will see them.'],
     tasks=[item('create:speedometer'), item('create:stressometer')], rewards=[r_xp(3)])

# ---- y=0 spine ----
ch.q('shaft_cog', 2, 0, deps=['root'], icon='create:cogwheel', title='Cogs & Shafts', sub='Carrying the spin',
     desc=['&eShafts&r carry rotation in a straight line. &eCogwheels&r pass it sideways to other cogs next to them, and each neighbour spins the opposite way.',
           '', PONDER],
     tasks=[item('create:shaft', 8), item('create:cogwheel', 4)], rewards=[r_item('create:shaft', 8)])
ch.q('water_wheel', 4, 0, deps=['shaft_cog'], shape='hexagon', title='Water Power', sub='Your first real generator',
     desc=['A &eWater Wheel&r spins when water flows past its paddles. Place it on a shaft and run a stream over or beside it. More flowing water means a steadier wheel.',
           '',
           'Chain several wheels on one shaft for more stress capacity.'],
     tasks=[item('create:water_wheel')], rewards=[r_item('create:water_wheel'), r_xp(5)])
ch.q('windmill', 6, 0, deps=['water_wheel'], title='Catching the Breeze', sub='Sails up!',
     desc=['A &eWindmill Bearing&r with sails attached becomes a windmill. Glue sails (or wool) to the front of the bearing, then right-click the bearing to start it. More sails means more stress capacity.',
           '', PONDER],
     tasks=[item('create:windmill_bearing'), item('create:white_sail', 8)], rewards=[r_item('create:white_sail', 8)])
ch.q('large_wheel', 8, 0, deps=['windmill'], optional=True, title='Big Wheel Keeps On Turning', sub='Slow but mighty',
     desc=['The &eLarge Water Wheel&r turns slower than the small one but carries much more stress. Great for heavy machinery once you have a river to spare.'],
     tasks=[item('create:large_water_wheel')], rewards=[r_crate('common')])

# ---- y=1.5 ----
ch.q('casing', 0, 1.5, deps=['root'], title='Encased', sub='Tidy and safe',
     desc=['Right-click a stripped log or stripped wood with Andesite Alloy to make &eAndesite Casing&r. Casing is the body of many machines. You can also right-click shafts and cogs with casing to encase them.'],
     tasks=[item('create:andesite_casing', 4)], rewards=[r_item('create:andesite_casing', 4)])
ch.q('large_cog', 2, 1.5, deps=['shaft_cog'], title='Gear Ratios', sub='Faster! Or slower!',
     desc=['Put a &eLarge Cogwheel&r diagonally next to a small one. Going small to large halves the speed; large to small doubles it. Faster machines work quicker but use more stress.'],
     tasks=[item('create:large_cogwheel', 2)], rewards=[r_item('create:cogwheel', 4)])
ch.q('millstone', 4, 1.5, deps=['water_wheel'], title='Grind It Up', sub='The humble millstone',
     desc=['The &eMillstone&r grinds whatever you drop in the top: wheat into flour, flowers into dyes, ores into crushed ore. Power it from below or the side and pull the results out with a funnel or by hand.'],
     tasks=[item('create:millstone')], rewards=[r_xp(3)])
ch.q('crushing', 6, 1.5, deps=['millstone', 'large_cog'], shape='hexagon', title='Crushing It', sub='Two wheels, one purpose',
     desc=['Two &eCrushing Wheels&r side by side, spinning &etowards each other&r, crush anything dropped between them. They are much faster than a millstone and give extra outputs.',
           '', PONDER],
     tasks=[item('create:crushing_wheel', 2)], rewards=[r_crate('common')])
ch.q('crushed_ore', 8, 1.5, deps=['crushing'], title='Ore Doubling', sub='Crushed, then smelted',
     desc=['Crushing raw ore gives &eCrushed Ore&r plus a chance of extras. Smelt it for an ingot, or wash it with a fan for a pile of nuggets. Either way you get more metal per ore.'],
     tasks=[item('create:crushed_raw_iron', 16)], rewards=[r_item('minecraft:raw_iron', 8)])
ch.q('capstone', 12, 1.5, deps=['crushed_ore', 'mixer', 'washing', 'funnel', 'tank'], shape='gear', size=1.75,
     icon='create:brass_ingot', title='Kinetic Graduate', sub='Ready for brass',
     desc=['You have rotation, processing, belts and fluids. Time for the next step: &6brass&r.',
           '',
           'Finishing this unlocks &eCreate: Brass & Automation&r.'],
     tasks=[check('I\'m ready for brass!')], rewards=[r_crate('rare'), r_xp(10)])

# ---- y=3 ----
ch.q('gearbox', 2, 3, deps=['large_cog'], title='Round the Corner', sub='Change direction',
     desc=['A &eGearbox&r passes rotation out of all four sides, reversing some of them. The &eVertical Gearbox&r does the same up and down.'],
     tasks=[item('create:gearbox')], rewards=[r_xp(2)])
ch.q('press', 4, 3, deps=['water_wheel', 'casing'], shape='hexagon', title='Under Pressure', sub='Flatten it!',
     desc=['The &eMechanical Press&r stamps items on a depot or belt below it. Its first job: turning ingots into &eSheets&r.',
           '',
           'Above a basin it &ecompacts&r things instead, like 9 nuggets into an ingot.'],
     tasks=[item('create:mechanical_press'), item('create:iron_sheet', 8)], rewards=[r_item('create:iron_sheet', 8)])
ch.q('mixer', 6, 3, deps=['press'], title='Mix It Up', sub='Whisk, whisk, whisk',
     desc=['The &eMechanical Mixer&r stirs the contents of a &eBasin&r below it. It can make alloys in bulk, turn flour and water into dough, and later, make brass with heat.'],
     tasks=[item('create:basin'), item('create:mechanical_mixer')], rewards=[r_item('create:basin')])
ch.q('dough', 8, 3, deps=['mixer', 'millstone'], title='Bread From Scratch', sub='Grind, mix, bake',
     desc=['Grind wheat into &eWheat Flour&r, then mix it with water in a basin to make &eDough&r. Bake it for bread, or use it in Farmer\'s Delight recipes.'],
     tasks=[item('create:wheat_flour', 8), item('create:dough', 4)], rewards=[r_item('minecraft:wheat_seeds', 16)])
ch.q('sifter', 10, 3, deps=['millstone'], optional=True, icon='createsifter:sifter', title='Sift Through It', sub='Treasure in the gravel',
     desc=['&eCreate Sifting&r adds the &eSifter&r: put a mesh in it, feed it gravel, sand or dust, and it filters out bonus goodies. Better meshes find better loot.'],
     tasks=[item('createsifter:sifter'), item('createsifter:string_mesh')], rewards=[r_item('createsifter:andesite_mesh')])

# ---- y=4.5: fans ----
ch.q('clutch', 2, 4.5, deps=['gearbox'], title='Shifty Business', sub='Redstone control',
     desc=['A &eClutch&r disconnects the shaft when powered by redstone. A &eGearshift&r reverses it. Use them to turn machines on and off with a lever.'],
     tasks=[item('create:clutch'), item('create:gearshift')], rewards=[r_item('minecraft:redstone', 8)])
ch.q('fan', 4, 4.5, deps=['press'], title='Big Fan', sub='Blow it away',
     desc=['An &eEncased Fan&r pushes (or pulls) air and items. Put a block in front of it and the air passing through processes items: this is &ebulk processing&r.',
           '',
           'Water = washing, fire or lava = smelting, campfire = smoking, soul fire = haunting.'],
     tasks=[item('create:encased_fan')], rewards=[r_item('create:propeller')])
ch.q('washing', 6, 4.5, deps=['fan'], icon='minecraft:water_bucket', title='Bulk Washing', sub='Splish splash',
     desc=['Put flowing or still water in front of a fan and drop items into the stream. Washing crushed ore gives nuggets, gravel gives flint and iron, and sand gives clay.'],
     tasks=[check('Washed something')], rewards=[r_item('minecraft:iron_nugget', 18)])
ch.q('smoking', 8, 4.5, deps=['fan'], icon='minecraft:campfire', title='Bulk Smoking & Blasting', sub='Mass cooking',
     desc=['A campfire in front of a fan smokes food; lava or fire smelts things like a furnace. Toss a stack of raw meat through and watch it come out cooked.'],
     tasks=[check('Cooked in bulk')], rewards=[r_item('minecraft:cooked_beef', 8)])
ch.q('haunting', 10, 4.5, deps=['smoking'], optional=True, icon='minecraft:soul_campfire', title='Spooky Air', sub='Haunted processing',
     desc=['Soul fire (or a soul campfire) in front of a fan &ehaunts&r items: torches become soul torches, and some items change into rare variants. Check JEI under "Bulk Haunting".'],
     tasks=[check('Haunted something')], rewards=[r_item('minecraft:soul_sand', 8)])

# ---- y=6: fluids ----
ch.q('copper_casing', 2, 6, deps=['casing'], title='Copper Casing', sub='For fluids',
     desc=['Just like andesite casing, but right-click stripped wood with a &ecopper ingot&r. Copper parts move fluids.'],
     tasks=[item('create:copper_casing', 4)], rewards=[r_item('minecraft:copper_ingot', 8)])
ch.q('pump', 4, 6, deps=['copper_casing'], title='Pump It', sub='Fluid in motion',
     desc=['&eFluid Pipes&r carry liquids, and a &eMechanical Pump&r pushes them along in the direction it faces. Pipes can pull straight from a source block or a tank.'],
     tasks=[item('create:fluid_pipe', 8), item('create:mechanical_pump')], rewards=[r_item('create:fluid_pipe', 8)])
ch.q('tank', 6, 6, deps=['pump'], title='Tanked', sub='Store your liquids',
     desc=['&eFluid Tanks&r combine into bigger tanks when placed together (up to 3 wide). Stick a pipe on and fill them with water, lava or anything else.'],
     tasks=[item('create:fluid_tank', 2)], rewards=[r_xp(3)])
ch.q('spout', 8, 6, deps=['tank'], title='Fill \'Er Up', sub='Spouts and drains',
     desc=['A &eSpout&r pours fluid into items on a depot or belt below it: fill bottles, buckets and more. An &eItem Drain&r does the opposite, emptying items you drop on it.'],
     tasks=[item('create:spout'), item('create:item_drain')], rewards=[r_item('minecraft:glass_bottle', 8)])
ch.q('hose', 10, 6, deps=['tank'], optional=True, title='Hose It Down', sub='Drain a lake',
     desc=['The &eHose Pulley&r lowers a hose into a body of fluid and pumps it out (or fills it up). Large enough bodies of water count as infinite.'],
     tasks=[item('create:hose_pulley')], rewards=[r_xp(5)])

# ---- y=-3: logistics ----
ch.q('belt', 2, -3, deps=['shaft_cog'], title='Conveyor Belts', sub='Items on the move',
     desc=['Use a &eBelt Connector&r on two shafts to link them with a belt (up to 20 blocks). Belts carry items and entities and can run up or down slopes.',
           '', PONDER],
     tasks=[item('create:belt_connector', 4)], rewards=[r_item('minecraft:dried_kelp', 16)])
ch.q('depot', 4, -3, deps=['belt'], title='Put It There', sub='A place for things',
     desc=['A &eDepot&r holds one stack for machines to work on. Put a press or a spout above it and drop items on top.'],
     tasks=[item('create:depot', 2)], rewards=[r_xp(2)])
ch.q('funnel', 6, -3, deps=['depot'], title='Funnels & Tunnels', sub='In and out',
     desc=['&eAndesite Funnels&r pull items out of inventories and belts, or push them in. &eAndesite Tunnels&r on a belt split items evenly between belts side by side.'],
     tasks=[item('create:andesite_funnel', 4), item('create:andesite_tunnel', 2)], rewards=[r_item('create:andesite_alloy', 8)])
ch.q('chute', 8, -3, deps=['funnel'], title='Going Down', sub='Vertical item transport',
     desc=['A &eChute&r moves items straight down by gravity. Add a fan below to push items up instead.'],
     tasks=[item('create:chute', 4)], rewards=[r_xp(2)])
ch.q('ejector', 10, -3, deps=['chute'], optional=True, title='Yeet!', sub='Flinging items',
     desc=['The &eWeighted Ejector&r launches items (and you!) to a target. Hold it and right-click the spot to aim before placing it.'],
     tasks=[item('create:weighted_ejector')], rewards=[r_xp(5)])

# ---- y=-4.5: contraptions ----
ch.q('drill', 2, -4.5, deps=['belt'], title='Drill & Saw', sub='Automatic block breaking',
     desc=['The &eMechanical Drill&r breaks blocks in front of it. The &eMechanical Saw&r cuts trees, and on a belt it saws wood into planks and more. Both get much more interesting on a moving contraption.'],
     tasks=[item('create:mechanical_drill'), item('create:mechanical_saw')], rewards=[r_xp(3)])
ch.q('piston', 4, -4.5, deps=['drill'], title='It\'s Alive!', sub='Your first contraption',
     desc=['A &eMechanical Piston&r pushes blocks attached to it. Use &eSuper Glue&r to stick blocks together into a single moving &econtraption&r. Drills, saws and harvesters still work while they move.',
           '', PONDER],
     tasks=[item('create:mechanical_piston'), item('create:super_glue')], rewards=[r_item('create:piston_extension_pole', 8)])
ch.q('bearing', 6, -4.5, deps=['piston'], title='Spin Me Round', sub='Rotating contraptions',
     desc=['A &eMechanical Bearing&r spins whatever is glued to its face. Build a rotating door, a carousel, or a giant drill head.'],
     tasks=[item('create:mechanical_bearing')], rewards=[r_xp(3)])
ch.q('cart', 8, -4.5, deps=['bearing'], title='Rolling Contraptions', sub='Minecarts, but cooler',
     desc=['A &eCart Assembler&r on a powered rail picks up blocks glued above it and carries them on a minecart. A great way to make a tree farm or tunnel bore.'],
     tasks=[item('create:cart_assembler')], rewards=[r_item('minecraft:rail', 16)])
ch.q('harvester', 10, -4.5, deps=['cart'], title='Farming on the Move', sub='Harvest, plough, repeat',
     desc=['&eMechanical Harvesters&r on a moving contraption gather fully grown crops and leave the plant. &eMechanical Ploughs&r till dirt and break small blocks. Build a sweeping farm machine!'],
     tasks=[item('create:mechanical_harvester'), item('create:mechanical_plough')], rewards=[r_crate('common')])
