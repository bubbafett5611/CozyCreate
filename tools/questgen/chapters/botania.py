from qlib import *
import qlib

ch = Chapter('botania', 'Botania', qlib.G['magic'], 2, 'botania:lexicon',
             subtitle='Flower power, literally')
ch.autofocus = 'lexicon'
LEX = 'The &eLexica Botania&r has the full details.'

ch.q('lexicon', 0, 0, deps=['welcome:welcome'], shape='gear', size=2.0, icon='botania:lexicon',
     title='Botania', sub='Magic from flowers',
     desc=['&dBotania&r is tech magic built on flowers. Special flowers make &emana&r, and other flowers and machines spend it.',
           '',
           'Craft the &eLexica Botania&r (a book plus any sapling). It explains everything and updates as you go.'],
     tasks=[item('botania:lexicon')], rewards=[r_xp(3)])

# ---- basics ----
ch.q('petals', 2, 0, deps=['lexicon'], icon='botania:white_mystical_flower', title='Mystical Flowers', sub='Petals galore',
     desc=['&eMystical Flowers&r grow wild in all sorts of colours. Break them, or use bone meal on grass near them, and craft them into &epetals&r.'],
     tasks=[tag('botania:petals', 16, title='Any petals', icon='botania:white_petal')], rewards=[r_item('minecraft:bone_meal', 16)])
ch.q('apothecary', 4, 0, deps=['petals'], title='Petal Apothecary', sub='Where flowers are made',
     desc=['Fill a &ePetal Apothecary&r with water, throw in the petals for a recipe, then a seed. Out pops a special flower!'],
     tasks=[item('botania:apothecary_default')], rewards=[r_item('minecraft:wheat_seeds', 16)])
ch.q('pure_daisy', 6, 0, deps=['apothecary'], title='Pure Daisy', sub='Living stone and wood',
     desc=['The &ePure Daisy&r slowly turns logs and stone placed around it into &eLivingwood&r and &eLivingrock&r, the building blocks of Botania.'],
     tasks=[item('botania:pure_daisy'), item('botania:livingwood_log', 8), item('botania:livingrock', 8)], rewards=[r_item('botania:livingrock', 16)])
ch.q('wand', 4, -1.5, deps=['apothecary'], title='Wand of the Forest', sub='Bind and rotate',
     desc=['The &eWand of the Forest&r links flowers to spreaders and pools, and rotates things. Shift-right-click to change its mode.'],
     tasks=[item('botania:twig_wand')], rewards=[r_xp(3)])

# ---- mana ----
ch.q('endoflame', 6, -1.5, deps=['wand'], title='Endoflame', sub='Your first mana',
     desc=['&eGenerating flowers&r make mana. The &eEndoflame&r burns any furnace fuel dropped near it. Simple and reliable.'],
     tasks=[item('botania:endoflame')], rewards=[r_item('minecraft:coal', 16)])
ch.q('spreader', 8, 0, deps=['pure_daisy', 'endoflame'], title='Mana Spreader', sub='Send it flying',
     desc=['A &eMana Spreader&r collects mana from nearby generating flowers and fires it as a burst. Point it at a pool with the wand.'],
     tasks=[item('botania:mana_spreader')], rewards=[r_xp(3)])
ch.q('pool', 10, 0, deps=['spreader'], shape='hexagon', title='Mana Pool', sub='A pool of magic',
     desc=['A &eMana Pool&r stores mana. Many items change when you toss them into a full-ish pool: iron becomes &eManasteel&r, ender pearls become &eMana Pearls&r, diamonds become &eMana Diamonds&r.'],
     tasks=[item('botania:mana_pool')], rewards=[r_crate('common')])
ch.q('manasteel', 12, 0, deps=['pool'], title='Mana Infusion', sub='Manasteel, pearls and diamonds',
     desc=['Infuse some iron, an ender pearl and a diamond. These are the core ingredients of the rest of the mod.'],
     tasks=[item('botania:manasteel_ingot', 8), item('botania:mana_pearl'), item('botania:mana_diamond')], rewards=[r_item('botania:manasteel_ingot', 4)])
ch.q('tablet', 10, -1.5, deps=['pool'], title='Mana on the Go', sub='Mana Tablet',
     desc=['A &eMana Tablet&r holds mana in your inventory. Manasteel tools draw from it to repair themselves.'],
     tasks=[item('botania:mana_tablet')], rewards=[r_xp(3)])
ch.q('tools', 12, -1.5, deps=['manasteel'], icon='botania:manasteel_pick', title='Manasteel Tools', sub='Self-repairing',
     desc=['&eManasteel&r tools and armor are about as strong as iron but repair themselves with mana from your inventory.'],
     tasks=[item('botania:manasteel_pick')], rewards=[r_xp(5)])

# ---- better generation ----
ch.q('hydroangeas', 8, -1.5, deps=['endoflame'], optional=True, title='Hydroangeas', sub='Mana from water',
     desc=['The &eHydroangeas&r drinks still water around it. Slow but free.'],
     tasks=[item('botania:hydroangeas')], rewards=[r_xp(3)])
ch.q('better_gen', 8, -3, deps=['endoflame'], icon='botania:thermalily', title='Power Flowers', sub='Serious mana',
     desc=['Stronger generating flowers: the &eThermalily&r eats lava, the &eEntropinnyum&r eats TNT explosions, the &eGourmaryllis&r eats food and the &eRosa Arcana&r drinks XP. Pick one that suits your base.'],
     tasks=[item('botania:thermalily')], rewards=[r_crate('common')])

# ---- runes ----
ch.q('runic_altar', 12, 1.5, deps=['manasteel'], title='Runic Altar', sub='Carve some runes',
     desc=['The &eRunic Altar&r turns items and mana into &erunes&r. Throw in the ingredients, add livingrock, and tap it with your wand.'],
     tasks=[item('botania:runic_altar')], rewards=[r_item('botania:livingrock', 16)])
ch.q('elements', 10, 1.5, deps=['runic_altar'], icon='botania:rune_fire', title='The Four Elements', sub='Water, fire, earth, air',
     desc=['Carve all four elemental runes. They lead to the seasonal runes, then the sins.'],
     tasks=[item('botania:rune_water'), item('botania:rune_fire'), item('botania:rune_earth'), item('botania:rune_air')], rewards=[r_xp(5)])
ch.q('seasons', 8, 1.5, deps=['elements'], icon='botania:rune_spring', title='The Four Seasons', sub='Spring, summer, autumn, winter',
     desc=['Seasonal runes are made from pairs of elemental runes. They go into many mid-game items.'],
     tasks=[item('botania:rune_spring'), item('botania:rune_summer'), item('botania:rune_autumn'), item('botania:rune_winter')], rewards=[r_crate('common')])
ch.q('mana_rune', 10, 3, deps=['elements'], title='Rune of Mana', sub='Pure magic',
     desc=['The &eRune of Mana&r is needed for terrasteel and many tools.'],
     tasks=[item('botania:rune_mana')], rewards=[r_xp(5)])

# ---- functional flowers ----
ch.q('functional', 4, 1.5, deps=['pure_daisy'], icon='botania:agricarnation', title='Helpful Flowers', sub='Functional flowers',
     desc=['&eFunctional flowers&r use mana to do jobs. The &eAgricarnation&r grows crops, the &eHopperhock&r picks up items, and the &eRannuncarpus&r places blocks.'],
     tasks=[item('botania:agricarnation'), item('botania:hopperhock')], rewards=[r_item('minecraft:bone_meal', 16)])
ch.q('orechid', 6, 1.5, deps=['functional', 'pool'], title='Orechid', sub='Ores from stone',
     desc=['The &eOrechid&r turns nearby stone into random ores, at a heavy mana cost. Feed it well!'],
     tasks=[item('botania:orechid')], rewards=[r_crate('rare')])
ch.q('jaded', 4, 3, deps=['functional'], optional=True, title='Flower Garden', sub='Jaded Amaranthus',
     desc=['The &eJaded Amaranthus&r plants new mystical flowers around itself, so you never run out of petals.'],
     tasks=[item('botania:jaded_amaranthus')], rewards=[r_xp(3)])

# ---- terrasteel & elves ----
ch.q('terra_plate', 12, 3, deps=['mana_rune', 'seasons'], title='Terrestrial Agglomeration', sub='The Terra Plate',
     desc=['Build the &eTerrestrial Agglomeration Plate&r on a pattern of livingrock and lapis. Drop on a manasteel ingot, mana pearl and mana diamond, then pump in a lot of mana.'],
     tasks=[item('botania:terra_plate')], rewards=[r_xp(10)])
ch.q('terrasteel', 14, 3, deps=['terra_plate'], shape='hexagon', title='Terrasteel', sub='Green and glorious',
     desc=['&eTerrasteel&r is the stuff of legendary gear. It also opens the gateway to the elves.'],
     tasks=[item('botania:terrasteel_ingot', 2)], rewards=[r_crate('rare')])
ch.q('terra_blade', 16, 4.5, deps=['terrasteel'], optional=True, icon='botania:terra_sword', title='Terra Blade', sub='Beam of light',
     desc=['The &eTerra Blade&r fires a beam when you swing at full charge. The &eTerra Shatterer&r pick grows stronger the more mana you feed it.'],
     tasks=[item('botania:terra_sword')], rewards=[r_xp(10)])
ch.q('portal', 16, 3, deps=['terrasteel'], icon='botania:alfheim_portal', title='Gateway to Alfheim', sub='Trading with elves',
     desc=['Build the &eGateway Core&r in a frame of livingwood with glimmering livingwood, add pylons and mana pools, and open it with the wand. Toss items in to trade with the elves.'],
     tasks=[item('botania:alfheim_portal'), item('botania:natura_pylon', 2)], rewards=[r_xp(10)])
ch.q('elementium', 18, 3, deps=['portal'], title='Elven Goods', sub='Elementium, pixie dust and dragonstone',
     desc=['The elves trade manasteel for &eElementium&r, mana pearls for &ePixie Dust&r and mana diamonds for &eDragonstone&r.'],
     tasks=[item('botania:elementium_ingot', 4), item('botania:pixie_dust'), item('botania:dragonstone')], rewards=[r_crate('rare')])

# ---- endgame ----
ch.q('gaia_pylon', 18, 1.5, deps=['elementium'], title='Gaia Pylons', sub='Preparing for a fight',
     desc=['&eGaia Pylons&r, placed around a beacon, are part of the ritual that summons the &eGuardian of Gaia&r. ' + LEX],
     tasks=[item('botania:gaia_pylon', 8)], rewards=[r_xp(10)])
ch.q('gaia', 18, 0, deps=['gaia_pylon'], shape='gear', size=1.75, icon='botania:life_essence', title='Guardian of Gaia', sub='Boss fight!',
     desc=['Summon and defeat the &eGuardian of Gaia&r for &eGaia Spirits&r. It teleports, summons minions and hates cheese tactics. Clear the arena first!'],
     tasks=[kill('botania:doppleganger', 1, icon='botania:gaia_head'), item('botania:life_essence', 4)], rewards=[r_crate('epic'), r_xp(15)])
ch.q('gaia_ingot', 18, -1.5, deps=['gaia'], optional=True, title='Gaia Spirit Ingot', sub='The very best',
     desc=['Gaia Spirits make &eGaia Spirit Ingots&r, used for the finest Botania gear.'],
     tasks=[item('botania:gaia_ingot')], rewards=[r_xp(10)])
ch.q('tiara', 16, -1.5, deps=['gaia'], optional=True, title='Flügel Tiara', sub='Wings!',
     desc=['The &eFlügel Tiara&r lets you fly using mana. Customise its wings with different gems.'],
     tasks=[item('botania:flight_tiara')], rewards=[r_crate('rare')])

# ---- logistics ----
ch.q('spark', 14, 0, deps=['manasteel'], title='Sparks', sub='Wireless mana',
     desc=['&eSparks&r on pools and on the Terra Plate share mana between them without spreaders.'],
     tasks=[item('botania:spark', 2)], rewards=[r_xp(5)])
ch.q('corporea', 14, -1.5, deps=['spark', 'elementium'], optional=True, title='Corporea', sub='Ask for items out loud',
     desc=['&eCorporea Sparks&r link chests into a network. Stand near a &eCorporea Index&r and type an item name in chat to have it delivered.'],
     tasks=[item('botania:corporea_spark', 2), item('botania:corporea_index')], rewards=[r_xp(10)])
