from qlib import *
import qlib

ch = Chapter('create_brass', 'Create: Brass & Automation', qlib.G['create'], 1, 'create:brass_ingot',
             subtitle='Heat, brass, and machines that think')
ch.autofocus = 'blaze'

# ---- spine ----
ch.q('blaze', 0, 0, deps=['create:capstone'], shape='gear', size=2.0, icon='create:blaze_burner',
     title='Blaze in a Can', sub='A very warm friend',
     desc=['Some recipes need &eheat&r. Craft an &eEmpty Blaze Burner&r, find a Blaze in a Nether fortress (or its spawner) and right-click it to scoop it up.',
           '',
           'Put the Blaze Burner under a basin and feed it any furnace fuel to heat it.'],
     tasks=[item('create:blaze_burner')], rewards=[r_item('minecraft:blaze_rod', 4), r_xp(5)])
ch.q('brass', 2, 0, deps=['blaze'], shape='hexagon', title='Brass Tacks', sub='Copper + zinc + heat',
     desc=['Put copper and zinc in a basin over a lit Blaze Burner and mix them with a Mechanical Mixer. Out comes &6Brass&r, the metal behind every smart machine.'],
     tasks=[item('create:brass_ingot', 16)], rewards=[r_item('create:zinc_ingot', 8), r_item('minecraft:copper_ingot', 8)])
ch.q('brass_casing', 4, 0, deps=['brass'], title='Brass Casing', sub='The good stuff',
     desc=['Right-click stripped wood with a brass ingot to make &eBrass Casing&r, the shell of most advanced machines.'],
     tasks=[item('create:brass_casing', 8)], rewards=[r_item('create:brass_casing', 4)])
ch.q('tube', 6, 0, deps=['brass', 'create:sandpaper'], title='Electron Tubes', sub='A little bit of brains',
     desc=['&eElectron Tubes&r are made from polished rose quartz and an iron sheet. They go into almost every brass machine, so make plenty.'],
     tasks=[item('create:electron_tube', 8)], rewards=[r_item('create:polished_rose_quartz', 4)])
ch.q('precision', 8, 0, deps=['deployer'], shape='hexagon', title='Sequenced Assembly', sub='Step by step',
     desc=['Some items are built in &esteps&r: the part travels along a belt past deployers, presses, spouts or saws, often looping several times. The &ePrecision Mechanism&r is the classic one.',
           '',
           'Open its recipe in JEI to see every step, then build a little loop of belts to make it.'],
     tasks=[item('create:precision_mechanism', 4)], rewards=[r_item('create:golden_sheet', 8), r_crate('common')])
ch.q('capstone', 12, 0, deps=['precision', 'arm', 'steam', 'vault'], shape='gear', size=1.75, icon='create:precision_mechanism',
     title='Master Engineer', sub='Brass mastered',
     desc=['You can heat, mix, assemble and sort. Next up: &etrains&r and &eelectricity&r!',
           '',
           'Finishing this unlocks &eCreate: All Aboard&r.'],
     tasks=[check('On to trains!')], rewards=[r_crate('epic'), r_xp(15)])

# ---- heat & steam ----
ch.q('blaze_cake', 2, -1.5, deps=['blaze'], title='Superheated', sub='Cake for your blaze',
     desc=['A &eBlaze Cake&r fed to a Blaze Burner &esuperheats&r it for a while. A few recipes only work with superheat. Fill a blaze cake base with lava using a spout.'],
     tasks=[item('create:blaze_cake')], rewards=[r_item('minecraft:magma_cream', 4)])
ch.q('steam', 4, -1.5, deps=['blaze', 'create:tank'], shape='hexagon', title='Full Steam Ahead', sub='Big power, finally',
     desc=['Build a &eboiler&r: a fluid tank with Blaze Burners underneath, pumped full of water. Attach &eSteam Engines&r to its sides and a shaft to each engine.',
           '',
           'Goggles on the tank show the boiler level. More heat, more water and a bigger tank means more engines. This is the power source for big factories.'],
     tasks=[item('create:steam_engine')], rewards=[r_item('create:steam_engine'), r_crate('common')])
ch.q('whistle', 6, -1.5, deps=['steam'], optional=True, title='Toot Toot', sub='Make some noise',
     desc=['&eSteam Whistles&r on a boiler toot when powered with redstone. Stack them for deeper notes. Purely for joy.'],
     tasks=[item('create:steam_whistle')], rewards=[r_xp(3)])

# ---- automation ----
ch.q('deployer', 6, 1.5, deps=['tube', 'brass_casing'], title='A Helping Hand', sub='Like a player, but tireless',
     desc=['A &eDeployer&r uses whatever item it holds on the block in front of it: placing, clicking, attacking, applying. On a belt it can put things onto items, which is how sequenced assembly works.'],
     tasks=[item('create:deployer')], rewards=[r_xp(3)])
ch.q('crafter', 8, 1.5, deps=['deployer'], title='Mechanical Crafting', sub='Crafting, automated',
     desc=['Place &eMechanical Crafters&r in a grid, connect them with a wrench, and insert ingredients. Some big Create recipes can only be made this way. Check JEI for the layout.'],
     tasks=[item('create:mechanical_crafter', 9)], rewards=[r_item('create:crafting_blueprint', 2)])
ch.q('arm', 10, 1.5, deps=['crafter'], title='Armed and Ready', sub='Pick up, put down',
     desc=['The &eMechanical Arm&r moves items between blocks. Before placing it, hold it and right-click its inputs (blue) and outputs (orange) to set them. Brilliant for feeding machines.'],
     tasks=[item('create:mechanical_arm')], rewards=[r_crate('common')])

# ---- brass logistics ----
ch.q('brass_funnel', 6, 3, deps=['tube'], title='Smart Sorting', sub='Filters everywhere',
     desc=['&eBrass Funnels&r and &eBrass Tunnels&r can be given a &efilter&r: hold an item and right-click the filter slot. Tunnels have modes like round-robin and split.'],
     tasks=[item('create:brass_funnel', 2), item('create:brass_tunnel', 2), item('create:filter')], rewards=[r_xp(3)])
ch.q('smart_chute', 8, 3, deps=['brass_funnel'], title='Smart Chute', sub='Only what you want',
     desc=['A &eSmart Chute&r is a chute with a filter: only matching items drop through. Pair it with a &eSmart Fluid Pipe&r for fluids.'],
     tasks=[item('create:smart_chute')], rewards=[r_xp(2)])
ch.q('vault', 10, 3, deps=['smart_chute'], title='The Vault', sub='So much space',
     desc=['&eItem Vaults&r join into huge storage blocks. Funnels can push and pull from them like a chest. A neat way to buffer a factory.'],
     tasks=[item('create:item_vault', 4)], rewards=[r_item('create:item_vault', 2)])

# ---- package logistics (Create 6) ----
ch.q('packager', 6, 4.5, deps=['brass_funnel'], title='Special Delivery', sub='Boxed up',
     desc=['Create 6 adds &epackages&r. A &ePackager&r boxes up items from the inventory next to it into a package. Packages can carry an address, so they end up exactly where they should. Its Ponder scene explains the details.'],
     tasks=[item('create:packager')], rewards=[r_item('create:cardboard', 8)])
ch.q('frogport', 8, 4.5, deps=['packager'], title='Ribbit Express', sub='The frog will take it',
     desc=['A &ePackage Frogport&r sends and catches packages along a &eChain Conveyor&r. Hook it up to a packager and watch the frog work.'],
     tasks=[item('create:package_frogport')], rewards=[r_xp(3)])
ch.q('chain', 10, 4.5, deps=['frogport'], title='Chain Reaction', sub='Highways for packages',
     desc=['&eChain Conveyors&r link up with chains to carry packages across your base, even across big gaps.'],
     tasks=[item('create:chain_conveyor', 2)], rewards=[r_item('minecraft:chain', 16)])
ch.q('stock', 12, 4.5, deps=['chain'], title='Stock Check', sub='Your whole base at a glance',
     desc=['&eStock Links&r connect packagers into one network. A &eStock Ticker&r shows everything in it and lets you order items: they get packaged and delivered to you.'],
     tasks=[item('create:stock_link'), item('create:stock_ticker')], rewards=[r_crate('common')])
ch.q('requester', 14, 4.5, deps=['stock'], optional=True, title='Automatic Orders', sub='Factories that ask for things',
     desc=['A &eRedstone Requester&r orders a set list of items when powered. The &eFactory Gauge&r goes further: tell it what to make and it requests ingredients for you.'],
     tasks=[item('create:redstone_requester'), item('create:factory_gauge')], rewards=[r_xp(10)])

# ---- redstone & control ----
ch.q('link', 6, -3, deps=['brass_casing'], title='Wireless Redstone', sub='No wires needed',
     desc=['&eRedstone Links&r send signals without wires. Put the same two items in the frequency slots of a sender and a receiver to pair them.'],
     tasks=[item('create:redstone_link', 2)], rewards=[r_item('minecraft:redstone', 16)])
ch.q('speed_controller', 8, -3, deps=['link'], title='Fine Tuning', sub='Exact RPM',
     desc=['The &eRotational Speed Controller&r sets the exact speed of the cog on top of it. Scroll on it to change the number.'],
     tasks=[item('create:rotation_speed_controller')], rewards=[r_xp(3)])
ch.q('seq_gearshift', 10, -3, deps=['speed_controller'], title='Programmed Motion', sub='Turn 90 degrees, wait, turn back',
     desc=['The &eSequenced Gearshift&r runs a list of steps (turn by an angle, wait, move a piston a set distance) each time it gets a redstone pulse.'],
     tasks=[item('create:sequenced_gearshift')], rewards=[r_xp(3)])
ch.q('display', 12, -3, deps=['seq_gearshift'], title='Information Age', sub='Show me the numbers',
     desc=['A &eDisplay Link&r reads info from one block (tank levels, item counts, train times) and shows it on a &eDisplay Board&r, nixie tubes or a sign.'],
     tasks=[item('create:display_link'), item('create:display_board', 4)], rewards=[r_item('create:nixie_tube', 4)])

# ---- advanced contraptions ----
ch.q('elevator', 4, -4.5, deps=['brass_casing'], title='Going Up', sub='Elevators!',
     desc=['An &eElevator Pulley&r with &eElevator Contacts&r on each floor makes a real elevator. Call it from any floor and ride in style.'],
     tasks=[item('create:elevator_pulley'), item('create:elevator_contact', 2)], rewards=[r_xp(5)])
ch.q('clockwork', 6, -4.5, deps=['elevator'], optional=True, title='Tick Tock', sub='Build a giant clock',
     desc=['The &eClockwork Bearing&r turns attached blocks like the hands of a clock, matching the in-game time.'],
     tasks=[item('create:clockwork_bearing')], rewards=[r_item('create:cuckoo_clock')])
ch.q('controls', 8, -4.5, deps=['elevator'], title='Remote Control', sub='Drive it yourself',
     desc=['&eContraption Controls&r turn the tools on a moving contraption on and off. A &eLinked Controller&r is a handheld remote that sends redstone link signals from your buttons.'],
     tasks=[item('create:contraption_controls'), item('create:linked_controller')], rewards=[r_xp(5)])
ch.q('roller', 10, -4.5, deps=['controls'], title='Paving the Way', sub='Roads, automatically',
     desc=['A &eMechanical Roller&r on a moving contraption flattens and paves the ground beneath it. Put one on a train to lay a road as you go.'],
     tasks=[item('create:mechanical_roller')], rewards=[r_item('minecraft:stone_bricks', 32)])

# ---- addons ----
ch.q('slicer', 2, -6, deps=['brass'], icon='sliceanddice:slicer', title='Slice & Dice', sub='Automatic chopping',
     desc=['The &eSlicer&r from Slice & Dice holds a knife and cuts items on a depot or belt below it: the Farmer\'s Delight cutting board, automated.'],
     tasks=[item('sliceanddice:slicer')], rewards=[r_item('farmersdelight:iron_knife')])
ch.q('sprinkler', 4, -6, deps=['slicer'], title='Garden Hose', sub='Grow, grow, grow',
     desc=['The &eSprinkler&r sprays the fluid piped into it over the area below. Water hydrates farmland, and other fluids have their own effects. Check JEI.'],
     tasks=[item('sliceanddice:sprinkler')], rewards=[r_item('minecraft:bone_meal', 16)])
ch.q('brass_sifter', 6, -6, deps=['brass', 'create:sifter'], optional=True, icon='createsifter:brass_sifter',
     title='Brass Sifter', sub='Sift faster, find more',
     desc=['The &eBrass Sifter&r takes the stronger meshes and processes much faster than the basic sifter. Feed it with a funnel and let it run.'],
     tasks=[item('createsifter:brass_sifter'), item('createsifter:brass_mesh')], rewards=[r_crate('common')])

# ---- tools ----
ch.q('backtank', 2, 6, deps=['brass'], title='Deep Breath', sub='Diving gear',
     desc=['A &eCopper Backtank&r fills with air when placed on a spinning shaft. Wear it with a &eDiving Helmet&r to breathe underwater, and add &eDiving Boots&r to walk on the sea floor.'],
     tasks=[item('create:copper_backtank'), item('create:copper_diving_helmet'), item('create:copper_diving_boots')], rewards=[r_xp(5)])
ch.q('extendo', 4, 6, deps=['backtank', 'precision'], title='Long Arm of the Law', sub='Reach for it',
     desc=['The &eExtendo Grip&r lets you reach blocks much farther away. With a backtank on, it uses air instead of durability.'],
     tasks=[item('create:extendo_grip')], rewards=[r_xp(5)])
ch.q('potato', 6, 6, deps=['backtank', 'precision'], title='Spud Gun', sub='Potatoes at high velocity',
     desc=['The &ePotato Cannon&r fires almost anything in your inventory, powered by air from your backtank. Different ammo does different things. Watermelon is a classic.'],
     tasks=[item('create:potato_cannon')], rewards=[r_item('minecraft:potato', 32)])
ch.q('symmetry', 8, 6, deps=['precision'], optional=True, title='Perfectly Balanced', sub='Mirror, mirror',
     desc=['The &eWand of Symmetry&r mirrors every block you place across a plane you set. Great for castles and statues.'],
     tasks=[item('create:wand_of_symmetry')], rewards=[r_xp(5)])

# ---- schematics ----
ch.q('schem_table', 2, 7.5, deps=['brass'], title='Blueprints', sub='Save a build',
     desc=['Use a &eSchematic and Quill&r to select an area and save it. At a &eSchematic Table&r you can load saved schematics, including ones from the internet placed in your schematics folder.'],
     tasks=[item('create:schematic_and_quill'), item('create:schematic_table')], rewards=[r_item('create:empty_schematic', 4)])
ch.q('cannon', 4, 7.5, deps=['schem_table'], title='Printing Press', sub='Build it for me',
     desc=['The &eSchematicannon&r reads a schematic and builds it block by block, using gunpowder and blocks from a chest beside it.'],
     tasks=[item('create:schematicannon')], rewards=[r_item('minecraft:gunpowder', 32), r_crate('rare')])
