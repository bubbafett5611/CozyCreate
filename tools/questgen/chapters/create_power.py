from qlib import *
import qlib

ch = Chapter('create_power', 'Create: Power & Industry', qlib.G['create'], 3, 'createaddition:electric_motor',
             subtitle='Electricity, experience and gadgets')
ch.autofocus = 'root'

ch.q('root', 0, 0, deps=['create_trains:root'], shape='gear', size=2.0, icon='createaddition:alternator',
     title='Power & Industry', sub='Beyond the cog',
     desc=['Several Create addons live here:',
           '&e- Crafts & Additions&r and &eNew Age&r turn rotation into electricity (FE) and back.',
           '&e- Enchantment Industry&r automates experience and enchanting.',
           '&e- Stuff \'N Additions&r adds jetpacks, exoskeletons and drones.',
           '',
           'Pick any branch you like.'],
     tasks=[check('Power me up')], rewards=[r_xp(5)])
ch.q('capstone', 14, 0, deps=['motor', 'adv_motor', 'enchanter', 'brass_jetpack'], shape='gear', size=1.75,
     icon='create_new_age:reinforced_motor', title='Industrialist', sub='Power in every form',
     desc=['Electricity, enchanting machines and flying gadgets. Your factory is a proper industrial powerhouse now.'],
     tasks=[check('Look upon my works!')], rewards=[r_crate('epic'), r_xp(15)])

# ---- Crafts & Additions ----
ch.q('rolling', 2, -1.5, deps=['root'], icon='createaddition:rolling_mill', title='Rolling, Rolling, Rolling', sub='Rods and wires',
     desc=['The &eRolling Mill&r from &eCreate Crafts & Additions&r squeezes ingots into rods and sheets into &ewires&r. You will need wire for everything electric.'],
     tasks=[item('createaddition:rolling_mill'), item('createaddition:copper_wire', 8)], rewards=[r_item('minecraft:copper_ingot', 16)])
ch.q('alternator', 4, -1.5, deps=['rolling'], shape='hexagon', title='Spin to Win', sub='Rotation becomes power',
     desc=['An &eAlternator&r turns rotation into &eForge Energy&r (FE), the power most tech mods use. It needs at least &e32 RPM&r, and spins out more power the faster it goes.'],
     tasks=[item('createaddition:alternator')], rewards=[r_crate('common')])
ch.q('connector', 6, -1.5, deps=['alternator'], title='Wired Up', sub='Power lines',
     desc=['Put &eConnectors&r on blocks that hold or use power, then click one with a &eSpool&r of wire and then the other to string a cable. Large connectors carry more.'],
     tasks=[item('createaddition:connector', 4), item('createaddition:copper_spool')], rewards=[r_item('createaddition:copper_spool')])
ch.q('accumulator', 8, -1.5, deps=['connector'], title='Battery Pack', sub='Store it for later',
     desc=['&eModular Accumulators&r store energy and join together into bigger batteries. Keep one between your generators and machines.'],
     tasks=[item('createaddition:modular_accumulator', 2)], rewards=[r_xp(5)])
ch.q('motor', 10, -1.5, deps=['accumulator'], shape='hexagon', title='Electric Motor', sub='Power becomes rotation',
     desc=['The &eElectric Motor&r runs on FE and makes rotation. Scroll on its back panel to set the RPM: faster uses more power. Now power can travel by wire to a far-off machine and spin it there.'],
     tasks=[item('createaddition:electric_motor')], rewards=[r_crate('common')])
ch.q('tesla', 12, -1.5, deps=['motor'], title='It\'s Electric!', sub='Tesla coil',
     desc=['A &eTesla Coil&r charges items below it. Give it a redstone signal and it also zaps nearby mobs (and players!).'],
     tasks=[item('createaddition:tesla_coil')], rewards=[r_xp(5)])
ch.q('electrum', 4, -3, deps=['rolling'], title='Electrum', sub='Shiny conductor',
     desc=['&eElectrum&r is a gold alloy used for better wires and parts. Check JEI for how to mix it.'],
     tasks=[item('createaddition:electrum_ingot', 4)], rewards=[r_item('minecraft:gold_ingot', 4)])
ch.q('biofuel', 6, -3, deps=['rolling'], title='Green Fuel', sub='Farm your fuel',
     desc=['Turn crops into &eSeed Oil&r, &eBioethanol&r and &eBiomass Pellets&r (JEI shows how). Give a Blaze Burner a &eStraw&r and it can drink liquid fuel by the bucket or from a pipe.'],
     tasks=[item('createaddition:straw'), item('createaddition:bioethanol_bucket'), item('createaddition:biomass_pellet', 8)], rewards=[r_item('createaddition:biomass_pellet', 16)])
ch.q('grit', 8, -3, deps=['electrum'], optional=True, title='Diamond Grit', sub='Better sandpaper',
     desc=['&eDiamond Grit Sandpaper&r refines materials the regular kind cannot. Put it in a Deployer to automate it.'],
     tasks=[item('createaddition:diamond_grit_sandpaper')], rewards=[r_xp(5)])

# ---- New Age ----
ch.q('coil', 2, 1.5, deps=['root'], icon='create_new_age:generator_coil', title='Magnetic Personality', sub='Generators, New Age style',
     desc=['&eCreate: New Age&r makes power with &eGenerator Coils&r: spin them while surrounded by &emagnets&r and collect the power with &eCarbon Brushes&r.',
           '',
           'Stronger magnets turn more of the rotation into power, but the coil also gets heavier to spin. Coils make power, not rotation.'],
     tasks=[item('create_new_age:generator_coil'), item('create_new_age:carbon_brushes'), item('create_new_age:redstone_magnet', 4)], rewards=[r_crate('common')])
ch.q('magnets', 2, 3, deps=['coil'], title='Stronger Magnets', sub='More efficiency',
     desc=['&eLayered Magnets&r (and later &eFluxuated Magnetite&r and &eNetherite Magnets&r) push your generator\'s efficiency higher.'],
     tasks=[item('create_new_age:layered_magnet', 4)], rewards=[r_xp(5)])
ch.q('na_wire', 4, 1.5, deps=['coil'], title='New Age Wiring', sub='Connect it all',
     desc=['&eElectrical Connectors&r and &eCopper Wire&r move New Age power. Connectors can be set to &epull&r with a wrench, for mods that do not push power on their own.'],
     tasks=[item('create_new_age:electrical_connector', 4), item('create_new_age:copper_wire', 8)], rewards=[r_xp(3)])
ch.q('na_motor', 6, 1.5, deps=['na_wire'], title='Basic Motor', sub='Electric spin',
     desc=['The &eBasic Motor&r turns electricity back into rotation. Change its speed with a wrench; its stress capacity stays the same. Redstone turns it off (or on, if you flip its mode).'],
     tasks=[item('create_new_age:basic_motor')], rewards=[r_xp(5)])
ch.q('motor_ext', 8, 1.5, deps=['na_motor'], title='Motor Extensions', sub='Overstressed no more',
     desc=['A &eMotor Extension&r behind a motor multiplies its stress capacity. It also uses more power, so make sure your generators keep up.'],
     tasks=[item('create_new_age:basic_motor_extension')], rewards=[r_xp(5)])
ch.q('adv_motor', 10, 1.5, deps=['motor_ext', 'overcharged'], shape='hexagon', title='Advanced Motor', sub='More torque',
     desc=['The &eAdvanced Motor&r and its extension do the same job with far more capacity. Overcharged parts go into it.'],
     tasks=[item('create_new_age:advanced_motor')], rewards=[r_crate('rare')])
ch.q('reinforced', 12, 1.5, deps=['adv_motor'], optional=True, title='Reinforced Motor', sub='The big one',
     desc=['The &eReinforced Motor&r is the top tier. Enough said.'],
     tasks=[item('create_new_age:reinforced_motor')], rewards=[r_xp(15)])
ch.q('energiser', 4, 3, deps=['na_wire'], title='Energize!', sub='Charging up materials',
     desc=['An &eEnergiser&r with power and rotation charges items on a depot or belt beneath it. That is how you make &eovercharged&r metals.'],
     tasks=[item('create_new_age:basic_energiser')], rewards=[r_xp(5)])
ch.q('overcharged', 6, 3, deps=['energiser'], title='Overcharged', sub='Zap',
     desc=['Charge iron and gold into &eOvercharged Iron&r and &eOvercharged Gold&r. They go into advanced motors and better wire.'],
     tasks=[item('create_new_age:overcharged_iron', 4), item('create_new_age:overcharged_gold', 4)], rewards=[r_xp(5)])
ch.q('overcharged_diamond', 8, 3, deps=['overcharged'], optional=True, title='Lightning in a Gem', sub='Overcharged diamond',
     desc=['A diamond can take a charge too. &eOvercharged Diamond&r is used in the best New Age gear.'],
     tasks=[item('create_new_age:overcharged_diamond')], rewards=[r_item('minecraft:diamond', 2)])
ch.q('heat', 4, 4.5, deps=['coil'], icon='create_new_age:basic_solar_heating_plate', title='Feel the Heat', sub='Solar heating',
     desc=['New Age also has a &eheat&r system. &eSolar Heating Plates&r collect heat in daylight, and &eHeat Pipes&r spread it around. Careful: a block that overheats turns into lava!'],
     tasks=[item('create_new_age:basic_solar_heating_plate'), item('create_new_age:heat_pipe', 4)], rewards=[r_xp(3)])
ch.q('stirling', 6, 4.5, deps=['heat'], title='Stirling Engine', sub='Heat becomes rotation',
     desc=['A &eStirling Engine&r on top of a heat source starts turning slowly. More heat makes it spin faster.'],
     tasks=[item('create_new_age:stirling_engine')], rewards=[r_xp(5)])
ch.q('heater', 8, 4.5, deps=['stirling'], title='Boiler Heater', sub='Steam without coal',
     desc=['The &eBoiler Heater&r works like a blaze burner under a boiler but runs on heat instead of fuel. A &eHeat Pump&r pushes heat along a pipe.'],
     tasks=[item('create_new_age:heater'), item('create_new_age:heat_pump')], rewards=[r_crate('common')])
ch.q('thorium', 10, 3, deps=['overcharged'], optional=True, title='Glowing Rocks', sub='Thorium',
     desc=['&eThorium&r ore hides underground. It is the fuel for a nuclear reactor. Handle with care.'],
     tasks=[item('create_new_age:thorium', 8)], rewards=[r_xp(5)])
ch.q('reactor', 12, 4.5, deps=['thorium', 'heater'], optional=True, shape='hexagon', title='Going Nuclear', sub='Lots and lots of heat',
     desc=['A reactor needs &eReactor Rods&r, a &eFuel Acceptor&r and a &eHeat Vent&r to collect the heat. It gives off radiation: wear leather armor or fully enclose it in Reactor Casing and Glass.',
           '',
           'Something must use the heat, or it will melt down. Read the Ponder scene first!'],
     tasks=[item('create_new_age:reactor_rod'), item('create_new_age:reactor_fuel_acceptor'), item('create_new_age:reactor_heat_vent'), item('create_new_age:reactor_casing', 16)],
     rewards=[r_crate('epic')])

# ---- Enchantment Industry ----
ch.q('grindstone', 2, -4.5, deps=['root'], icon='create_enchantment_industry:mechanical_grindstone', title='Liquid Experience', sub='XP you can pipe',
     desc=['&eCreate: Enchantment Industry&r turns experience into a fluid. A &eMechanical Grindstone&r strips enchantments off items as liquid XP, and a &eGrindstone Drain&r collects it.'],
     tasks=[item('create_enchantment_industry:mechanical_grindstone'), item('create_enchantment_industry:grindstone_drain')], rewards=[r_item('minecraft:experience_bottle', 8)])
ch.q('hatch', 4, -4.5, deps=['grindstone'], title='XP Bank', sub='Deposit and withdraw',
     desc=['The &eExperience Hatch&r lets you store your own levels as liquid XP and take them back out later.'],
     tasks=[item('create_enchantment_industry:experience_hatch')], rewards=[r_xp(5)])
ch.q('enchanter', 6, -4.5, deps=['hatch'], shape='hexagon', title='Blaze Enchantry', sub='Blazes can do more than boil water',
     desc=['The &eBlaze Enchanter&r uses liquid XP to enchant items passing beneath it. Use it directly, or give it an &eEnchanting Template&r to get exactly the enchantments you want.'],
     tasks=[item('create_enchantment_industry:blaze_enchanter')], rewards=[r_crate('rare')])
ch.q('forger', 8, -4.5, deps=['enchanter'], title='Blaze Forger', sub='Merge, extract, apply',
     desc=['The &eBlaze Forger&r merges two of the same item, strips enchantments off, or applies an Enchanting Template.'],
     tasks=[item('create_enchantment_industry:blaze_forger')], rewards=[r_xp(10)])
ch.q('printer', 10, -4.5, deps=['enchanter'], title='Hot Off the Press', sub='Copies, names and labels',
     desc=['The &ePrinter&r copies enchanted and written books, renames items, and even changes a package\'s address or pattern.'],
     tasks=[item('create_enchantment_industry:printer')], rewards=[r_item('minecraft:book', 8)])
ch.q('lantern', 12, -4.5, deps=['printer'], optional=True, title='Lumen Nexus', sub='A glowing reward',
     desc=['The &eExperience Lantern&r is a pretty light that runs on experience.'],
     tasks=[item('create_enchantment_industry:experience_lantern')], rewards=[r_xp(5)])

# ---- Stuff 'N Additions ----
ch.q('sa_tools', 2, 6, deps=['root'], icon='create_sa:brass_pickaxe', title='Brass Tools', sub='Stuff \'N Additions',
     desc=['&eCreate Stuff \'N Additions&r adds tools and armor in Create metals, plus some wild gadgets. Start with a shiny brass pickaxe.'],
     tasks=[item('create_sa:brass_pickaxe')], rewards=[r_xp(3)])
ch.q('copper_jetpack', 4, 6, deps=['sa_tools'], title='Rocket Man', sub='Water-powered flight',
     desc=['The &eCopper Jetpack&r flies on high-pressure water. Refill it with a &eFilling Tank&r, or hold it in your offhand and drop water buckets.',
           '', 'Press &eSpace&r in the air to fly; it also helps you swim.'],
     tasks=[item('create_sa:copper_jetpack_chestplate'), item('create_sa:small_filling_tank')], rewards=[r_item('minecraft:water_bucket')])
ch.q('brass_jetpack', 6, 6, deps=['copper_jetpack'], shape='hexagon', title='Steam Powered', sub='Faster and higher',
     desc=['The &eBrass Jetpack&r uses water and fuel together to make steam. Recharge it with a &eFueling Tank&r. A lighter Curios version leaves your chest slot free.'],
     tasks=[item('create_sa:brass_jetpack_chestplate'), item('create_sa:small_fueling_tank')], rewards=[r_crate('rare')])
ch.q('exo', 8, 6, deps=['sa_tools'], title='Exoskeleton', sub='Super strength',
     desc=['&eExoskeletons&r give you Haste (and Strength on the brass one) while slowly burning fuel. Great for long mining trips.'],
     tasks=[item('create_sa:andesite_exoskeleton_chestplate')], rewards=[r_item('minecraft:coal', 16)])
ch.q('flamethrower', 10, 6, deps=['exo'], optional=True, title='Too Hot to Handle', sub='A flamethrower, really',
     desc=['The &eFlamethrower&r sets things on fire and smelts items you drop in its flames, a portable furnace with attitude.'],
     tasks=[item('create_sa:flamethrower')], rewards=[r_xp(5)])
ch.q('drill', 4, 7.5, deps=['sa_tools'], title='Gadgeteer', sub='Drill and picker',
     desc=['The &ePortable Drill&r digs fast, and the &eBlock Picker&r grabs and moves blocks (and, with the right enchantment, creatures).'],
     tasks=[item('create_sa:portable_drill'), item('create_sa:block_picker')], rewards=[r_xp(5)])
ch.q('whisk', 6, 7.5, deps=['drill'], optional=True, title='Grappling Whisk', sub='Whee!',
     desc=['The &eGrapplin\' Whisk&r pulls you towards where it lands. Swing across ravines in style.'],
     tasks=[item('create_sa:grapplin_whisk')], rewards=[r_xp(5)])
ch.q('drone', 8, 7.5, deps=['drill'], title='Drone Buddy', sub='Your own flying helper',
     desc=['A &eBrass Drone&r follows you around when you hold a &eDrone Controller&r. Upgrade it with modules to carry items, mine, or move creatures.'],
     tasks=[item('create_sa:brass_drone_item'), item('create_sa:drone_controller')], rewards=[r_crate('common')])
