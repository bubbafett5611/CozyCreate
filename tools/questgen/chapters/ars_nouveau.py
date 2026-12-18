from qlib import *
import qlib

ch = Chapter('ars_nouveau', 'Ars Nouveau', qlib.G['magic'], 0, 'ars_nouveau:novice_spell_book',
             subtitle='Write your own spells')
ch.autofocus = 'notebook'
NB = 'Your &eWorn Notebook&r has a full page on this.'

ch.q('notebook', 0, 0, deps=['welcome:welcome'], shape='gear', size=2.0, icon='ars_nouveau:worn_notebook',
     title='Ars Nouveau', sub='A magic you design',
     desc=['&dArs Nouveau&r lets you build your own spells out of &eglyphs&r: a form (how it is cast), effects (what it does) and augments (tweaks).',
           '',
           'The &eWorn Notebook&r is the mod\'s guidebook. Keep it handy: every block and ritual has a page.'],
     tasks=[item('ars_nouveau:worn_notebook')], rewards=[r_item('minecraft:amethyst_shard', 8), r_xp(3)])

# ---- source ----
ch.q('imbuement', 2, -1.5, deps=['notebook'], shape='hexagon', title='Source Gems', sub='Magic, crystallised',
     desc=['Build an &eImbuement Chamber&r and put amethyst or lapis inside. It slowly gathers source by itself and turns the item into a &eSource Gem&r.',
           '', 'Source gems go into almost every Ars recipe.'],
     tasks=[item('ars_nouveau:imbuement_chamber'), item('ars_nouveau:source_gem', 8)], rewards=[r_item('ars_nouveau:source_gem', 4)])
ch.q('jar', 4, -1.5, deps=['imbuement'], title='Bottled Source', sub='Storing magic',
     desc=['A &eSource Jar&r stores source made by nearby &eSourcelinks&r. Machines like the Imbuement Chamber and Enchanting Apparatus pull from jars to work faster.'],
     tasks=[item('ars_nouveau:source_jar')], rewards=[r_xp(3)])
ch.q('sourcelink', 6, -1.5, deps=['jar'], icon='ars_nouveau:agronomic_sourcelink', title='Making Source', sub='Pick your sourcelink',
     desc=['Each sourcelink turns something into source:',
           '&eAgronomic&r - growing crops and trees',
           '&eVolcanic&r - burning fuel',
           '&eMycelial&r - food',
           '&eVitalic&r - animals breeding and mobs dying',
           '&eAlchemical&r - potions',
           '', 'Build whichever suits your base.'],
     tasks=[item('ars_nouveau:agronomic_sourcelink')], rewards=[r_item('ars_nouveau:source_gem', 4)])
ch.q('relay', 8, -1.5, deps=['sourcelink'], title='Source on the Move', sub='Relays and the Dominion Wand',
     desc=['&eSource Relays&r carry source between jars across your base. Link them with the &eDominion Wand&r: click one, then the other.'],
     tasks=[item('ars_nouveau:relay', 2), item('ars_nouveau:dominion_wand')], rewards=[r_xp(5)])
ch.q('potion_jar', 10, -1.5, deps=['relay'], optional=True, title='Potion Brewing', sub='Jars of potions',
     desc=['&ePotion Jars&r hold potions as a fluid; a &ePotion Melder&r combines two potions into one with both effects. Feed them to an Alchemical Sourcelink for source.'],
     tasks=[item('ars_nouveau:potion_jar'), item('ars_nouveau:potion_melder')], rewards=[r_item('minecraft:nether_wart', 16)])

# ---- spellcasting spine ----
ch.q('novice', 2, 0, deps=['notebook'], title='Spellcaster', sub='Your first spell book',
     desc=['Craft a &eNovice Spell Book&r and open its spell screen with the &eOpen Book&r key (look under Ars Nouveau in Controls).',
           '',
           'A simple first spell: &eProjectile&r + &eBreak&r. It flies off and breaks the block it hits. Every spell costs mana; your mana bar shows how much you have.'],
     tasks=[item('ars_nouveau:novice_spell_book')], rewards=[r_xp(5)])
ch.q('scribes', 4, 0, deps=['novice', 'imbuement'], title='Glyph Crafting', sub='Learn new spells',
     desc=['Use your spell book on a &eScribes Table&r to see every glyph. Pick one, throw the listed items on the table, and it unlocks for a few levels of XP.'],
     tasks=[item('ars_nouveau:scribes_table')], rewards=[r_item('minecraft:experience_bottle', 8)])
ch.q('glyphs', 4, 1.5, deps=['scribes'], icon='ars_nouveau:glyph_projectile', title='Mix and Match', sub='Collect some glyphs',
     desc=['Try a few different glyphs. &eTouch&r casts on what you click, &eSelf&r casts on you, &eLight&r places a magic light, &eHeal&r... heals. Combine them however you like!'],
     tasks=[item('ars_nouveau:glyph_touch'), item('ars_nouveau:glyph_harm'), item('ars_nouveau:glyph_light')], rewards=[r_xp(5)])
ch.q('apparatus', 6, 0, deps=['scribes', 'jar'], shape='hexagon', title='Enchanting Apparatus', sub='The heart of Ars crafting',
     desc=['The &eEnchanting Apparatus&r sits on an &eArcane Core&r with &eArcane Pedestals&r around it. Put ingredients on the pedestals and the main item in the apparatus, then give it a moment and some source.'],
     tasks=[item('ars_nouveau:enchanting_apparatus'), item('ars_nouveau:arcane_core'), item('ars_nouveau:arcane_pedestal', 4)], rewards=[r_crate('common')])
ch.q('apprentice', 8, 0, deps=['apparatus'], title='Apprentice', sub='Tier 2 spells',
     desc=['The &eApprentice Spell Book&r unlocks tier two glyphs. Upgrading keeps all the glyphs and spells you already had.'],
     tasks=[item('ars_nouveau:apprentice_spell_book')], rewards=[r_item('ars_nouveau:source_gem', 8)])
ch.q('archmage', 10, 0, deps=['apprentice'], shape='gear', size=1.75, title='Archmage', sub='The full spell library',
     desc=['The &eArchmage Spell Book&r unlocks the most powerful glyphs. You are a real wizard now!'],
     tasks=[item('ars_nouveau:archmage_spell_book')], rewards=[r_crate('epic'), r_xp(15)])
ch.q('weapons', 12, 0, deps=['archmage'], optional=True, icon='ars_nouveau:enchanters_sword', title='Spellblade', sub='Magic weapons',
     desc=['The &eEnchanter\'s Sword&r casts its inscribed spell on whatever it hits, and the &eSpell Bow&r turns arrows into spell arrows. Inscribe them at the Scribes Table.'],
     tasks=[item('ars_nouveau:enchanters_sword'), item('ars_nouveau:spell_bow')], rewards=[r_xp(10)])

# ---- gear ----
ch.q('magebloom', 6, 1.5, deps=['apparatus'], title='Magebloom', sub='A very magic flower',
     desc=['Craft magebloom seeds in the Enchanting Apparatus and plant them. Mageblooms boost Agronomic Sourcelinks while they grow, and give &eMagebloom Fiber&r for armor and threads.'],
     tasks=[item('ars_nouveau:magebloom', 4), item('ars_nouveau:magebloom_fiber', 8)], rewards=[r_item('ars_nouveau:magebloom_fiber', 8)])
ch.q('armor', 8, 1.5, deps=['magebloom'], icon='ars_nouveau:sorcerer_robes', title='Dress the Part', sub='Mage robes',
     desc=['Ars has three armor sets: &eSorcerer&r (mana and spells), &eArcanist&r (balanced) and &eBattlemage&r (tough). Each piece raises your max mana and regen. Make a full set of whichever you like.'],
     tasks=[check('Robed up')], rewards=[r_crate('common')])
ch.q('threads', 10, 1.5, deps=['armor'], icon='ars_nouveau:blank_thread', title='Threads of Fate', sub='Armor perks',
     desc=['&eThreads&r slot into your magic armor for perks like spell power, extra mana, gliding or repairing. Upgrade the armor at the apparatus to unlock more thread slots.'],
     tasks=[item('ars_nouveau:blank_thread'), item('ars_nouveau:thread_spellpower')], rewards=[r_xp(10)])
ch.q('trinkets', 12, 1.5, deps=['threads'], optional=True, title='Trinkets', sub='Rings and amulets',
     desc=['Rings of discount make spells cheaper, and amulets boost your mana pool or regen. Worn in Curios slots.'],
     tasks=[item('ars_nouveau:ring_of_lesser_discount'), item('ars_nouveau:amulet_of_mana_regen')], rewards=[r_xp(5)])

# ---- familiars & helpers ----
ch.q('starbuncle', 2, 3, deps=['apparatus'], title='Starby!', sub='The cutest delivery service',
     desc=['A &eStarbuncle&r carries items from one chest to another. Use its charm to summon it, then use the Dominion Wand to link where it takes items from and where it puts them.'],
     tasks=[item('ars_nouveau:starbuncle_charm')], rewards=[r_item('minecraft:gold_nugget', 16)])
ch.q('whirlisprig', 4, 3, deps=['starbuncle'], title='Green Thumb', sub='Whirlisprig',
     desc=['A &eWhirlisprig&r tends nearby plants and gathers their drops. It loves a varied garden: more kinds of plants nearby means more drops.'],
     tasks=[item('ars_nouveau:whirlisprig_charm')], rewards=[r_item('minecraft:bone_meal', 16)])
ch.q('drygmy', 6, 3, deps=['starbuncle'], title='Mob Drops, Peacefully', sub='Drygmy',
     desc=['A &eDrygmy&r collects drops from nearby creatures without hurting them. Put it near a mob pen and it does the rest.'],
     tasks=[item('ars_nouveau:drygmy_charm')], rewards=[r_xp(5)])
ch.q('wixie', 8, 3, deps=['starbuncle'], title='Little Brewer', sub='Wixie',
     desc=['A &eWixie&r crafts items and brews potions for a little source. Get its token by casting Dispel on a half-health Witch, then use the &eWixie Charm&r on a cauldron. Use the item you want on the cauldron to set the recipe; it pulls ingredients from nearby chests.'],
     tasks=[item('ars_nouveau:wixie_charm')], rewards=[r_xp(5)])
ch.q('familiar', 10, 3, deps=['wixie', 'brazier'], title='Familiar Friend', sub='A pet that helps',
     desc=['Perform a &eRitual of Binding&r near a creature to get its &eBound Script&r. Use the script to make it your &efamiliar&r: it follows you and gives a bonus. Summon or dismiss it with the familiar key.'],
     tasks=[item('ars_nouveau:ritual_binding'), item('ars_nouveau:familiar_starbuncle')], rewards=[r_crate('rare')])
ch.q('creo', 2, 4.5, deps=['starbuncle', 'create:root'], icon='ars_creo:starbuncle_wheel', title='Hamster Power', sub='Ars Creo',
     desc=['&eArs Creo&r links Ars and Create. The &eStarbuncle Wheel&r lets a Starbuncle run inside to make rotation. A gold block in front of the wheel makes it spin faster.'],
     tasks=[item('ars_creo:starbuncle_wheel')], rewards=[r_item('minecraft:gold_block')])
ch.q('storage', 10, 4.5, deps=['apparatus'], optional=True, title='Magical Storage', sub='Lecterns and repositories',
     desc=['A &eStorage Lectern&r lets you browse and craft from all your linked chests and &eRepositories&r in one screen. Each &eBookwyrm&r bound to it lets it link more inventories.'],
     tasks=[item('ars_nouveau:storage_lectern'), item('ars_nouveau:repository', 2)], rewards=[r_xp(5)])

# ---- rituals & utility ----
ch.q('brazier', 2, -3, deps=['imbuement'], title='Ritual Brazier', sub='Big magic, small fire',
     desc=['&eRituals&r are one-off tablets placed on a &eRitual Brazier&r. Light it with source nearby and the ritual takes effect. ' + NB],
     tasks=[item('ars_nouveau:ritual_brazier')], rewards=[r_xp(5)])
ch.q('sun_moon', 4, -3, deps=['brazier'], title='Day and Night', sub='Control the sky',
     desc=['The &eRitual of Sunrise&r makes it day and the &eRitual of Moonfall&r makes it night. Cloudshaping changes the weather.'],
     tasks=[item('ars_nouveau:ritual_sunrise'), item('ars_nouveau:ritual_moonfall')], rewards=[r_xp(5)])
ch.q('flight', 6, -3, deps=['sun_moon'], title='Take Flight', sub='Ritual of Flight',
     desc=['The &eRitual of Flight&r lets players near the brazier fly for a while, fuelled by source. Perfect for building tall things.'],
     tasks=[item('ars_nouveau:ritual_flight')], rewards=[r_crate('common')])
ch.q('harvest', 8, -3, deps=['sun_moon'], optional=True, icon='ars_nouveau:ritual_harvest', title='Farm Rituals', sub='Grow, harvest, repeat',
     desc=['The &eRituals of Fertility&r, &eHarvest&r and &eOvergrowth&r grow and gather crops and plants around the brazier.'],
     tasks=[item('ars_nouveau:ritual_harvest'), item('ars_nouveau:ritual_fertility')], rewards=[r_item('minecraft:bone_meal', 32)])
ch.q('turret', 2, -4.5, deps=['brazier'], title='Spell Turret', sub='Automatic magic',
     desc=['A &eSpell Turret&r casts a spell whenever it gets a redstone signal, like a magic dispenser. Give it a piece of inscribed &eSpell Parchment&r with a Touch or Projectile spell. Turret + Break makes a tidy block breaker.'],
     tasks=[item('ars_nouveau:basic_spell_turret')], rewards=[r_xp(5)])
ch.q('warp', 4, -4.5, deps=['turret'], title='Warp Scrolls', sub='Teleport home',
     desc=['A &eWarp Scroll&r remembers a location and teleports you there when used (it is consumed). The &eStable Warp Scroll&r can be used again and again.'],
     tasks=[item('ars_nouveau:warp_scroll', 2), item('ars_nouveau:stable_warp_scroll')], rewards=[r_crate('rare')])

# ---- Wilden ----
ch.q('wilden', 6, -4.5, deps=['brazier'], icon='ars_nouveau:wilden_horn', title='Into the Wild', sub='The Wilden',
     desc=['&eWilden&r are wild magical creatures. Hunters, Stalkers and Guardians drop horns, wings and spikes used in Ars recipes.'],
     tasks=[kill('ars_nouveau:wilden_hunter', 1, icon='ars_nouveau:wilden_horn'), kill('ars_nouveau:wilden_stalker', 1, icon='ars_nouveau:wilden_wing'),
            kill('ars_nouveau:wilden_guardian', 1, icon='ars_nouveau:wilden_spike')], rewards=[r_xp(10)])
ch.q('chimera', 8, -4.5, deps=['wilden'], optional=True, shape='hexagon', icon='ars_nouveau:wilden_tribute', title='The Wilden Chimera', sub='Boss fight!',
     desc=['A Wilden summoning ritual calls the &eWilden Chimera&r, a tough mid-level boss (the notebook has the details). Tier 2 spells and gear are recommended. Beat it for a &eWilden Tribute&r. Bring friends!'],
     tasks=[item('ars_nouveau:wilden_tribute')], rewards=[r_crate('epic')])
