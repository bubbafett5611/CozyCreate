from qlib import *
import qlib

ch = Chapter('irons_spells', 'Iron\'s Spells \'n Spellbooks', qlib.G['magic'], 1, 'irons_spellbooks:gold_spell_book',
             subtitle='Scrolls, spellbooks and schools of magic')
ch.autofocus = 'root'
A = 'irons_spellbooks:irons_spellbooks/'

ch.q('root', 0, 0, deps=['welcome:welcome'], shape='gear', size=2.0, icon='irons_spellbooks:copper_spell_book',
     title='Spells \'n Spellbooks', sub='Battle magic',
     desc=['&dIron\'s Spells \'n Spellbooks&r is fast, flashy combat magic. Spells come on &escrolls&r; you collect them into a &espellbook&r and cast them from it.',
           '',
           'Spells belong to schools: Fire, Ice, Lightning, Holy, Ender, Blood, Evocation, Nature and Eldritch. Start with a humble &eFlimsy Journal&r.'],
     tasks=[item('irons_spellbooks:copper_spell_book')], rewards=[r_xp(3)])

# ---- spine ----
ch.q('scroll', 2, -1.5, deps=['root'], icon='irons_spellbooks:scroll', title='Magic Words', sub='Find a scroll',
     desc=['&eScrolls&r turn up in loot chests and from magical mobs. Right-click a scroll to cast its spell once, or keep it to put in your spellbook.'],
     tasks=[item('irons_spellbooks:scroll')], rewards=[r_item('minecraft:paper', 8)])
ch.q('inscription', 2, 0, deps=['root'], title='Quaint Scribe', sub='Inscription Table',
     desc=['At the &eInscription Table&r you copy a scroll\'s spell into your spellbook, permanently. Better books hold more spells and rarer ones: a scroll can be "too rare" for a cheap book.'],
     tasks=[item('irons_spellbooks:inscription_table')], rewards=[r_xp(5)])
ch.q('equip', 4, 0, deps=['inscription', 'scroll'], icon='irons_spellbooks:copper_spell_book', title='Magery', sub='Equip your spellbook',
     desc=['Put your spellbook in its &eCurios&r slot to cast from it. Use the Iron\'s Spellbooks keys (see Controls) to pick and cast spells. Watch your mana bar!'],
     tasks=[adv(A + 'spell_book_equip', 'Equip a spell book', icon='irons_spellbooks:copper_spell_book')], rewards=[r_item('irons_spellbooks:arcane_essence', 4)])
ch.q('iron_book', 6, 0, deps=['equip'], title='Knowledge Unchained', sub='Ironbound Tome',
     desc=['The &eIronbound Tome&r holds more spells than the journal. Each upgrade gets you closer to a real wizard\'s library.'],
     tasks=[item('irons_spellbooks:iron_spell_book')], rewards=[r_xp(5)])
ch.q('gold_book', 8, 0, deps=['iron_book'], title='Getting the Hang of It', sub='Apprentice\'s Spell Book',
     desc=['The &eApprentice\'s Spell Book&r: more slots, rarer spells.'],
     tasks=[item('irons_spellbooks:gold_spell_book')], rewards=[r_crate('common')])
ch.q('diamond_book', 10, 0, deps=['gold_book'], title='Master Enchanter', sub='Enchanted Spell Book',
     desc=['The &eEnchanted Spell Book&r is a serious upgrade. Pair it with good armor and rings and you will hit hard.'],
     tasks=[item('irons_spellbooks:diamond_spell_book')], rewards=[r_crate('rare')])
ch.q('codex', 12, 0, deps=['diamond_book', 'mithril'], shape='gear', size=1.75, title='Ancient Knowledge', sub='Restore the Ancient Codex',
     desc=['Restore the &eAncient Codex&r, the finest general spellbook there is. You have mastered Iron\'s magic!'],
     tasks=[item('irons_spellbooks:netherite_spell_book')], rewards=[r_crate('epic'), r_xp(15)])

# ---- scroll making ----
ch.q('forge', 4, 1.5, deps=['inscription'], title='New Age Librarian', sub='Scroll Forge',
     desc=['The &eScroll Forge&r writes new scrolls. Give it &eink&r, paper and a school &efocus&r item, then pick the spell. Rarer ink makes higher level spells.'],
     tasks=[item('irons_spellbooks:scroll_forge')], rewards=[r_item('irons_spellbooks:common_ink', 4)])
ch.q('ink', 6, 1.5, deps=['forge'], title='Tools of the Trade', sub='Inks of every rarity',
     desc=['Ink comes in Common, Uncommon, Rare, Epic and Legendary. Higher-rarity ink is made from lower ones (JEI shows how), and higher ink means stronger scrolls.'],
     tasks=[item('irons_spellbooks:common_ink', 4), item('irons_spellbooks:uncommon_ink', 2)], rewards=[r_item('irons_spellbooks:rare_ink')])
ch.q('cauldron', 8, 1.5, deps=['ink'], title='Alchemy', sub='Alchemist Cauldron',
     desc=['The &eAlchemist Cauldron&r brews magic: inks, elixirs and more. It also melts down creatures dropped in for &eBlood Vials&r.'],
     tasks=[item('irons_spellbooks:alchemist_cauldron')], rewards=[r_xp(5)])
ch.q('legendary_ink', 10, 1.5, deps=['cauldron'], optional=True, icon='irons_spellbooks:legendary_ink', title='Premium!', sub='Legendary ink',
     desc=['&eLegendary Ink&r writes the most powerful version of any spell.'],
     tasks=[item('irons_spellbooks:legendary_ink')], rewards=[r_crate('rare')])

# ---- anvil & upgrades ----
ch.q('anvil', 4, -1.5, deps=['inscription'], title='It\'s Purple!', sub='Arcane Anvil',
     desc=['The &eArcane Anvil&r combines two scrolls of a spell into a higher level, &eimbues&r weapons with a spell, and applies &eupgrade orbs&r to armor.'],
     tasks=[item('irons_spellbooks:arcane_anvil')], rewards=[r_xp(5)])
ch.q('orbs', 6, -1.5, deps=['anvil'], icon='irons_spellbooks:upgrade_orb', title='Runes & Orbs', sub='School power',
     desc=['&eBlank Runestones&r become school &erunes&r, used in school armor. &eUpgrade Orbs&r add extra power, mana or cooldown reduction to a piece of armor at the Arcane Anvil.'],
     tasks=[item('irons_spellbooks:blank_rune', 2), item('irons_spellbooks:upgrade_orb')], rewards=[r_item('irons_spellbooks:arcane_essence', 8)])
ch.q('slots', 8, -1.5, deps=['orbs'], title='Room for More', sub='Spell slot upgrade',
     desc=['A &eLesser Spell Slot Improvement&r adds a spell slot to your spellbook, up to a limit.'],
     tasks=[item('irons_spellbooks:lesser_spell_slot_upgrade')], rewards=[r_xp(5)])

# ---- gear ----
ch.q('mithril', 2, 3, deps=['root'], title='Mithril', sub='Deep, shiny and magic',
     desc=['&eMithril ore&r hides very deep underground. Its ingots are woven into &eMithril Weave&r for the best magic gear.'],
     tasks=[item('irons_spellbooks:mithril_ingot', 4)], rewards=[r_xp(10)])
ch.q('armor', 4, 3, deps=['orbs', 'mithril'], icon='irons_spellbooks:pyromancer_chestplate', title='School Robes', sub='Dress for your school',
     desc=['Every school has its own armor set (Pyromancer, Cryomancer, Electromancer, Priest, Shadowwalker and more), made from &eArcane Cloth&r and that school\'s rune. A full set boosts its spells a lot.'],
     tasks=[item('irons_spellbooks:magic_cloth', 4), check('Wearing a set of school robes')], rewards=[r_crate('rare')])
ch.q('staff', 6, 3, deps=['equip'], icon='irons_spellbooks:graybeard_staff', title='No Longer Short-Staffed', sub='A casting staff',
     desc=['Staves are casting implements that boost your spells. The &eGraybeard Staff&r is a solid start; ice, lightning and blood staves come later.'],
     tasks=[item('irons_spellbooks:graybeard_staff')], rewards=[r_xp(5)])
ch.q('rings', 8, 3, deps=['staff'], icon='irons_spellbooks:mana_ring', title='Jewellery Box', sub='Rings and charms',
     desc=['Rings and amulets in Curios slots give useful perks: more mana, shorter cooldowns, immunity to fire or poison, and more. The &eRing of Mana&r is a good first pick.'],
     tasks=[item('irons_spellbooks:mana_ring')], rewards=[r_xp(5)])

# ---- adventure ----
ch.q('compass', 2, -3, deps=['scroll'], title='And So a Quest Begins!', sub='Wayward Compass',
     desc=['Craft a &eWayward Compass&r and follow where it points. Something old is waiting.'],
     tasks=[item('irons_spellbooks:wayward_compass')], rewards=[r_item('minecraft:torch', 32)])
ch.q('catacombs', 4, -3, deps=['compass'], icon='irons_spellbooks:bone_key', title='Dungeon Delving', sub='Enter the Catacombs',
     desc=['The &eCatacombs&r are full of undead and loot. &eBone Keys&r found inside open its vaults.'],
     tasks=[adv(A + 'enter_catacombs', 'Enter the Catacombs', icon='irons_spellbooks:bone_key')], rewards=[r_crate('rare')])
ch.q('dead_king', 6, -3, deps=['catacombs'], optional=True, shape='hexagon', icon='irons_spellbooks:blood_staff', title='The Dead King', sub='Boss fight!',
     desc=['Deep in the Catacombs lies the &eDead King&r. Defeat him for his unique tome and scepter. Bring healing!'],
     tasks=[kill('irons_spellbooks:dead_king', 1, icon='irons_spellbooks:blood_staff')], rewards=[r_crate('epic')])
ch.q('wizards', 2, 4.5, deps=['root'], optional=True, icon='irons_spellbooks:pyromancer_helmet', title='Wizard Duel', sub='Rival magic users',
     desc=['Wandering &ePyromancers&r and &eCryomancers&r are powerful foes, and they drop their school\'s goods. Pick a fight if you dare.'],
     tasks=[kill('irons_spellbooks:pyromancer', 1, icon='irons_spellbooks:fire_rune'), kill('irons_spellbooks:cryomancer', 1, icon='irons_spellbooks:ice_rune')],
     rewards=[r_crate('common')])
ch.q('evoker_book', 4, 4.5, deps=['wizards'], optional=True, icon='irons_spellbooks:evoker_spell_book', title='Grimoire of Evokation', sub='From the illagers',
     desc=['Illagers guard a unique spellbook full of fangs and vexes. Track down the illager who carries it.'],
     tasks=[adv(A + 'spell_book_evoker', 'Get the illager spellbook', icon='irons_spellbooks:evoker_spell_book')], rewards=[r_crate('rare')])
