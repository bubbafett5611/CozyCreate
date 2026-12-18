from qlib import *
import qlib

ch = Chapter('witchcraft', 'Witchcraft & Seeds', qlib.G['magic'], 3, 'hexerei:willow_broom',
             subtitle='Hexerei and Mystical Agriculture')
ch.autofocus = 'root'

ch.q('root', 0, 0, deps=['welcome:welcome'], shape='gear', size=2.0, icon='hexerei:mandrake_flowers',
     title='Witchcraft & Seeds', sub='Two kinds of green magic',
     desc=['Up top: &5Hexerei&r, a cosy witchcraft mod with herbs, cauldrons, candles, crows and flying brooms.',
           '',
           'Down below: &aMystical Agriculture&r, where you grow resources (iron, diamonds, even mob drops) as crops.'],
     tasks=[check('Let\'s get growing')], rewards=[r_xp(2)])

# ================= Hexerei (y <= -1.5) =================
ch.q('herbs', 2, -1.5, deps=['root'], icon='hexerei:belladonna_flowers', title='Herb Garden', sub='Witchy plants',
     desc=['Hexerei\'s herbs (&eMandrake&r, &eBelladonna&r, &eYellow Dock&r and &eMugwort&r) grow wild, especially around swamps. &eSage&r seeds come from breaking grass. Pick flowers off the plants like berries; they grow back.'],
     tasks=[item('hexerei:mandrake_flowers'), item('hexerei:belladonna_flowers'), item('hexerei:yellow_dock_flowers'), item('hexerei:mugwort_flowers')],
     rewards=[r_item('hexerei:sage_seed', 4)])
ch.q('rack', 4, -1.5, deps=['herbs'], icon='hexerei:herb_drying_rack', title='Hang Them to Dry', sub='Drying rack',
     desc=['Right-click herbs onto a &eHerb Drying Rack&r and wait. Dried herbs are used in most Hexerei recipes, and the rack looks lovely in a cottage.'],
     tasks=[item('hexerei:herb_drying_rack'), item('hexerei:dried_mandrake_flowers', 4)], rewards=[r_xp(3)])
ch.q('pestle', 6, -1.5, deps=['rack'], title='Grind It Fine', sub='Pestle and Mortar',
     desc=['Right-click ingredients into the &ePestle and Mortar&r and it grinds automatically once the recipe is complete. Hoppers can feed it.'],
     tasks=[item('hexerei:pestle_and_mortar')], rewards=[r_xp(3)])
ch.q('cauldron', 8, -1.5, deps=['pestle'], shape='hexagon', title='Bubble, Bubble', sub='Mixing Cauldron',
     desc=['The &eMixing Cauldron&r mixes all sorts of witchy recipes. Fill it with a fluid, add the ingredients, and see what bubbles up.'],
     tasks=[item('hexerei:mixing_cauldron')], rewards=[r_crate('common')])
ch.q('candles', 10, -1.5, deps=['cauldron'], icon='hexerei:candle', title='Candle Making', sub='Dip, dip, dip',
     desc=['Make &eTallow&r from animal fat (JEI shows how), fill a Mixing Cauldron with it, and put a &eCandle Dipper&r on top. Give the dipper string to start dipping candles.'],
     tasks=[item('hexerei:tallow_bottle'), item('hexerei:candle', 3)], rewards=[r_xp(5)])
ch.q('sage', 6, -3, deps=['rack'], icon='hexerei:sage_burning_plate', title='Smudging', sub='Keep the monsters away',
     desc=['Put a &eDried Sage Bundle&r on a &eSage Burning Plate&r and light it with flint and steel. While it burns, mobs will not spawn nearby.'],
     tasks=[item('hexerei:sage_burning_plate'), item('hexerei:dried_sage_bundle')], rewards=[r_item('hexerei:sage_seed', 4)])
ch.q('broom', 4, -3, deps=['herbs'], shape='hexagon', title='Fly Me to the Moon', sub='A witch\'s broom',
     desc=['Craft a &eWillow Broom&r: slow, precise and cheap, perfect for building. Place it, hop on and fly! The &eMahogany Broom&r is faster and fireproof, great for exploring.'],
     tasks=[item('hexerei:willow_broom')], rewards=[r_crate('common')])
ch.q('broom_up', 2, -3, deps=['broom'], icon='hexerei:small_satchel', title='Pimp My Broom', sub='Broom attachments',
     desc=['Brooms take attachments: &eSatchels&r add storage, &ebrushes&r change how it flies, and tips let it fly through water or lava for a while. Crouch and right-click a placed broom to open it.'],
     tasks=[item('hexerei:small_satchel')], rewards=[r_xp(5)])
ch.q('mahogany_broom', 2, -4.5, deps=['broom_up'], optional=True, title='Speed Witch', sub='Mahogany Broom',
     desc=['The &eMahogany Broom&r is quick and fire resistant. Good for long trips.'],
     tasks=[item('hexerei:mahogany_broom')], rewards=[r_xp(10)])
ch.q('crow', 8, -3, deps=['cauldron'], icon='hexerei:crow_flute', title='Murder of Crows', sub='A feathered friend',
     desc=['Crows love &eSeed Mixture&r: feed one to befriend it. A &eCrow Flute&r tells your crows to follow, sit, wander or help, and helping crows can gather items, harvest crops or even pickpocket.'],
     tasks=[item('hexerei:seed_mixture'), item('hexerei:crow_flute')], rewards=[r_xp(5)])
ch.q('selenite', 10, -3, deps=['crow'], optional=True, icon='hexerei:selenite_shard', title='Moonstone', sub='Selenite and crystal balls',
     desc=['&eSelenite&r grows in geodes under jungles and swamps (a Hexerei &eDowsing Rod&r helps find those biomes). A &eCrystal Ball&r tells you the time and moon phase.'],
     tasks=[item('hexerei:selenite_shard', 4), item('hexerei:crystal_ball')], rewards=[r_xp(5)])
ch.q('witch_armor', 10, -4.5, deps=['selenite'], optional=True, icon='hexerei:witch_helmet', title='Witchy Wardrobe', sub='The full outfit',
     desc=['A witch\'s most valued outfit. Each piece you wear adds more effects.'],
     tasks=[item('hexerei:witch_helmet'), item('hexerei:witch_chestplate'), item('hexerei:witch_boots')], rewards=[r_crate('rare')])
ch.q('book', 0, -1.5, deps=['root'], icon='hexerei:book_of_shadows', title='Book of Shadows', sub='Your witch\'s guide',
     desc=['The &eBook of Shadows&r is Hexerei\'s guidebook. Set it on an altar to read it in style.'],
     tasks=[item('hexerei:book_of_shadows')], rewards=[r_xp(3)])

# ================= Mystical Agriculture (y >= 1.5) =================
ch.q('inferium', 2, 1.5, deps=['root'], icon='mysticalagriculture:inferium_essence', title='Inferium', sub='Magic in the stone',
     desc=['&eInferium Ore&r is common underground and drops &eInferium Essence&r, the base of everything in Mystical Agriculture.'],
     tasks=[item('mysticalagriculture:inferium_essence', 32)], rewards=[r_item('mysticalagriculture:inferium_essence', 16)])
ch.q('prosperity', 4, 1.5, deps=['inferium'], title='Prosperity', sub='Shiny shards',
     desc=['&eProsperity Ore&r gives &eProsperity Shards&r, used to make seed bases and the Infusion Crystal.'],
     tasks=[item('mysticalagriculture:prosperity_shard', 8)], rewards=[r_xp(3)])
ch.q('crystal', 4, 0, deps=['inferium'], title='Infusion Crystal', sub='Upgrading essence',
     desc=['Four essence of one tier around an &eInfusion Crystal&r crafts one essence of the next tier. The crystal is reusable (the Master version never breaks).'],
     tasks=[item('mysticalagriculture:infusion_crystal')], rewards=[r_xp(3)])
ch.q('seeds', 6, 1.5, deps=['prosperity', 'crystal'], icon='mysticalagriculture:inferium_seeds', title='Inferium Seeds', sub='Grow essence',
     desc=['&eInferium Seeds&r grow more inferium essence. Plant them on farmland; better farmland (made with essence) gives better yields.'],
     tasks=[item('mysticalagriculture:inferium_seeds', 4)], rewards=[r_item('minecraft:bone_meal', 16)])
ch.q('altar', 8, 1.5, deps=['seeds'], shape='hexagon', title='Infusion Altar', sub='Make resource seeds',
     desc=['Build an &eInfusion Altar&r with eight &eInfusion Pedestals&r around it. Put a seed base in the altar and ingredients on the pedestals, then right-click the altar with a &eWand&r to craft resource seeds.'],
     tasks=[item('mysticalagriculture:infusion_altar'), item('mysticalagriculture:infusion_pedestal', 8)], rewards=[r_crate('common')])
ch.q('resource_seed', 10, 1.5, deps=['altar'], icon='mysticalagriculture:coal_seeds', title='Growing Resources', sub='Coal on a stalk',
     desc=['Craft your first &eresource seed&r. Coal is an easy start. Higher-tier seeds need higher-tier essence, and some need a special block (a crux) under the farmland.'],
     tasks=[item('mysticalagriculture:coal_seeds')], rewards=[r_xp(5)])
ch.q('iron_seed', 12, 1.5, deps=['resource_seed', 'tertium'], optional=True, icon='mysticalagriculture:iron_seeds', title='Iron Farm', sub='Literally',
     desc=['&eIron Seeds&r: never mine for iron again.'],
     tasks=[item('mysticalagriculture:iron_seeds')], rewards=[r_crate('common')])
ch.q('prudentium', 4, 3, deps=['crystal'], title='Prudentium', sub='Tier 2',
     desc=['Upgrade inferium into &ePrudentium Essence&r with the Infusion Crystal.'],
     tasks=[item('mysticalagriculture:prudentium_essence', 8)], rewards=[r_xp(5)])
ch.q('tertium', 6, 3, deps=['prudentium'], title='Tertium', sub='Tier 3',
     desc=['&eTertium Essence&r: needed for many common metal seeds.'],
     tasks=[item('mysticalagriculture:tertium_essence', 8)], rewards=[r_xp(5)])
ch.q('imperium', 8, 3, deps=['tertium'], title='Imperium', sub='Tier 4',
     desc=['&eImperium Essence&r unlocks seeds for rarer things like diamonds.'],
     tasks=[item('mysticalagriculture:imperium_essence', 8)], rewards=[r_crate('rare')])
ch.q('supremium', 10, 3, deps=['imperium'], shape='gear', size=1.5, title='Supremium', sub='Tier 5',
     desc=['&eSupremium Essence&r: the top of the regular tiers. Supremium gear is excellent.'],
     tasks=[item('mysticalagriculture:supremium_essence', 8)], rewards=[r_crate('epic'), r_xp(10)])
ch.q('awakened', 12, 3, deps=['supremium'], optional=True, icon='mysticalagriculture:awakening_altar', title='Awakening', sub='Awakened Supremium',
     desc=['The &eAwakening Altar&r, with its pedestals and essence vessels, creates &eAwakened Supremium&r for the very best gear.'],
     tasks=[item('mysticalagriculture:awakening_altar'), item('mysticalagriculture:awakened_supremium_ingot')], rewards=[r_crate('epic')])
ch.q('insanium', 12, 4.5, deps=['supremium'], optional=True, icon='mysticalagradditions:insanium_essence', title='Insanium', sub='Mystical Agradditions',
     desc=['&eMystical Agradditions&r adds a sixth tier, &eInsanium&r, plus seeds for things like nether stars and dragon eggs (each with its own crux).'],
     tasks=[item('mysticalagradditions:insanium_essence', 4)], rewards=[r_crate('epic')])
ch.q('watering', 2, 3, deps=['inferium'], icon='mysticalagriculture:watering_can', title='Gardening Tools', sub='Watering can and accelerators',
     desc=['A &eWatering Can&r speeds up crops while you hold right-click. &eGrowth Accelerators&r under farmland make plants above them grow faster, forever.'],
     tasks=[item('mysticalagriculture:watering_can'), item('mysticalagriculture:inferium_growth_accelerator')], rewards=[r_xp(5)])
ch.q('soul', 2, 4.5, deps=['watering'], icon='mysticalagriculture:soul_jar', title='Soul Collector', sub='Mob seeds',
     desc=['Mob seeds (zombie, skeleton, blaze...) need &esouls&r. Kill mobs with a &eSoul Jar&r in your inventory to collect them; a &eSoulium Dagger&r gathers extra.'],
     tasks=[item('mysticalagriculture:soul_jar'), item('mysticalagriculture:soulium_dagger')], rewards=[r_xp(5)])
ch.q('tinkering', 4, 4.5, deps=['prudentium'], optional=True, icon='mysticalagriculture:tinkering_table', title='Augments', sub='Upgrade your gear',
     desc=['At a &eTinkering Table&r you can add &eaugments&r to essence tools and armor: night vision, speed, step assist, flight and more.'],
     tasks=[item('mysticalagriculture:tinkering_table')], rewards=[r_xp(5)])
