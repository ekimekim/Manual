
SINGLE = [None]
BODIES_WITH_SURFACE = ["Moho", "Eve", "Gilly", "Mun", "Minmus", "Duna", "Ike", "Dres", "Laythe", "Vall", "Tylo", "Bop", "Pol", "Eeloo"]
BODIES = BODIES_WITH_SURFACE + ["Jool"]
ALL_BODIES = BODIES + ["Kerbol", "Kerbin"]

LOCATIONS = {
	"Escape the atmosphere": SINGLE,
	"Rendezvous two vessels": SINGLE,
	"Dock two vessels": SINGLE,
	"Fly by {}": BODIES,
	"Gather scientific data from {}": ALL_BODIES,
	"Return from flying by {}": BODIES,
	"Enter {} orbit": ALL_BODIES,
	"EVA while in {} orbit": ALL_BODIES,
	"Return from {} orbit": ALL_BODIES,
	"Land on {}": BODIES_WITH_SURFACE,
	"Plant a flag on {}": BODIES_WITH_SURFACE + ["Kerbin"],
	"Return from landing on {}": BODIES_WITH_SURFACE,
	"Rendezvous with an asteroid": SINGLE,
	"EVA while near an asteroid": SINGLE,
	"Grab onto an asteroid": SINGLE,
	"Gather ore from an asteroid": SINGLE,
	"Drag a class-{} asteroid or larger into orbit around Kerbin": "ABCDE",
	"Gather {} science": range(50, 15001, 50),
}

VICTORY = "Gather 15000 science"

import json

data = []
for template, values in LOCATIONS.items():
	for value in values:
		location = {"name": template.format(value)}
		if location["name"] == VICTORY:
			location["victory"] = True
		data.append(location)

print(json.dumps({
	"$schema": "https://github.com/ManualForArchipelago/Manual/raw/main/schemas/Manual.locations.schema.json",
	"data": data,
}, indent=2))
