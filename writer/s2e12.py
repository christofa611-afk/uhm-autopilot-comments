import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-18"; D="days/"+DATE; TAG="S02 • EP. 12"
FLEET="Portuguese ships and boats sailing up a wide African river, soldiers in helmets aboard, 1571"
SOLDIERS="sixteenth century Portuguese soldiers in morion helmets marching through African bush in heat, exhausted"
BARRETO="sixteenth century Portuguese commander with beard and armour studying a map in a tent"
SENA="Portuguese trading post with a small wooden fort on the banks of the Zambezi river, sixteenth century"
FEVER="exhausted soldiers lying in the shade under a tent, sweating, sixteenth century camp, Africa"
HORSES="sick horses and oxen standing weakly in a riverside camp, flies, tsetse country"
SWAMP="humid green floodplain of the lower Zambezi with reeds and still water, haze"
WARRIORS="southern African warriors with shields and spears gathered on a hilltop, wide shot"
KING="southern African king in leopard skin and gold ornaments seated in his court, stern"
COURT="southern African royal court in a stockade of wooden poles, envoys kneeling"
GOLDMINE="southern African miners digging a narrow shaft into a hillside, firelight"
LISBON="Lisbon royal palace hall in the sixteenth century, nobles and courtiers"
SEBASTIAN="young Portuguese king in armour on a throne in a dark hall, sixteenth century"
JESUIT="Jesuit priest in black robe preaching to soldiers in a camp, sixteenth century"
SWAHILI="Swahili merchants in white robes on a riverbank, sixteenth century"
ZAMBEZI="the Zambezi River valley with green hills and a wide river, aerial view"
GRAVE="simple wooden crosses on a riverbank at sunset, Zambezi, quiet"
TREATY="Portuguese envoy and African chiefs negotiating under a large tree, sixteenth century"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="old sixteenth century Portuguese map of the African coast with compass roses, candlelight"
EP=[
seg("In 1571, Portugal sent an army to conquer the gold mines of Monomotapa. More than a thousand men went up the Zambezi. Most of them never came back, and the Mutapa army barely had to fight.",[FLEET,GRAVE],"wind",["1571","thousand","never"]),
seg("The enemy that defeated them was invisible. And it guarded the Zambezi valley better than any wall.",[SWAMP,FEVER],"fire",["invisible","guarded","wall"]),
seg("Last episode, the Jesuit Gonçalo da Silveira was killed at the Mutapa court in 1561. In Lisbon, his death became a reason for war.",[JESUIT,LISBON],"fire",["Silveira","1561","war"],"ACT ONE • THE PLAN"),
seg("Portugal's young king, Sebastião, approved an expedition. Its leader was Francisco Barreto, a former governor of Portuguese India and an experienced soldier.",[SEBASTIAN,BARRETO],"wind",["Sebastião","Barreto","governor"]),
seg("The official aims were to avenge Silveira and spread the faith. The practical aim was obvious: seize the gold mines and the silver mines rumoured to exist in the interior.",[GOLDMINE,MAP],"fire",["avenge","seize","rumoured"]),
seg("Notice the order of those words. Religion first, gold second. Historians generally read it the other way round.",[SCHOL,MAP],"fire",["order","religion","gold"]),
seg("The expedition left Lisbon in 1569, around a thousand soldiers, plus horses, cannons, and Jesuit priests. It reached Mozambique and, after delays, headed up the Zambezi in 1571.",[FLEET,LISBON],"wind",["1569","cannons","1571"]),
seg("It sounded formidable. European guns, armour, and horses against an African kingdom. Many in Lisbon expected an easy victory.",[SOLDIERS,WARRIORS],"fire",["formidable","guns","easy"],"ACT TWO • THE RIVER"),
seg("But the lower Zambezi valley is hot, humid, and low-lying. In the sixteenth century, it was full of mosquitoes carrying malaria, and tsetse flies carrying sleeping sickness for animals.",[SWAMP,FEVER],"wind",["humid","malaria","tsetse"]),
seg("Europeans had no immunity and no effective treatment. Men began falling sick soon after the march began.",[FEVER,SOLDIERS],"fire",["immunity","treatment","sick"]),
seg("The horses and oxen suffered too. Tsetse flies infected them, and the animals that were supposed to give the army its advantage weakened and died.",[HORSES,SWAMP],"wind",["horses","infected","advantage"]),
seg("Imagine the march. Days of heat that never broke, nights of mosquitoes, water that made men ill, and comrades shaking with fever in the boats beside you.",[SOLDIERS,FEVER],"wind",["heat","mosquitoes","fever"]),
seg("Local people knew this valley well. They farmed and traded there, and had their own ways of living with its seasons. The newcomers did not.",[ZAMBEZI,SWAHILI],"fire",["local","seasons","newcomers"]),
seg("Barreto camped at Sena, the Portuguese trading post on the river, to rest and gather supplies. The delay made things worse. More men sickened in the humid camp.",[SENA,FEVER],"fire",["Sena","delay","worse"]),
seg("Some soldiers deserted, and some of the priests urged the commander to push on quickly before the whole army sickened. Arguments in the camp grew bitter.",[BARRETO,JESUIT],"fire",["deserted","priests","bitter"]),
seg("At Sena, something ugly happened. The Jesuits on the expedition blamed local Muslim traders for Silveira's death, and Barreto turned against them. Many were driven out or killed.",[SENA,SWAHILI],"wind",["Jesuits","blamed","driven"],"ACT THREE • THE CAMPAIGN"),
seg("Historians see this as scapegoating. It also destroyed relationships with merchants who knew the routes and the region.",[SCHOL,SWAHILI],"fire",["scapegoating","merchants","routes"]),
seg("Then the army pushed inland. It fought local forces allied to the Mutapa, and Portuguese sources report victories, won with firearms. But each victory cost time, and time cost lives.",[SOLDIERS,WARRIORS],"wind",["inland","victories","lives"]),
seg("The Mutapa ruler sent envoys and negotiated. He did not need to win a battle. Every week of talks was another week of fever eating the Portuguese army.",[COURT,KING],"fire",["envoys","negotiated","fever"]),
seg("Barreto demanded terms: access to the mines, the expulsion of Muslim traders, and acceptance of missionaries. Some accounts say the Mutapa agreed to parts of this on paper.",[TREATY,BARRETO],"wind",["terms","mines","paper"]),
seg("But the mines were never handed over. The army was too sick to take them. In 1573, Barreto himself fell ill and died at Sena.",[FEVER,GRAVE],"fire",["never","sick","1573"]),
seg("His successor, Vasco Fernandes Homem, tried again from a different direction, through the highlands from Sofala. He reached some mining areas and found that the gold was mined in small amounts by local people, not in rich veins waiting to be seized.",[SOLDIERS,GOLDMINE],"wind",["Homem","highlands","small"],"ACT FOUR • THE AFTERMATH"),
seg("Local communities also resisted. Some hid their gold workings, some stopped mining while the soldiers were near, and some simply moved away. A mine with no miners produces nothing.",[GOLDMINE,WARRIORS],"wind",["resisted","hid","nothing"]),
seg("Homem's force also suffered from disease and hostile country. Eventually, it withdrew to the coast.",[SOLDIERS,FEVER],"fire",["disease","hostile","withdrew"]),
seg("The great gold dream evaporated. The expedition had cost huge sums and hundreds of lives, and gained almost nothing.",[GRAVE,MAP],"fire",["dream","sums","nothing"]),
seg("Portugal did not leave. It returned to trade, and to slower ways of gaining influence, through settlers, alliances with rival chiefs, and later treaties.",[TREATY,SENA],"wind",["trade","settlers","treaties"]),
seg("And the lesson of 1571 is a big one. Disease shaped African history as much as armies did. The same fevers that stopped Barreto would hold back European conquest of much of tropical Africa until the nineteenth century, when quinine changed the balance.",[SWAMP,SCHOL],"fire",["disease","fevers","quinine"]),
seg("It also shows the Mutapa court's skill. It did not try to fight European guns head-on. It bargained, delayed, and let geography do the work.",[KING,ZAMBEZI],"fire",["skill","bargained","geography"]),
seg("That is not weakness. That is strategy. Many stories of Africa and Europe forget it.",[KING,SCHOL],"wind",["weakness","strategy","forget"]),
seg("Next episode, a new power rises on the plateau, the Rozvi, led by a warrior king called Changamire Dombo, who will finally push the Portuguese back.",[WARRIORS,KING],"wind",["Rozvi","Changamire","Dombo"],"NEXT • THE ROZVI"),
seg("For now, one question. If the land itself defended you, would you still need an army?",[ZAMBEZI,WARRIORS],"fire",["land","defended","army"]),
]
adds=[(5,seg("Our sources are mostly Portuguese chronicles and Jesuit letters. They focus on the soldiers and priests, and say much less about the African side.",[SCHOL,JESUIT],"fire",["chronicles","soldiers","African"])),
(11,seg("Soldiers wore heavy armour and woollen clothes designed for European wars, not tropical river valleys.",[SOLDIERS,SWAMP],"wind",["armour","woollen","tropical"])),
(18,seg("This was a smart strategy. The Mutapa court understood that time and climate were its allies.",[KING,SWAMP],"fire",["strategy","time","allies"])),
(24,seg("Of the roughly one thousand men who set out, only a small fraction survived. Most were lost to disease, not to African spears.",[GRAVE,FEVER],"wind",["thousand","fraction","disease"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("In 1571, Portugal sent an army to seize the gold of Monomotapa.",[FLEET,GOLDMINE],"wind",["1571","gold"]),
seg("Around a thousand soldiers, with guns, horses and cannons, went up the Zambezi.",[FLEET,SOLDIERS],"fire",["thousand","Zambezi"]),
seg("Most never came back.",[GRAVE,SWAMP],"wind",["never","back"]),
seg("Malaria swept through the army, and tsetse flies killed the horses.",[FEVER,HORSES],"fire",["malaria","tsetse"]),
seg("The leader, Francisco Barreto, fell ill and died at Sena in 1573.",[BARRETO,GRAVE],"wind",["Barreto","1573"]),
seg("The Mutapa king negotiated and waited while fever did the rest.",[KING,COURT],"fire",["negotiated","fever"]),
seg("The gold mines were never taken.",[GOLDMINE,ZAMBEZI],"wind",["mines","never"]),
seg("Guns and armour meant nothing against mosquitoes.",[SOLDIERS,SWAMP],"wind",["guns","mosquitoes"]),
seg("Portuguese sources admit the army was beaten by the land.",[SCHOL,SWAMP],"fire",["admit","land"]),
seg("Full story in Season Two, Episode Twelve. Was disease Africa's greatest defender?",[SWAMP,WARRIORS],"fire",["disease","defender"]),
]
R2=[
seg("Portugal expected to find rich gold veins waiting to be seized in Monomotapa.",[GOLDMINE,MAP],"wind",["veins","seized"]),
seg("After the Barreto expedition collapsed, a second force pushed through the highlands.",[SOLDIERS,ZAMBEZI],"fire",["collapsed","highlands"]),
seg("It reached mining areas and found something disappointing.",[GOLDMINE,SOLDIERS],"wind",["mining","disappointing"]),
seg("The gold was dug in small amounts by local miners, in the dry season.",[GOLDMINE,GOLDMINE],"fire",["small","dry"]),
seg("There were no fabulous mines, only skilled people working hard.",[GOLDMINE,KING],"wind",["fabulous","skilled"]),
seg("The legend of Monomotapa's endless gold had been exaggerated.",[MAP,SCHOL],"fire",["legend","exaggerated"]),
seg("Without the people, the gold was worth little.",[GOLDMINE,COURT],"wind",["people","little"]),
seg("Local miners sometimes stopped work while soldiers were near.",[GOLDMINE,WARRIORS],"fire",["miners","soldiers"]),
seg("Full story in Season Two, Episode Twelve. How many wars were fought over legends?",[MAP,SOLDIERS],"fire",["wars","legends"]),
]
R3=[
seg("Why did Europeans take so long to conquer tropical Africa?",[SWAMP,MAP],"wind",["Europeans","tropical"]),
seg("A big part of the answer is disease.",[FEVER,SWAMP],"fire",["disease","answer"]),
seg("Malaria and sleeping sickness devastated European soldiers and their animals for centuries.",[FEVER,HORSES],"wind",["malaria","centuries"]),
seg("The 1571 Barreto expedition up the Zambezi lost most of its men to fever.",[FLEET,GRAVE],"fire",["1571","fever"]),
seg("Only in the nineteenth century did quinine, a medicine from tree bark, change the balance.",[SCHOL,MAP],"wind",["quinine","balance"]),
seg("Then the scramble for Africa accelerated.",[MAP,SOLDIERS],"fire",["scramble","accelerated"]),
seg("Medicine shaped empires as much as guns.",[SCHOL,SOLDIERS],"wind",["medicine","guns"]),
seg("The tropical valleys stayed largely in African hands for centuries.",[ZAMBEZI,WARRIORS],"fire",["valleys","hands"]),
seg("Full story in Season Two, Episode Twelve. What else in history did a tiny insect decide?",[SWAMP,FEVER],"fire",["insect","decide"]),
]
H=["#UntoldHistory","#AfricanHistory","#Mutapa","#Mozambique","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","The Barreto Expedition: Portugal's Army Sent to Seize Monomotapa's Gold | S02 EP12",
 "In 1571 around a thousand Portuguese soldiers went up the Zambezi to seize the gold mines of Monomotapa. Malaria and tsetse flies destroyed the army, the Mutapa king negotiated and waited, and the mines were never taken.\n\nThe Stone City • Season 2, Episode 12: The Barreto Expedition.\nDocumented: the expedition 1569-1573 and Barreto's death at Sena. Debated: casualty figures and what the Mutapa agreed to.\n\nIf the land itself defended you, would you still need an army?",H,
 "Disease held back European conquest of much of tropical Africa until quinine in the 19th century. Episode 13: the Rozvi and Changamire Dombo."),
"R1":m(DATE,"R1","A Thousand Soldiers Marched for Monomotapa's Gold. Most Never Returned | S02 EP12",
 "How malaria and tsetse flies stopped the 1571 Barreto expedition.\nDocumented: Portuguese chronicles."+"\n\nWas disease Africa's greatest defender?",["#UntoldHistory","#AfricanHistory","#Mutapa","#Mozambique"],
 "Francisco Barreto died at Sena in 1573. Full story: S02 EP12."),
"R2":m(DATE,"R2","Portugal Searched for Monomotapa's Legendary Gold Mines. What It Found | S02 EP12",
 "The truth behind the legend of endless African gold.\nDocumented: reports from the 1570s."+"\n\nHow many wars were fought over legends?",["#UntoldHistory","#AfricanHistory","#Mutapa","#MythBusting"],
 "Gold was mined in small amounts by local people in the dry season. Full story: S02 EP12."),
"R3":m(DATE,"R3","Why Europeans Took Centuries to Conquer Tropical Africa: Disease | S02 EP12",
 "Malaria, sleeping sickness and the long delay of conquest.\nDocumented: historical medicine."+"\n\nWhat else in history did a tiny insect decide?",["#UntoldHistory","#AfricanHistory","#WhatReallyHappened","#HistoryDocumentary"],
 "Quinine came from the bark of the South American cinchona tree. Full story: S02 EP12."),
}
write(D,TAG,"S02E12",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
