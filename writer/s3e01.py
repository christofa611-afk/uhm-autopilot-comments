import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-21"; D="days/"+DATE; TAG="S03 • EP. 01"
LAGOS="the harbour of Lagos in southern Portugal in the fifteenth century, small caravels at anchor, morning haze"
CARAVEL="fifteenth century Portuguese caravel with lateen sails at sea, distant view, golden light"
HENRY="fifteenth century Portuguese prince in a dark hat and robes looking out over the sea from a cliff"
ZURARA="fifteenth century Portuguese chronicler writing in a large book by candlelight, monastery library"
CHRONICLE="old illuminated manuscript page with Portuguese text, close up, candlelight"
SAGRES="windswept cliffs of Cape St Vincent and Sagres in Portugal, Atlantic waves, dramatic sky"
COAST="desert coastline of West Africa near the Sahara, low cliffs and pale sand, fifteenth century ships far offshore"
ARGUIN="small island bay off the coast of Mauritania with a distant caravel, calm water"
MERCHANTS="fifteenth century Portuguese merchants counting coins and signing papers at a table"
COURT="fifteenth century Portuguese royal court hall, nobles in rich robes"
MAP="fifteenth century portolan chart of the African Atlantic coast, candlelight"
CAPE="Cape Bojador, a low headland on the Western Sahara coast with rough surf, haze"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
CROWD="fifteenth century Portuguese townspeople gathered at a harbour watching ships arrive, distant view"
SUGAR="fifteenth century sugar cane fields on Madeira island, terraces and mountains"
GOLD="West African gold dust and small gold ornaments on a cloth, warm light"
CHURCH="small fifteenth century Portuguese church by the harbour, bells, evening"
EP=[
seg("On a summer morning in 1444, ships arrived in the Portuguese harbour of Lagos carrying more than two hundred people taken from the coast of West Africa. A royal chronicler was there. What he wrote still unsettles readers today.",[LAGOS,ZURARA],"wind",["1444","Lagos","chronicler"]),
seg("This season, we follow how the Atlantic slave trade began. Not through its cruelty, but through the decisions, documents, contracts and money that built it, and the people who resisted.",[CHRONICLE,MAP],"fire",["decisions","contracts","resisted"]),
seg("A note before we start. This is a hard subject. We will treat it with respect, we will use the words enslaved people, and we will rely on documented sources.",[SCHOL,CHRONICLE],"fire",["respect","enslaved","sources"],"SEASON 3 • THE CONTRACT"),
seg("Our main source for 1444 is Gomes Eanes de Zurara, royal chronicler of Portugal. He finished his Chronicle of the Discovery and Conquest of Guinea around 1453, written to honour Prince Henry.",[ZURARA,HENRY],"wind",["Zurara","Chronicle","Henry"],"ACT ONE • THE PRINCE"),
seg("Prince Henry of Portugal, later called Henry the Navigator, sponsored voyages down the African coast from the 1420s. He rarely sailed himself. He organised, funded and took a share of the profits.",[HENRY,SAGRES],"fire",["Henry","sponsored","profits"]),
seg("Why push south? Several reasons. To find the source of West African gold, which reached Europe through Saharan caravans. To find Christian allies. To outflank Muslim powers in North Africa. And to make money.",[GOLD,MAP],"wind",["gold","allies","money"]),
seg("For years, captains turned back at Cape Bojador, a dangerous headland feared by sailors. In 1434, Gil Eanes finally sailed past it. The coast beyond was open.",[CAPE,CARAVEL],"fire",["Bojador","1434","open"]),
seg("At first, the voyages brought back little of value: seal skins, some gold. The expeditions were expensive. Investors and the prince wanted returns.",[CARAVEL,MERCHANTS],"wind",["little","expensive","returns"],"ACT TWO • THE SHIFT"),
seg("In 1441, a young captain named Antão Gonçalves brought back a small number of captives from the Saharan coast. Zurara presents it as a triumph. Others saw an opportunity.",[CARAVEL,COAST],"fire",["1441","captives","opportunity"]),
seg("Notice what changes here. The voyages had been about exploration and gold. Now, a new idea of profit was forming, one that treated people as cargo.",[MAP,MERCHANTS],"fire",["changes","profit","cargo"]),
seg("By 1444, a group of investors in Lagos formed a company and gained the prince's licence for an expedition. Its leader was Lançarote de Freitas, a royal official.",[MERCHANTS,LAGOS],"wind",["investors","licence","Lançarote"]),
seg("The expedition raided communities around the islands of the Arguin bay, on the coast of present-day Mauritania. They returned to Lagos in August 1444.",[ARGUIN,CARAVEL],"fire",["raided","Arguin","August"]),
seg("What happened next is the scene Zurara describes. The captives were brought to a field outside the town to be divided among the investors and the prince, who took his royal fifth.",[CROWD,HENRY],"wind",["field","divided","fifth"],"ACT THREE • THE CHRONICLE"),
seg("Zurara does something unusual for a royal chronicler. He pauses. He writes that he wept, and asks God why such suffering must happen. He describes families being separated, and the townspeople's pity.",[ZURARA,CHRONICLE],"fire",["pauses","wept","separated"]),
seg("And then he justifies it. He argues that the captives' souls would be saved through Christian conversion, and that they would be better off in Portugal. Pity and profit sit side by side on the same page.",[CHRONICLE,CHURCH],"wind",["justifies","conversion","profit"]),
seg("That is the heart of this season's story. The trade was not built by people who felt nothing. It was built by people who felt something, and found reasons to continue.",[ZURARA,MERCHANTS],"fire",["felt","reasons","continue"]),
seg("Historians mark 1444 as an early turning point. Before it, Portuguese raids took small numbers. After it, the business was organised, licensed and taxed.",[SCHOL,MAP],"wind",["turning","licensed","taxed"],"ACT FOUR • THE BUSINESS"),
seg("The people taken came from Sanhaja Berber and Black African communities of the Saharan coast and the Senegal region. Zurara's own words show how quickly Europeans began to sort people by skin colour.",[COAST,CHRONICLE],"fire",["Sanhaja","Senegal","colour"]),
seg("Raiding was dangerous and often failed. Within a few years, the Portuguese shifted to trading with African rulers and merchants instead. In 1445, a trading post was set up at Arguin.",[ARGUIN,MERCHANTS],"fire",["dangerous","trading","Arguin"]),
seg("That shift matters. It turned violence at the edges into a commercial system that depended on agreements, and on African and European elites who profited from it.",[MERCHANTS,MAP],"wind",["shift","commercial","elites"]),
seg("African rulers who sold captives did so for their own reasons: war, politics, and trade goods like horses and cloth. That part of the story is complex, and we will return to it.",[MERCHANTS,COAST],"wind",["rulers","reasons","complex"]),
seg("And the system needed a justification larger than a chronicler's argument. It needed authority, the kind only the Church could give.",[CHURCH,COURT],"fire",["justification","authority","Church"]),
seg("Next episode, the Pope issues documents that will give Portugal permission to take lands and people across Africa. Faith becomes a licence.",[CHRONICLE,CHURCH],"wind",["Pope","permission","licence"],"NEXT • THE PAPAL BULLS"),
seg("For now, one question. If you saw something wrong and wrote that you wept, but still argued it was justified, what does that tell us about how great wrongs begin?",[ZURARA,LAGOS],"fire",["wrong","justified","begin"]),
]
adds=[(4,seg("Zurara was writing to praise his patron, so we read him carefully. But he was also close to the events, and some of his descriptions are unusually frank.",[ZURARA,SCHOL],"fire",["praise","carefully","frank"])),
(9,seg("Portugal had already used enslaved labour on a smaller scale, including captives from wars in North Africa and the Canary Islands. The Atlantic trade grew out of existing practices in the Mediterranean world.",[MAP,COURT],"wind",["smaller","Canary","Mediterranean"])),
(14,seg("Lagos was a busy southern port, close to Prince Henry's base at Sagres. Its merchants were eager for a share in the new voyages.",[LAGOS,SAGRES],"fire",["port","Sagres","eager"])),
(19,seg("He names no individuals among the captives. We do not know their names, their villages or their languages. That silence is part of the record too.",[CHRONICLE,COAST],"wind",["names","villages","silence"])),
(24,seg("By the 1450s, hundreds of people a year were being carried from the coast to Portugal. Many were put to work in households, fields, and later on the sugar islands of the Atlantic.",[CARAVEL,SUGAR],"fire",["1450s","hundreds","sugar"])),
(27,seg("Prince Henry is still celebrated as a hero of exploration. Historians today give a fuller picture: he was both a patron of navigation and an early organiser of this trade.",[HENRY,SCHOL],"wind",["celebrated","fuller","organiser"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("In 1444, a royal chronicler watched a scene in a Portuguese harbour that he could not forget.",[LAGOS,ZURARA],"wind",["1444","chronicler"]),
seg("Ships arrived in Lagos carrying more than two hundred people taken from West Africa.",[CARAVEL,LAGOS],"fire",["Lagos","two hundred"]),
seg("Gomes Eanes de Zurara wrote that he wept at the separation of families.",[ZURARA,CHRONICLE],"wind",["Zurara","wept"]),
seg("Then he argued it was justified, because the captives would be converted.",[CHRONICLE,CHURCH],"fire",["justified","converted"]),
seg("Pity and profit sat side by side on the same page.",[CHRONICLE,MERCHANTS],"wind",["pity","profit"]),
seg("Historians see 1444 as an early turning point in the Atlantic slave trade.",[SCHOL,MAP],"fire",["turning","Atlantic"]),
seg("We do not know a single name of those brought ashore.",[COAST,CHRONICLE],"wind",["name","ashore"]),
seg("Full story in Season Three, Episode One. How do great wrongs begin?",[ZURARA,LAGOS],"fire",["wrongs","begin"]),
]
R2=[
seg("Prince Henry the Navigator is remembered as a hero of exploration.",[HENRY,SAGRES],"wind",["Henry","exploration"]),
seg("He rarely sailed. He funded voyages down the African coast and took a share of the profits.",[HENRY,CARAVEL],"fire",["funded","profits"]),
seg("When early voyages earned little, investors wanted returns.",[MERCHANTS,CARAVEL],"wind",["little","returns"]),
seg("In 1444, his licence backed an expedition that brought captives to Lagos.",[LAGOS,CARAVEL],"fire",["1444","licence"]),
seg("The prince received a royal fifth of what was taken.",[HENRY,CHRONICLE],"wind",["royal","fifth"]),
seg("Historians now see him as both a patron of navigation and an early organiser of the trade.",[SCHOL,HENRY],"fire",["patron","organiser"]),
seg("Both things are true at once.",[HENRY,MAP],"wind",["both","true"]),
seg("Full story in Season Three, Episode One. How should we remember complicated heroes?",[HENRY,SCHOL],"fire",["remember","heroes"]),
]
R3=[
seg("Why did Portuguese ships push down the coast of Africa in the 1400s?",[CARAVEL,MAP],"wind",["Portuguese","1400s"]),
seg("Gold was the first reason. West African gold reached Europe through Saharan caravans.",[GOLD,COAST],"fire",["gold","caravans"]),
seg("Sailing around the desert could cut out the middlemen.",[CARAVEL,COAST],"wind",["desert","middlemen"]),
seg("For years, sailors feared Cape Bojador, until Gil Eanes passed it in 1434.",[CAPE,CARAVEL],"fire",["Bojador","1434"]),
seg("Early voyages brought back little: seal skins and some gold.",[CARAVEL,MERCHANTS],"wind",["little","seal"]),
seg("Then, in the 1440s, the search for profit took a darker turn.",[MAP,LAGOS],"fire",["1440s","darker"]),
seg("Exploration and exploitation began on the same ships.",[CARAVEL,SCHOL],"wind",["exploration","exploitation"]),
seg("Full story in Season Three, Episode One. When does exploring become taking?",[CARAVEL,COAST],"fire",["exploring","taking"]),
]
H=["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#HistoricalMystery","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Lagos, 1444: The Day a Portuguese Chronicler Wept, Then Justified It | S03 EP01",
 "In August 1444, ships arrived at Lagos in Portugal with more than two hundred people taken from the West African coast. The royal chronicler Zurara wrote that he wept, and then argued it was justified. Historians see it as an early turning point in the Atlantic slave trade.\n\nThe Contract • Season 3, Episode 1: Lagos, 1444.\nDocumented: Zurara's Chronicle of Guinea (c.1453). Told through documents and decisions, with respect for those whose names were never recorded.\n\nWhat does it tell us when someone sees a wrong, weeps, and still calls it justified?",H,
 "This season tells how the Atlantic slave trade began, through its treaties, money and resistance. Episode 2: the papal bulls of 1452 and 1455."),
"R1":m(DATE,"R1","Zurara's Chronicle: The Portuguese Writer Who Wept in Lagos in 1444 | S03 EP01",
 "A royal chronicler's account of an early turning point in the Atlantic slave trade.\nDocumented: Zurara's Chronicle of Guinea."+"\n\nHow do great wrongs begin?",["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#HistoryDocumentary"],
 "None of the people brought to Lagos in 1444 are named in the record. Full story: S03 EP01."),
"R2":m(DATE,"R2","Henry the Navigator: Hero of Exploration and Early Organiser of the Trade | S03 EP01",
 "A fuller picture of Prince Henry of Portugal.\nDocumented: Zurara's chronicle and royal records."+"\n\nHow should we remember complicated heroes?",["#UntoldHistory","#AfricanHistory","#Portugal","#WhatReallyHappened"],
 "Prince Henry took a royal fifth of the 1444 expedition's returns. Full story: S03 EP01."),
"R3":m(DATE,"R3","Why Portuguese Ships Sailed Down the African Coast in the 1400s | S03 EP01",
 "Gold, Cape Bojador and the turn of the 1440s.\nDocumented: Portuguese chronicles."+"\n\nWhen does exploring become taking?",["#UntoldHistory","#AfricanHistory","#AgeOfExploration","#AtlanticHistory"],
 "Gil Eanes sailed past Cape Bojador in 1434. Full story: S03 EP01."),
}
write(D,TAG,"S03E01",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
