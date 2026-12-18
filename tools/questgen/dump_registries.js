// Dumps game registries to kubejs/qdump.json. Copy into a TEST server's kubejs/server_scripts/ (never the pack's own).
function qcollect(iter, fn) { var arr = []; iter.forEach(function (x) { arr.push(String(fn(x))) }); return arr }
ServerEvents.loaded(event => {
  var out = {}
  var Registries = Java.loadClass('net.minecraft.core.registries.Registries')
  var ra = event.server.registryAccess()
  function keys(rk) { return qcollect(ra.registryOrThrow(rk).keySet(), function (k) { return k }) }
  try { out.items = keys(Registries.ITEM) } catch (e) { out.items_err = String(e) }
  try { out.entities = keys(Registries.ENTITY_TYPE) } catch (e) { out.entities_err = String(e) }
  try { out.potions = keys(Registries.POTION) } catch (e) { out.potions_err = String(e) }
  try { out.fluids = keys(Registries.FLUID) } catch (e) { out.fluids_err = String(e) }
  try { out.biomes = keys(Registries.BIOME) } catch (e) { out.biomes_err = String(e) }
  try { out.structures = keys(Registries.STRUCTURE) } catch (e) { out.structures_err = String(e) }
  try { out.item_tags = qcollect(ra.registryOrThrow(Registries.ITEM).getTagNames().toList(), function (k) { return k.location() }) } catch (e) { out.tags_err = String(e) }
  try { out.dimensions = qcollect(event.server.getAllLevels(), function (l) { return l.dimension().location() }) } catch (e) { out.dim_err = String(e) }
  try { out.advancements = qcollect(event.server.getAdvancements().getAllAdvancements(), function (x) { return x.getId() }) } catch (e) { out.adv_err = String(e) }
  JsonIO.write('kubejs/qdump.json', out)
  console.info('QDUMP written')
})
