import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-09"; D="days/"+DATE; TAG="S02 • EP. 03"
PLATEAU="wide green Zimbabwean plateau with granite kopjes and msasa trees, golden hour"
DROUGHT="dry cracked riverbed of the Limpopo valley under a harsh sun, dead grass"
MHILL="flat-topped sandstone hill of Mapungubwe rising above the Limpopo valley, golden hour"
MIGR="medieval southern African families walking north across the savanna with cattle and belongings, dusty sunset"
CATTLE="herd of cattle on a green southern African plateau at sunrise, medieval herders"
RAIN="heavy rain clouds over a green plateau with granite hills, southern Africa"
GRANITE="huge rounded granite boulders and exfoliating rock sheets on a hill, Zimbabwe"
HILL="Hill Complex of Great Zimbabwe, stone walls built among huge granite boulders on a hilltop, morning mist"
ENCL="aerial view of the Great Enclosure of Great Zimbabwe, elliptical stone walls among green trees"
GOLDMINE="medieval southern African miners digging a narrow shaft into a hillside for gold ore, firelight"
GOLD="small gold beads and gold wire ornaments on a cloth, close up, warm light"
KING="medieval southern African king in leopard skin and gold ornaments on a hilltop, attendants around him"
TRADERS="Swahili traders in white robes meeting southern African traders on a riverbank, cloth and gold"
COAST="Swahili dhow ship sailing along the East African coast, medieval era, turquoise sea"
MAP="old map of southern Africa with the Zambezi and Limpopo rivers, candlelight"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
TSETSE="close up of a tsetse fly on a leaf, macro, natural light"
FIELDS="medieval southern African women hoeing fields of sorghum on a green hillside"
EP=[
seg("A whole kingdom picked up and moved north. Its cattle, its trade, its power. Within a few generations, the greatest city in southern Africa rose in its new home.",[MIGR,ENCL],"wind",["kingdom","north","greatest"]),
seg("Why did they leave the Limpopo? And why there, on the Zimbabwe plateau? The answer is a lesson in how climate, cattle and gold can shape history.",[DROUGHT,PLATEAU],"fire",["leave","climate","gold"]),
seg("Last episode, we saw Mapungubwe abandoned around 1290, and its golden rhino buried on the hill. Today, we follow the people who left.",[MHILL,MIGR],"wind",["Mapungubwe","1290","left"],"ACT ONE • THE PUSH"),
seg("First, let us be honest about the evidence. Nobody wrote down why Mapungubwe was abandoned. We have archaeology, climate data, and careful reasoning. This is reconstruction, not a diary.",[SCHOL,MAP],"fire",["honest","archaeology","reconstruction"]),
seg("Here is what the climate research suggests. Around the late twelve hundreds, the Limpopo valley seems to have become cooler and drier.",[DROUGHT,RAIN],"fire",["climate","cooler","drier"]),
seg("Researchers have pointed to evidence from tree rings, lake sediments, and cave formations in the wider region. The signal is debated in its details, but many see a real shift.",[SCHOL,GRANITE],"fire",["tree","sediments","debated"]),
seg("For a farming society in a hot valley, a small drop in rainfall is enormous. Sorghum and millet fail. Grazing shrinks. Cattle weaken.",[FIELDS,DROUGHT],"wind",["rainfall","fail","cattle"]),
seg("And cattle were not just food. They were wealth, status, and the currency of marriage. A herd dying was like a bank collapsing.",[CATTLE,KING],"fire",["wealth","marriage","bank"]),
seg("Remember too that Mapungubwe's kings may have claimed power over rain. When the rains failed, so did the case for their rule.",[KING,DROUGHT],"fire",["rain","failed","rule"]),
seg("So there was a push. Now, the pull. Why the Zimbabwe plateau?",[MIGR,PLATEAU],"wind",["push","pull","plateau"],"ACT TWO • THE PULL"),
seg("Reason one: rain. The plateau sits higher, around a thousand metres or more above sea level, and generally receives more reliable rainfall than the Limpopo lowlands.",[RAIN,PLATEAU],"wind",["rain","higher","reliable"]),
seg("Reason two: grazing. Higher ground is cooler, and in many areas freer of the tsetse fly, which carries a disease deadly to cattle.",[CATTLE,TSETSE],"wind",["grazing","tsetse","cattle"]),
seg("Herders knew exactly where tsetse lived and where it did not. Moving cattle to safe pastures, sometimes seasonally, was an ancient skill.",[CATTLE,PLATEAU],"fire",["herders","safe","pastures"]),
seg("Reason three: gold. The Zimbabwe plateau is rich in gold-bearing rock. Hundreds of ancient mine workings have been found across the region.",[GOLDMINE,GOLD],"wind",["gold","rock","mine"]),
seg("Miners followed gold veins into the hillsides, sometimes digging narrow shafts and trenches, crushing the ore, and washing out the gold.",[GOLDMINE,GOLD],"wind",["veins","shafts","washing"]),
seg("Whoever controlled the gold could control the trade with the coast, and whoever controlled the trade could afford a royal court.",[TRADERS,KING],"fire",["controlled","trade","court"]),
seg("Reason four: stone. The plateau is covered in granite hills, and granite naturally splits into flat sheets as it heats and cools. Perfect building blocks, provided by nature.",[GRANITE,HILL],"wind",["granite","splits","blocks"]),
seg("Put it together. Better rain, better grazing, more gold, and an endless supply of stone. The plateau was the obvious place to build a capital.",[PLATEAU,ENCL],"fire",["rain","gold","stone"]),
seg("Settlement at Great Zimbabwe had actually begun earlier, perhaps from the eleven hundreds. But after about 1300, it grew rapidly into a major centre.",[HILL,ENCL],"wind",["earlier","1300","grew"],"ACT THREE • THE RISE"),
seg("Archaeologists see continuity between Mapungubwe and Great Zimbabwe: the idea of a ruler set apart on a hill, the use of stone walls to mark elite space, and the gold trade.",[HILL,MHILL],"fire",["continuity","hill","walls"]),
seg("In a sense, Great Zimbabwe was Mapungubwe's idea of kingship, rebuilt bigger, in a better place, with better materials.",[ENCL,KING],"fire",["kingship","bigger","better"]),
seg("And the trade followed. Gold now flowed from the plateau toward the coast, through river valleys and trading towns, to the Swahili port of Sofala.",[TRADERS,COAST],"wind",["trade","Sofala","coast"]),
seg("From Sofala, gold went north by sea to Kilwa, one of the richest cities on the East African coast. We will visit Kilwa later this season.",[COAST,MAP],"wind",["Sofala","Kilwa","richest"]),
seg("Was the move peaceful? We do not know. Some historians imagine gradual migration and intermarriage. Others suspect competition between rival groups. The evidence does not settle it.",[MIGR,SCHOL],"fire",["peaceful","gradual","rival"],"ACT FOUR • THE LESSONS"),
seg("What we do know is that the move worked. For about one hundred and fifty years, Great Zimbabwe was the dominant power on the plateau.",[ENCL,PLATEAU],"wind",["worked","hundred","dominant"]),
seg("And the story has a modern echo. Climate shifts, failing harvests, and people moving to where life is possible. That is not only ancient history.",[DROUGHT,MIGR],"fire",["climate","harvests","moving"]),
seg("Mapungubwe did not fail because its people were weak. It ended because they adapted. Leaving was a decision, and it built something greater.",[MHILL,ENCL],"fire",["adapted","leaving","greater"]),
seg("Next episode, we go inside the Great Enclosure, to its most mysterious feature: a solid stone tower with no door and no stairs.",[ENCL,HILL],"wind",["tower","door","stairs"],"NEXT • THE TOWER WITH NO DOOR"),
seg("For now, one question. If the rains failed for years where you live, would you stay and endure, or pack up and start again somewhere new?",[DROUGHT,MIGR],"fire",["rains","stay","again"]),
]
adds=[(4,seg("Many researchers point to the late twelve hundreds as a turning point, when the valley's farms could no longer support a royal town.",[DROUGHT,FIELDS],"fire",["turning","farms","royal"])),
(9,seg("Picture a king who promises rain at the annual ceremony, and then watches the sky stay empty, year after year. Every dry season weakens his grip.",[KING,DROUGHT],"wind",["promises","empty","grip"])),
(14,seg("A disease called nagana, carried by tsetse, could wipe out herds. Avoiding tsetse country was a matter of survival for any cattle-based society.",[TSETSE,CATTLE],"fire",["nagana","herds","survival"])),
(19,seg("Fire was the builders' tool. They lit fires on the granite, let the rock heat up, then poured on water or let it cool, and the outer layer split away in slabs.",[GRANITE,HILL],"wind",["fire","heat","slabs"])),
(25,seg("Gold was not the only export. Ivory, and perhaps copper and other goods, also went to the coast, while beads, cloth and luxury goods came inland.",[TRADERS,GOLD],"fire",["ivory","copper","beads"])),
(28,seg("Population estimates for Great Zimbabwe at its height vary widely, from a few thousand to more than ten thousand. Whatever the number, it was the largest town in the region.",[ENCL,PLATEAU],"fire",["estimates","thousand","largest"])),
(26,seg("The same pattern, a stone-walled royal centre and a gold economy, would later spread to many smaller sites across the plateau. Archaeologists call them zimbabwes.",[HILL,PLATEAU],"wind",["pattern","smaller","zimbabwes"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(i,sg)
R1=[
seg("Around 1290, a gold kingdom on the Limpopo was abandoned, and power moved north.",[MHILL,MIGR],"wind",["1290","abandoned","north"]),
seg("Mapungubwe's valley seems to have become cooler and drier, making farming and cattle herding harder.",[DROUGHT,CATTLE],"wind",["cooler","drier","cattle"]),
seg("The Zimbabwe plateau had better rain, safer grazing, rich gold, and granite for building.",[PLATEAU,GRANITE],"fire",["rain","gold","granite"]),
seg("Within a few generations, Great Zimbabwe became the greatest city in southern Africa.",[ENCL,HILL],"wind",["generations","greatest"]),
seg("The idea of a king on a hill came with them.",[HILL,KING],"fire",["king","hill"]),
seg("Researchers debate the details, but climate clearly played a role.",[SCHOL,DROUGHT],"fire",["debate","climate"]),
seg("Gold then flowed from the new capital toward the Swahili coast.",[TRADERS,COAST],"wind",["gold","Swahili"]),
seg("Full story in Season Two, Episode Three. Would you stay, or move?",[MIGR,PLATEAU],"fire",["stay","move"]),
]
R2=[
seg("A tiny fly helped decide where southern Africa's greatest city was built.",[TSETSE,ENCL],"wind",["fly","greatest","city"]),
seg("The tsetse fly carries a disease deadly to cattle, called nagana.",[TSETSE,CATTLE],"wind",["tsetse","nagana"]),
seg("Cattle were wealth, status and the currency of marriage on the plateau.",[CATTLE,KING],"fire",["wealth","marriage"]),
seg("Cooler, higher ground had fewer tsetse, so herders moved their cattle there.",[PLATEAU,CATTLE],"wind",["higher","fewer"]),
seg("The Zimbabwe plateau offered safe grazing, and Great Zimbabwe rose on it.",[PLATEAU,ENCL],"fire",["safe","grazing"]),
seg("Herders knew exactly which valleys to avoid, generations before science named the fly.",[CATTLE,TSETSE],"fire",["herders","valleys"]),
seg("Without that fly, the map of power in southern Africa might look very different.",[MAP,TSETSE],"wind",["map","power"]),
seg("Full story in Season Two, Episode Three. How much of history is decided by nature?",[TSETSE,PLATEAU],"fire",["history","nature"]),
]
R3=[
seg("The builders of Great Zimbabwe used fire to cut stone.",[GRANITE,HILL],"wind",["fire","cut","stone"]),
seg("Granite on the plateau naturally splits into flat sheets as it heats and cools.",[GRANITE,GRANITE],"wind",["granite","splits"]),
seg("Builders lit fires on the rock, then let it cool, and the outer layer peeled away in slabs.",[GRANITE,HILL],"fire",["fires","slabs"]),
seg("They shaped those slabs into blocks and stacked them without mortar.",[ENCL,GRANITE],"wind",["blocks","mortar"]),
seg("Nearly a million blocks went into the site over several centuries.",[ENCL,HILL],"fire",["million","centuries"]),
seg("The plateau's hills were a quarry provided by nature.",[GRANITE,PLATEAU],"wind",["quarry","nature"]),
seg("Some of the walls still stand more than ten metres high, eight centuries later.",[ENCL,GRANITE],"wind",["ten","metres","centuries"]),
seg("Full story in Season Two, Episode Three. Could you build a city with only fire and stone?",[GRANITE,ENCL],"fire",["fire","stone"]),
]
H=["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#Mapungubwe","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Why Mapungubwe's Kings Moved North to Build Great Zimbabwe | S02 EP03",
 "Around 1290, the gold kingdom of Mapungubwe was abandoned. Power moved north to the Zimbabwe plateau, with better rain, safer grazing, rich gold and granite for building. Within generations, Great Zimbabwe rose.\n\nThe Stone City • Season 2, Episode 3: Why the Kings Moved.\nDocumented: archaeology of Mapungubwe and Great Zimbabwe, ancient gold workings. Debated: the exact role of climate, and whether the move was peaceful.\n\nIf the rains failed for years where you live, would you stay or start again somewhere new?",H,
 "Hundreds of ancient gold workings have been recorded across the Zimbabwe plateau. Episode 4: the tower with no door inside the Great Enclosure."),
"R1":m(DATE,"R1","From Mapungubwe to Great Zimbabwe: Why a Gold Kingdom Moved North | S02 EP03",
 "How climate, cattle and gold moved power north around 1300.\nDocumented: archaeology. Debated: climate's exact role."+"\n\nWould you stay, or move?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#Mapungubwe"],
 "Archaeologists see continuity in kingship ideas between Mapungubwe and Great Zimbabwe. Full story: S02 EP03."),
"R2":m(DATE,"R2","How the Tsetse Fly Helped Decide Where Great Zimbabwe Was Built | S02 EP03",
 "Cattle, disease and the choice of the Zimbabwe plateau.\nDocumented: tsetse and cattle ecology; archaeology of the plateau."+"\n\nHow much of history is decided by nature?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#Environment"],
 "Cattle were central to wealth and marriage across southern African societies. Full story: S02 EP03."),
"R3":m(DATE,"R3","Fire and Granite: How Great Zimbabwe's Builders Cut Their Stone | S02 EP03",
 "Using heat to split granite into building blocks on the Zimbabwe plateau.\nDocumented: archaeological study of the stonework."+"\n\nCould you build a city with only fire and stone?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#AncientEngineering"],
 "Granite exfoliation, rock peeling in sheets, happens naturally on the plateau and builders used it. Full story: S02 EP03."),
}
write(D,TAG,"S02E03",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
