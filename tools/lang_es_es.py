#!/usr/bin/env python3
"""Spanish (es-ES) text for the generated items (v1.3, Nov 19).

Built like lang_pt_br.py: generate_jewelry.py writes the English names
and descriptions from word parts; Spanish puts the words in another
order and makes adjectives agree with the noun's gender ("Esmeralda
Perfecta", "Rubí Perfecto"), so this module composes them on its own,
from the same ids. Its entries() returns the lines of the generated
block of Server/Languages/es-ES/server.lang.

The game has one Spanish, es-ES; this is written as neutral Spanish so
it reads naturally in Latin America too (tú, no vosotros; "estuche",
"haz clic derecho").

Words follow vanilla es-ES where the game has one: "Lingote" (bar),
"Mesa de Trabajo", "Artilugios" (Tinkering), "estamina", and the gem
names (Rubí, Zafiro, Topacio, Céfiro, Piedra de Vacío, ...). Cooldown
is "enfriamiento" (vanilla uses it), which keeps it apart from a
piece's "recargas" (recharges).

A missing translation falls back to the English text and is listed
by missing(), which generate_jewelry.py prints.
"""

# noun, gender ("m"/"f"), noun inside a sentence
TYPES = {
    "Ring": ("Anillo", "m", "anillo"),
    "Necklace": ("Collar", "m", "collar"),
    "Bracer": ("Brazalete", "m", "brazalete"),
}
MATERIALS = {"Copper": "cobre", "Silver": "plata", "Gold": "oro",
             "Bone": "hueso", "Iron": "hierro",
             "Rime": "escarcha"}
# a style's word before the noun ("Gran Anillo") or after it
STYLES_BEFORE = {"Great": "Gran"}
STYLES_AFTER = {"Lords": {"m": "Señorial", "f": "Señorial"}}
# name, gender
GEMS = {
    "Topaz": ("Topacio", "m"), "Ruby": ("Rubí", "m"),
    "Sapphire": ("Zafiro", "m"), "Diamond": ("Diamante", "m"),
    "Emerald": ("Esmeralda", "f"), "Zephyr": ("Céfiro", "m"),
    "Voidstone": ("Piedra de Vacío", "f"),
}
# a cut gem's adjective (m, f), and the cut ("talla", feminine)
CUTS = {
    "Flawed": ("Imperfecto", "Imperfecta", "imperfecta"),
    "Fine": ("Fino", "Fina", "fina"),
    "Flawless": ("Impecable", "Impecable", "impecable"),
    "Perfect": ("Perfecto", "Perfecta", "perfecta"),
}
# an element: its word, "resistance to" it, "damage of" it
ELEMENTS = {
    "Fire": ("fuego", "al fuego", "de fuego"),
    "Ice": ("hielo", "al hielo", "de hielo"),
    "Lightning": ("rayo", "al rayo", "de rayo"),
    "Earth": ("tierra", "a la tierra", "de tierra"),
    "Poison": ("veneno", "al veneno", "de veneno"),
    "Water": ("agua", "al agua", "de agua"),
    "Wind": ("viento", "al viento", "de viento"),
    "Elemental": ("todos los elementos", "a todos los elementos",
                  "de todos los elementos"),
}
STATUSES = {"Burn": "Quemadura", "Poison": "Envenenamiento",
            "Slow": "Ralentización", "Stun": "Aturdimiento",
            "Root": "Enraizamiento"}

SPELLS = {
    "Barrier": "Barrera",
    "Cat Sight": "Vista Felina",
    "Drain": "Drenaje",
    "Lesser Drain": "Drenaje Menor",
    "Greater Drain": "Drenaje Mayor",
    "Fire Strike": "Golpe de Fuego",
    "Greater Fire Strike": "Golpe de Fuego Mayor",
    "Frost Strike": "Golpe de Escarcha",
    "Greater Frost Strike": "Golpe de Escarcha Mayor",
    "Stone Strike": "Golpe de Piedra",
    "Greater Stone Strike": "Golpe de Piedra Mayor",
    "Storm Strike": "Golpe de Tormenta",
    "Greater Storm Strike": "Golpe de Tormenta Mayor",
    "Venom Strike": "Golpe Venenoso",
    "Greater Venom Strike": "Golpe Venenoso Mayor",
    "Fire Ward": "Protección contra el Fuego",
    "Frost Ward": "Protección contra la Escarcha",
    "Stone Ward": "Protección contra la Tierra",
    "Storm Ward": "Protección contra la Tormenta",
    "Venom Ward": "Protección contra el Veneno",
    "Greater Ward": "Protección Mayor",
    "Flame Weapon": "Arma Llameante",
    "Frost Weapon": "Arma Helada",
    "Stone Weapon": "Arma de Piedra",
    "Storm Weapon": "Arma de Tormenta",
    "Venom Weapon": "Arma Venenosa",
    "Healing": "Curación",
    "Lesser Healing": "Curación Menor",
    "Greater Healing": "Curación Mayor",
    "Speed": "Velocidad",
    "Greater Speed": "Velocidad Mayor",
    "Strength": "Fuerza",
    "Quick Strength": "Fuerza Rápida",
    "Greater Strength": "Fuerza Mayor",
    "Stoneskin": "Piel de Piedra",
    "Thorns": "Espinas",
    "Guard": "Guardia",
    "Vampiric Kiss": "Beso Vampírico",
    "Vampiric Bite": "Mordisco Vampírico",
    "Vampiric Embrace": "Abrazo Vampírico",
    "Evil Eye": "Mal de Ojo",
    "Break Free": "Liberación",
    "Sunmend": "Cura Solar",
    "Featherfall": "Caída de Pluma",
    "Haste": "Premura",
    "Dragonscale": "Escama de Dragón",
}

NAMED = {
    "MT_Ring_Vampire_Lich": (
        "Anillo del Liche Vampiro",
        "Arrancado de la mano de un liche que se negaba a seguir muerto. "
        "Se alimenta de lo que golpeas y no pide nada a cambio, hasta "
        "que caes."),
    "MT_Bracer_Thornguard": (
        "Guardaespinas",
        "Sus púas de hierro fueron cultivadas, no forjadas. Muerden a "
        "quien te golpea, y a ti también te muerden, solo un poco."),
    "MT_Bracer_Guardian": (
        "Brazal del Guardián",
        "Lo llevaban los caballeros que defendían la puerta. Alza la "
        "guardia y el golpe te cuesta poco, y quien lo asestó se "
        "tambalea."),
    "MT_Necklace_Last_Stand": (
        "Amuleto de la Última Resistencia",
        "Forjado para un capitán que juró no abandonar nunca la muralla. "
        "Cuando la muralla cae, él cumple ese juramento por ti."),
    "MT_Ring_Starfall": (
        "Lluvia de Estrellas",
        "Esmaltado con un trozo del cielo nocturno. Quien lo lleva ve "
        "como las estrellas, y golpea como una estrella fugaz."),
    "MT_Necklace_Evil_Eye": (
        "Amuleto del Mal de Ojo",
        "El ojo de una bruja, tallado en un rubí y engastado en hierro negro. Nunca se cierra, y quien te golpea siente que lo vigila."),
    "MT_Bracer_Broken_Shackle": (
        "Grillete Roto",
        "Es todo lo que queda de las cadenas de un prisionero. Lo que lo retenía no pudo retenerlo mucho tiempo."),
    "MT_Ring_Caged_Soul": (
        "Alma Enjaulada",
        "Un jirón de alma, atrapado tras barrotes de plata. Solo despierta cuando algo muere cerca, y siempre tiene hambre."),
    "MT_Ring_Heartwood": (
        "Duramen",
        "Cultivado, no forjado: un aro de verde vivo con un brote de esmeralda en el corazón. Sana a quien lo lleva y endurece su piel como corteza vieja."),
    "MT_Ring_Dragon_Claw": (
        "Garra del Dragón",
        "Garras de hierro negro, forjadas como la pata de un dragón, que aferran un rubí color brasa. El fuego que guarda quema a tus enemigos, nunca a ti."),
    "MT_Ring_Frost_Crystal": (
        "Esquirla de Escarcha",
        "Esquirlas de escarcha que nunca se derriten, crecidas alrededor de un aro del mismo hielo. Cada golpe es de un frío cortante, y cada uno la agrieta un poco más."),
    "MT_Ring_Signet": (
        "Sello del Guardián de Runas",
        "El sello de una orden de escribas de runas, con un diamante en el centro. No lanza nada por sí mismo, pero las runas engastadas en él responden con más fuerza."),
    "MT_Ring_Sunstone": (
        "Piedra Solar",
        "Un topacio que bebió la luz del mediodía durante cien veranos, rodeado de rayos dorados. Ponte al sol y te devuelve esa luz."),
    "MT_Bracer_Dragonscale": (
        "Brazal de Escamas de Dragón",
        "Escamas mudadas por un dragón rojo, remachadas en oro alrededor de un rubí como una brasa. El fuego no hace presa en quien las lleva."),
    "MT_Necklace_Feather_Charm": (
        "Amuleto de Pluma",
        "Una pluma de grifo atada con hilo de plata. Quien lo lleva desciende tan suave como ella descendía."),
}

KIT_NAME = "Kit de Tallado"

_missing = []


def missing():
    """The English texts that had no translation, for a warning."""
    return sorted(set(_missing))


def _get(table, key, fallback):
    if key in table:
        return table[key]
    _missing.append(str(key))
    return fallback


def article(gender):
    return "un" if gender == "m" else "una"


def join(parts):
    """"a y b", "a, b y c" (no comma before "y" in Spanish)."""
    if len(parts) <= 1:
        return "".join(parts)
    return ", ".join(parts[:-1]) + " y " + parts[-1]


def sentence(text):
    return text[0].upper() + text[1:] if text else text


def gem_name(gem_id):
    return _get(GEMS, gem_id, (gem_id, "m"))


def piece_name(jewelry_type, material_id, gem_id, style_id):
    """"Gran Anillo de Oro con Rubí"."""
    noun, gender, _ = _get(TYPES, jewelry_type,
                           (jewelry_type, "m", jewelry_type.lower()))
    words = []
    if style_id in STYLES_BEFORE:
        words.append(STYLES_BEFORE[style_id])
    words.append(noun)
    if style_id in STYLES_AFTER:
        words.append(STYLES_AFTER[style_id][gender])
    metal = _get(MATERIALS, material_id, material_id.lower())
    words.append("de " + metal[0].upper() + metal[1:])
    if gem_id:
        words.append("con " + gem_name(gem_id)[0])
    return " ".join(words)


def piece_description(jewelry_type, material_id, gem_id):
    """"Un anillo de oro engastado con un rubí."."""
    _, gender, lower = _get(TYPES, jewelry_type,
                            (jewelry_type, "m", jewelry_type.lower()))
    text = (f"{sentence(article(gender))} {lower} de "
            f"{_get(MATERIALS, material_id, material_id.lower())}")
    if gem_id:
        name, gem_gender = gem_name(gem_id)
        set_word = "engastado" if gender == "m" else "engastada"
        text += f" {set_word} con {article(gem_gender)} {name.lower()}"
    return text + "."


def element(e, form=0):
    return _get(ELEMENTS, e, (e.lower(), "a " + e.lower(),
                              "de " + e.lower()))[form]


def describe_rolls(rolls):
    """A gem's element rolls in a few words, as describe_rolls in
    generate_jewelry.py: "resistencia al fuego y Quemadura al
    golpear"."""
    groups, extras, penalty = {}, [], ""
    for r in rolls:
        kind, e = r["Kind"], r.get("Element")
        if kind == "Crit":
            extras.append("probabilidad de golpe crítico")
        elif kind == "OnHit":
            status = r.get("Effect", e)
            extras.append(f"{_get(STATUSES, status, status)} al golpear")
        elif kind == "Resistance" and r["Max"] < 0:
            penalty = ", pero menos resistencia a todos los elementos"
        elif kind == "Damage":
            extras.insert(0, f"daño {element(e, 2)} añadido a los golpes")
        else:
            groups.setdefault(e, []).append(kind)
    parts = []
    for e, kinds in groups.items():
        words = []
        for k in kinds:
            if k == "Resistance":
                words.append(f"resistencia {element(e, 1)}")
            else:
                words.append(f"{k.lower()} {element(e, 2)}")
        parts.append(join(words))
    return join(parts + extras) + penalty


def cut_powers(gem, cut):
    """What a cut of this gem gives set in jewelry (cut_powers in
    generate_jewelry.py, in Spanish)."""
    rolls = gem.get("Elements", [])
    if cut == "Flawed":
        weak = gem.get("Weakness")
        if not weak:
            return "Sin poderes elementales."
        return ("Sin poderes elementales, y puede traer una debilidad "
                f"{element(weak, 1)}.")
    if cut == "Fine":
        kept = [r for r in rolls if r["Kind"] not in ("OnHit", "Crit")]
        if not kept:
            return ""
        return sentence(describe_rolls(kept)) + "; a media potencia."
    text = sentence(describe_rolls(rolls))
    if cut == "Perfect" and gem.get("Bonus"):
        return (f"{text}; a plena potencia, y probabilidad de "
                f"{describe_rolls(gem['Bonus'])}.")
    return f"{text}."


def entries(pieces, spells, types, gems, named, recipe_quantity,
            kit_uses, cuts):
    """The lines of the es-ES generated block (arguments as
    lang_pt_br.entries)."""
    out = []
    for iid, jewelry_type, material_id, gem_id, style_id in pieces:
        out.append(f"items.{iid}.name="
                   + piece_name(jewelry_type, material_id, gem_id,
                                style_id))
        out.append(f"items.{iid}.description="
                   + piece_description(jewelry_type, material_id, gem_id))
    for piece in named:
        nid = piece["Id"]
        name, lore = _get(NAMED, nid, (piece["Name"], piece.get("Lore", "")))
        out.append(f"items.{nid}.name={name}")
        out.append(f"items.{nid}.description={lore}")
        out.append(f"items.{nid}.lore={lore}")
    for spell_id, spell in spells.items():
        sid = f"MT_Scroll_{spell_id}"
        level = spell.get("Level", 1)
        name = spell_name(spell_id, spell)
        out.append(f"items.{sid}.name=Pergamino de Hechizo: {name}")
        out.append(f"items.{sid}.description=Hechizo de nivel {level}. "
                   "Haz clic derecho y elige una joya que imbuir. "
                   "Necesita una joya de nivel de hechizo "
                   f"{level} o más, todavía sin hechizo.")
    for jewelry_type in types:
        noun, gender, lower = _get(TYPES, jewelry_type,
                                   (jewelry_type, "m", jewelry_type.lower()))
        rid = f"MT_Recipe_{jewelry_type}"
        out.append(f"items.{rid}.name=Receta de {noun}")
        out.append(f"items.{rid}.description=Necesaria para fabricar "
                   f"{article(gender)} {lower} en una Mesa de Trabajo, "
                   f"con {recipe_quantity} lingotes de cobre, plata u "
                   "oro. Cada fabricación gasta una.")
    for gem_id, gem in gems.items():
        name, gender = gem_name(gem_id)
        for cut, _, _, share in cuts:
            gid = f"MT_Gem_{gem_id}_{cut}"
            adjective = CUTS[cut][0 if gender == "m" else 1]
            powers = cut_powers(gem, cut)
            set_word = "Engastado" if gender == "m" else "Engastada"
            out.append(f"items.{gid}.name={name} {adjective}")
            out.append(f"items.{gid}.description={sentence(article(gender))} "
                       f"{name.lower()} "
                       f"de talla {CUTS[cut][2]}. "
                       + (powers + " " if powers else "")
                       + f"{set_word} en una joya, añade {share} de la "
                       "carga, las recargas y las mejoras de runa de la "
                       "gema. Haz clic derecho para elegir la joya donde "
                       "engastarla.")
    out.append(f"items.MT_Gem_Cutters_Kit.name={KIT_NAME}")
    out.append("items.MT_Gem_Cutters_Kit.description=Haz clic derecho "
               "para tallar las gemas en bruto que llevas. Las mejores "
               "tallas llegan con tu nivel de tallado; las gemas más "
               "difíciles exigen un nivel más alto, y una talla al límite "
               "de tu habilidad puede romper la gema. "
               f"{kit_uses} usos.")
    for spell_id, spell in spells.items():
        out.append(f"magictreasures.spells.{spell_id}.name="
                   + spell_name(spell_id, spell))
    return out


def spell_name(spell_id, spell):
    english = spell.get("Name", spell_id.replace("_", " "))
    return _get(SPELLS, english, english)
