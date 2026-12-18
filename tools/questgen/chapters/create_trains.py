from qlib import *
import qlib

ch = Chapter('create_trains', 'Create: All Aboard!', qlib.G['create'], 2, 'create:track_station',
             subtitle='Trains, rails, boats and barges')
ch.autofocus = 'root'

# ---- Create trains ----
ch.q('root', 0, 0, deps=['create_brass:capstone'], shape='gear', size=2.0, icon='create:track',
     title='All Aboard!', sub='Lay some track',
     desc=['Create &etrains&r run on special track. Place it by clicking one spot, then another: it curves and slopes smoothly between them. Hold &eCtrl&r while placing to see options.',
           '', 'Hold &eW&r over the track for its Ponder scene.'],
     tasks=[item('create:track', 32)], rewards=[r_item('create:track', 32), r_xp(5)])
ch.q('casing', 2, -1.5, deps=['root'], title='Bogeys', sub='Wheels for your train',
     desc=['Right-click a piece of track with &eTrain Casing&r to place a &ebogey&r (a set of wheels). Right-click again to change its size. Every train needs at least one.'],
     tasks=[item('create:railway_casing', 4)], rewards=[r_item('create:railway_casing', 4)])
ch.q('station', 2, 0, deps=['root'], title='Station Master', sub='Every train needs a home',
     desc=['A &eTrain Station&r placed beside the track is where trains are built and where they stop. Give it a name: schedules use station names.'],
     tasks=[item('create:track_station')], rewards=[r_xp(3)])
ch.q('controls', 4, 0, deps=['station', 'casing'], title='In the Driver\'s Seat', sub='Train controls',
     desc=['&eTrain Controls&r let you drive. Build your train on the track at the station: bogeys, some blocks glued on top, controls facing forward and a seat. Then press &eAssemble&r in the station screen.'],
     tasks=[item('create:controls')], rewards=[r_xp(3)])
ch.q('first_train', 6, 0, deps=['controls'], shape='hexagon', icon='create:controls', title='Choo Choo!', sub='Your very first train',
     desc=['Assemble a train and drive it somewhere! Sit in the seat and use your movement keys. Press &eDisassemble&r back at a station to turn it into blocks again for changes.'],
     tasks=[check('I built a train!')], rewards=[r_crate('common'), r_xp(5)])
ch.q('schedule', 8, 0, deps=['first_train'], title='Right On Time', sub='Trains that drive themselves',
     desc=['Write a &eSchedule&r with a list of stations and wait conditions, then right-click a train\'s seated driver (any mob in the seat works) with it. The train now runs the route by itself, forever.'],
     tasks=[item('create:schedule')], rewards=[r_xp(5)])
ch.q('signal', 4, 1.5, deps=['station'], title='Signal Box', sub='Avoid crashes',
     desc=['&eTrain Signals&r split track into sections. Trains wait at a red signal if the next section is busy. Essential once two trains share a line.'],
     tasks=[item('create:track_signal', 4)], rewards=[r_xp(3)])
ch.q('observer', 6, 1.5, deps=['signal'], title='Trainspotting', sub='Redstone from trains',
     desc=['A &eTrain Observer&r gives off a redstone signal when a train passes over the marked track. Use it to open doors, ring bells or start machines.'],
     tasks=[item('create:track_observer')], rewards=[r_xp(3)])
ch.q('cargo', 8, 1.5, deps=['first_train', 'create_brass:vault'], title='Freight Train', sub='Move things, not just people',
     desc=['Put chests, vaults or tanks on a train, and use &ePortable Storage Interfaces&r (and the fluid version) on the train and at the station to load and unload while it waits.'],
     tasks=[item('create:portable_storage_interface', 2)], rewards=[r_crate('common')])
ch.q('capstone', 16, 0, deps=['schedule', 'cargo', 'gauges'], shape='gear', size=1.75, icon='create:track_station',
     title='Railway Tycoon', sub='Rails mastered',
     desc=['Automated trains with cargo, signals and schedules. You run a real railway now!',
           '', 'That is the end of the line for this chapter. &eCreate: Power & Industry&r opened as soon as you laid your first track.'],
     tasks=[check('Tickets, please!')], rewards=[r_crate('epic'), r_xp(15)])

# ---- Steam 'n' Rails ----
ch.q('gauges', 10, 0, deps=['first_train'], icon='railways:track_oak_wide', title='Mind the Gap', sub='Wide, narrow and mono',
     desc=['&eSteam \'n\' Rails&r adds tracks in every wood type plus &enarrow&r and &ewide&r gauge versions, and monorail. Each gauge needs matching bogeys.'],
     tasks=[item('railways:track_oak_wide', 8), item('railways:track_oak_narrow', 8)], rewards=[r_item('railways:track_monorail', 16)])
ch.q('switch', 10, 1.5, deps=['gauges'], title='Switch It Up', sub='Junctions with style',
     desc=['&eTrack Switches&r go where tracks split. Trains with a schedule flip them automatically, or you can control them with redstone.'],
     tasks=[item('railways:track_switch_andesite')], rewards=[r_xp(3)])
ch.q('coupler', 10, -1.5, deps=['gauges'], title='Coupling Up', sub='Join trains on the fly',
     desc=['The &eTrack Coupler&r joins and splits trains automatically as they pass. Build a yard that sorts wagons!'],
     tasks=[item('railways:track_coupler')], rewards=[r_xp(5)])
ch.q('semaphore', 12, 1.5, deps=['switch'], optional=True, title='Old School', sub='Semaphore signals',
     desc=['&eSemaphores&r sit on a pole above a train signal and wave their arms to show red or green. Very charming.'],
     tasks=[item('railways:semaphore')], rewards=[r_xp(3)])
ch.q('locometal', 12, 0, deps=['gauges'], title='Dress the Locomotive', sub='Steam train chic',
     desc=['&eLocometal&r blocks, boilers and &esmokestacks&r make your train look the part. Smokestacks puff smoke while the train runs.'],
     tasks=[item('railways:riveted_locometal', 16), item('railways:smokestack_woodburner')], rewards=[r_item('railways:riveted_locometal', 16)])
ch.q('paint', 14, 0, deps=['locometal'], optional=True, title='A Lick of Paint', sub='Any colour you like',
     desc=['The &ePaint Brush&r recolours locometal. Dip it in a paint pitcher (or dye) and get painting.'],
     tasks=[item('railways:paint_brush')], rewards=[r_xp(3)])
ch.q('handcar', 12, -1.5, deps=['coupler'], title='Pump Pump Pump', sub='The handcar',
     desc=['The &eHandcar&r is a tiny one-person train you power yourself. Great for exploring a rail line before your first real train.'],
     tasks=[item('railways:handcar')], rewards=[r_xp(5)])
ch.q('buffer', 14, -1.5, deps=['handcar'], optional=True, title='End of the Line', sub='Buffers and couplers',
     desc=['&eBuffers&r mark the end of a track. Headstocks and couplers make the ends of your wagons look properly built.'],
     tasks=[item('railways:buffer'), item('railways:wooden_headstock_buffer')], rewards=[r_xp(3)])

# ---- Bells & Whistles ----
ch.q('pilot', 8, 3, deps=['first_train'], icon='bellsandwhistles:brass_pilot', title='Bells & Whistles', sub='Train details',
     desc=['&eBells & Whistles&r adds train details. A &ePilot&r (cowcatcher) on the front of your locomotive is a classic.'],
     tasks=[item('bellsandwhistles:brass_pilot')], rewards=[r_xp(3)])
ch.q('headlight', 10, 3, deps=['pilot'], title='Lights Ahead', sub='See where you\'re going',
     desc=['Put &eHeadlights&r on the front of your train for those night-time runs.'],
     tasks=[item('bellsandwhistles:headlight', 2)], rewards=[r_xp(3)])
ch.q('platform', 12, 3, deps=['headlight'], title='Mind the Step', sub='Proper stations',
     desc=['&eStation Platforms&r, &eDoor Steps&r and &eGrab Rails&r turn a bare stop into a real station.'],
     tasks=[item('bellsandwhistles:station_platform', 8), item('bellsandwhistles:brass_door_step', 2)], rewards=[r_item('bellsandwhistles:station_platform', 8)])
ch.q('metro', 14, 3, deps=['platform'], optional=True, title='Metro Style', sub='Sleek city trains',
     desc=['&eMetro Casing&r, panels and windows give you a modern subway look.'],
     tasks=[item('bellsandwhistles:metro_casing', 8), item('bellsandwhistles:metro_window', 4)], rewards=[r_xp(5)])

# ---- Little Logistics ----
ch.q('ll_hub', 0, -3, deps=['root'], icon='littlelogistics:tug', shape='hexagon', title='Little Logistics', sub='Boats and little trains',
     desc=['&eLittle Logistics&r adds tugboats that pull barges along rivers and seas, and small locomotives that pull cars on vanilla rails. Both run on routes and stop at docks to load and unload.'],
     tasks=[check('Show me!')], rewards=[r_xp(2)])
ch.q('tug', 2, -3, deps=['ll_hub'], title='Tugboat', sub='Toot toot',
     desc=['The &eSteam Tug&r burns fuel and pulls a line of barges. Hook barges on with the &eConductor\'s Wrench&r.'],
     tasks=[item('littlelogistics:tug'), item('littlelogistics:conductors_wrench')], rewards=[r_item('minecraft:coal', 16)])
ch.q('barge', 4, -3, deps=['tug'], title='Barge In', sub='Floating cargo',
     desc=['&eBarges&r carry items, fluids or passengers. Chain a few behind your tug.'],
     tasks=[item('littlelogistics:barge', 2)], rewards=[r_xp(3)])
ch.q('route', 6, -3, deps=['barge'], title='Chart a Course', sub='Automatic shipping',
     desc=['Use a &eTug Route&r to mark waypoints, then give it to the tug. Place &eTug Docks&r and &eBarge Docks&r where it should stop to load and unload with hoppers.'],
     tasks=[item('littlelogistics:tug_route'), item('littlelogistics:tug_dock'), item('littlelogistics:barge_dock')], rewards=[r_crate('common')])
ch.q('fishing', 8, -3, deps=['route'], optional=True, title='Gone Fishing', sub='Automatic catch',
     desc=['A &eFishing Barge&r catches fish while it is pulled along. Send it out on a long route and come back to a full hold.'],
     tasks=[item('littlelogistics:fishing_barge')], rewards=[r_item('minecraft:cooked_cod', 8)])
ch.q('loco', 2, -4.5, deps=['ll_hub'], title='Little Engine That Could', sub='Tiny trains',
     desc=['The &eSteam Locomotive&r pulls cars like &eChest Cars&r along vanilla rails. Link cars with the Conductor\'s Wrench.'],
     tasks=[item('littlelogistics:steam_locomotive'), item('littlelogistics:chest_car')], rewards=[r_item('minecraft:rail', 32)])
ch.q('loco_route', 4, -4.5, deps=['loco'], title='Rail Routes', sub='Stop here, then there',
     desc=['&eLocomotive Dock Rails&r and &eCar Dock Rails&r make your little train stop and load or unload. Set its path with &eLocomotive Routes&r and switch rails.'],
     tasks=[item('littlelogistics:locomotive_dock_rail'), item('littlelogistics:car_dock_rail', 2)], rewards=[r_xp(5)])
ch.q('energy_loco', 6, -4.5, deps=['loco_route'], optional=True, title='Going Electric', sub='No more coal',
     desc=['The &eEnergy Locomotive&r and &eEnergy Tug&r run on power instead of fuel. Charge them at a &eVessel Charger&r.'],
     tasks=[item('littlelogistics:energy_locomotive'), item('littlelogistics:vessel_charger')], rewards=[r_xp(10)])
