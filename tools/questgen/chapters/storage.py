from qlib import *
import qlib

ch = Chapter('storage', 'A Place for Everything', qlib.G['cozy'], 3, 'sophisticatedstorage:iron_chest',
             subtitle='Backpacks, drawers, networks and the bin')
ch.autofocus = 'root'

ch.q('root', 0, 0, deps=['welcome:welcome'], shape='gear', size=2.0, icon='minecraft:chest',
     title='A Place for Everything', sub='...and everything in its place',
     desc=['Hoarding is a cozy tradition. This chapter shows the storage options in the pack, from a humble backpack to a whole storage network.'],
     tasks=[check('Time to tidy up')], rewards=[r_item('minecraft:chest', 4)])
ch.q('capstone', 12, 0, deps=['ssn_request', 'drawer_ctrl', 'dimstorage', 'flux_wireless'], shape='gear', size=1.75,
     icon='storagenetwork:request', title='Master of Storage', sub='Never lose an item again',
     desc=['Backpacks, drawers, networks and cross-dimension chests. Your stuff has never been so organised!'],
     tasks=[check('Everything is in its place')], rewards=[r_crate('epic'), r_xp(15)])

# ---- Sophisticated Backpacks ----
ch.q('backpack', 2, -1.5, deps=['root'], icon='sophisticatedbackpacks:backpack', title='Pack Your Bags', sub='Sophisticated Backpacks',
     desc=['A &eBackpack&r carries extra items. Wear it on your back or place it on the ground. Upgrade it to copper, iron, gold, diamond and netherite for more slots.'],
     tasks=[item('sophisticatedbackpacks:backpack')], rewards=[r_item('minecraft:leather', 8)])
ch.q('bp_upgrade', 4, -1.5, deps=['backpack'], icon='sophisticatedbackpacks:pickup_upgrade', title='Gadget Backpack', sub='Upgrades',
     desc=['Backpack &eupgrades&r add features: &ePickup&r grabs items for you, &eMagnet&r pulls them in, &eFeeding&r feeds you when hungry, &eCrafting&r adds a crafting grid, and many more.'],
     tasks=[tag('sophisticatedbackpacks:upgrade', 2, title='Any 2 backpack upgrades', icon='sophisticatedbackpacks:pickup_upgrade')], rewards=[r_xp(5)])
ch.q('bp_iron', 6, -1.5, deps=['bp_upgrade'], title='Bigger Backpack', sub='Iron tier',
     desc=['Upgrade your backpack to iron in a crafting grid. Everything inside stays put.'],
     tasks=[item('sophisticatedbackpacks:iron_backpack')], rewards=[r_crate('common')])
ch.q('bp_diamond', 8, -1.5, deps=['bp_iron'], optional=True, title='Bag of Holding', sub='Diamond tier',
     desc=['A &eDiamond Backpack&r: loads of slots and upgrade space.'],
     tasks=[item('sophisticatedbackpacks:diamond_backpack')], rewards=[r_crate('rare')])

# ---- Sophisticated Storage ----
ch.q('sstorage', 2, -3, deps=['root'], icon='sophisticatedstorage:chest', title='Sophisticated Storage', sub='Chests and barrels',
     desc=['&eSophisticated Storage&r chests and barrels take the same kind of upgrades as backpacks, and can be upgraded in place with &etier upgrades&r. No need to empty them first!'],
     tasks=[tag('sophisticatedstorage:all_storage', 1, title='Any Sophisticated Storage block', icon='sophisticatedstorage:chest')], rewards=[r_item('minecraft:oak_log', 16)])
ch.q('ss_tier', 4, -3, deps=['sstorage'], icon='sophisticatedstorage:basic_to_iron_tier_upgrade', title='Level Up', sub='Tier upgrades',
     desc=['Use a tier upgrade on a placed chest or barrel to make it bigger, contents and all.'],
     tasks=[item('sophisticatedstorage:basic_to_iron_tier_upgrade')], rewards=[r_xp(5)])
ch.q('ss_ctrl', 6, -3, deps=['ss_tier'], optional=True, icon='sophisticatedstorage:controller', title='Storage Controller', sub='All together now',
     desc=['A &eController&r joins adjacent Sophisticated Storage blocks so you can put items in and take them out from one place.'],
     tasks=[item('sophisticatedstorage:controller')], rewards=[r_xp(5)])

# ---- Functional Storage ----
ch.q('drawer', 2, 1.5, deps=['root'], icon='functionalstorage:oak_1', title='Drawers', sub='Functional Storage',
     desc=['A &eDrawer&r holds a huge stack of one item. Right-click to put items in, left-click to take them out. Double right-click puts in everything of that kind from your inventory.'],
     tasks=[tag('functionalstorage:drawer', 2, title='Any 2 drawers', icon='functionalstorage:oak_1')], rewards=[r_item('minecraft:oak_log', 16)])
ch.q('compacting', 4, 1.5, deps=['drawer'], icon='functionalstorage:compacting_drawer', title='Squish', sub='Compacting drawer',
     desc=['A &eCompacting Drawer&r turns nuggets into ingots into blocks (and back) automatically.'],
     tasks=[item('functionalstorage:compacting_drawer')], rewards=[r_xp(5)])
ch.q('drawer_up', 4, 3, deps=['drawer'], icon='functionalstorage:iron_downgrade', title='Drawer Upgrades', sub='More of everything',
     desc=['Storage upgrades (copper, gold, diamond, netherite) multiply a drawer\'s capacity. A &eVoid Upgrade&r destroys extra items once it is full.'],
     tasks=[item('functionalstorage:copper_upgrade')], rewards=[r_xp(5)])
ch.q('drawer_ctrl', 6, 1.5, deps=['compacting'], shape='hexagon', icon='functionalstorage:storage_controller', title='Drawer Wall', sub='Storage Controller',
     desc=['A &eStorage Controller&r links all the drawers around it (use the &eLinking Tool&r to add more). Insert or pull items from the controller and it sorts them into the right drawer.'],
     tasks=[item('functionalstorage:storage_controller'), item('functionalstorage:linking_tool')], rewards=[r_crate('common')])
ch.q('armory', 8, 1.5, deps=['drawer_ctrl'], optional=True, icon='functionalstorage:armory_cabinet', title='Armory', sub='Tools and armor',
     desc=['The &eArmory Cabinet&r stores loads of unstackable items like tools and armor.'],
     tasks=[item('functionalstorage:armory_cabinet')], rewards=[r_xp(5)])

# ---- Simple Storage Network ----
ch.q('ssn_master', 2, 4.5, deps=['root'], icon='storagenetwork:master', title='Storage Network', sub='Simple Storage Network',
     desc=['&eSimple Storage Network&r links all your chests into one searchable system. Start with the &eMaster&r block and run &eNetwork Cables&r towards your chests.'],
     tasks=[item('storagenetwork:master'), item('storagenetwork:kabel', 16)], rewards=[r_xp(5)])
ch.q('ssn_link', 4, 4.5, deps=['ssn_master'], icon='storagenetwork:storage_kabel', title='Plug It In', sub='Storage links',
     desc=['A &eLink Cable&r placed next to a chest adds that chest to the network. Import and export cables move items automatically.'],
     tasks=[item('storagenetwork:storage_kabel', 4)], rewards=[r_xp(3)])
ch.q('ssn_request', 6, 4.5, deps=['ssn_link'], shape='hexagon', icon='storagenetwork:request', title='One Terminal to Rule Them All', sub='Request Table',
     desc=['The &eRequest Table&r shows every item in the network, with search and a crafting grid. Use a &eRemote&r to reach it from anywhere.'],
     tasks=[item('storagenetwork:request')], rewards=[r_crate('common')])
ch.q('ssn_remote', 8, 4.5, deps=['ssn_request'], optional=True, icon='storagenetwork:inventory_remote', title='Remote Access', sub='Network remote',
     desc=['Bind a &eRemote&r to your network and open it from anywhere.'],
     tasks=[item('storagenetwork:inventory_remote')], rewards=[r_xp(5)])
ch.q('psu', 2, 6, deps=['ssn_master'], optional=True, icon='pocketstorage:psu_1', title='Pocket Storage', sub='Storage in your pocket',
     desc=['A &ePocket Storage Unit&r holds lots of items of many kinds in one inventory slot. It soaks up matching items when you pick them up. Higher tiers hold more.'],
     tasks=[item('pocketstorage:psu_1')], rewards=[r_xp(5)])

# ---- DimStorage (old quest kept) ----
ch.q('dimstorage', 8, -4.5, deps=['ss_tier'], qid='7E96329A68C1DEB0', icon='dimstorage:dimensional_chest',
     title='Dimensional Storage', sub='DimStorage',
     desc=['A &eDimensional Chest&r shares its inventory with every other dimensional chest on the same frequency, even in another dimension. The &eDimensional Tank&r does the same for fluids.',
           '',
           'Your reward, the &eDimensional Tablet&r, opens a linked chest from anywhere.'],
     tasks=[item('dimstorage:dimensional_chest'), item('dimstorage:dimensional_tank')],
     tids={0: '7ACC3AADCC4AFD30', 1: '01691CA491CEA5A3'},
     rewards=[r_item('dimstorage:dimensional_tablet')], rids={0: '576820BFCAD80E65'})

# ---- Flux Networks ----
ch.q('flux_dust', 2, -6, deps=['root'], icon='fluxnetworks:flux_dust', title='Flux Dust', sub='Flux Networks',
     desc=['&eFlux Networks&r moves energy wirelessly, anywhere. It all starts with &eFlux Dust&r. Check JEI to see how it is made.'],
     tasks=[item('fluxnetworks:flux_dust', 8)], rewards=[r_item('minecraft:redstone', 16)])
ch.q('flux_plug', 4, -6, deps=['flux_dust'], icon='fluxnetworks:flux_plug', title='Plug and Point', sub='Energy in, energy out',
     desc=['A &eFlux Plug&r takes energy into a network, and a &eFlux Point&r gives it out. Link both to the same network with the &eFlux Configurator&r or their screens.'],
     tasks=[item('fluxnetworks:flux_plug'), item('fluxnetworks:flux_point')], rewards=[r_xp(5)])
ch.q('flux_wireless', 6, -6, deps=['flux_plug'], shape='hexagon', icon='fluxnetworks:flux_controller', title='Power Anywhere', sub='Flux Controller',
     desc=['A &eFlux Controller&r charges the items in your inventory from the network. Add a &eFlux Storage&r to buffer power.'],
     tasks=[item('fluxnetworks:flux_controller'), item('fluxnetworks:basic_flux_storage')], rewards=[r_crate('rare')])

# ---- Trash ----
ch.q('trash', 0, 3, deps=['root'], icon='trashcans:item_trash_can', title='Take Out the Trash', sub='Trash Cans',
     desc=['Some things just need to go. A &eTrash Can&r destroys items; there are versions for fluids and energy too. Hook one up to the end of a farm for overflow.'],
     tasks=[item('trashcans:item_trash_can')], rewards=[r_xp(2)])
