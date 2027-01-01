import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-10"; D="days/"+DATE; TAG="S04 • EP. 07"
CARAVELS="two small Portuguese caravels and a supply ship sailing south along the African coast, 1487, distant view"
DIAS="fifteenth century Portuguese navigator Bartolomeu Dias with a beard on the deck of a caravel, determined"
CREW="fifteenth century Portuguese sailors on deck, exhausted and arguing, rough sea"
STORM="violent storm in the South Atlantic tossing a small caravel, huge waves, dark sky"
CAPE="Cape of Good Hope headland with cliffs and crashing waves, dramatic sky"
MOSSEL="Mossel Bay on the South African coast with a beach and green hills, calm water"
KHOIKHOI="Khoikhoi herders with cattle on the hills above a bay, fifteenth century, distant view"
PADRAO="stone padrão pillar topped with a cross on a rocky African headland, Portuguese"
JOAO="fifteenth century Portuguese King João II on a throne, ambitious"
OCEAN="open South Atlantic ocean with a tiny caravel far from land, empty horizon"
COAST="rugged coast of Namibia with fog and desert meeting the sea"
COUNCIL="fifteenth century Portuguese ship officers holding a council in a cramped cabin, candlelight"
LISBON="Lisbon harbour in the late fifteenth century, ships arriving, crowds"
MAP="fifteenth century map showing Africa ending at a southern cape, candlelight"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
DAGAMA="Vasco da Gama's fleet sailing past the Cape of Good Hope, 1497, distant view"
KWAAIHOEK="small rocky headland on the Eastern Cape coast with a cross monument, present day"
EP=[
seg("In early 1488, a small Portuguese expedition was blown out of sight of land for nearly two weeks in a storm. When it finally turned east to find Africa again, there was no coast. They had passed the southern tip of the continent without seeing it.",[STORM,OCEAN],"wind",["1488","two weeks","passed"]),
seg("Their commander, Bartolomeu Dias, wanted to sail on to India. His exhausted crew wanted to go home. What he decided next changed world history.",[DIAS,CREW],"fire",["Dias","exhausted","decided"]),
seg("Last episode, survivors of the São João wreck faced the brutal coast of southern Africa. This is how Europeans first found the sea route around that coast.",[COAST,MAP],"fire",["São João","route","coast"],"ACT ONE • THE MISSION"),
seg("For decades, Portugal had pushed further down the West African coast, as we saw in Season Three. King João the Second wanted the final prize: a sea route around Africa to India and its spices.",[JOAO,MAP],"wind",["decades","João","India"]),
seg("Nobody in Europe knew how far south Africa went. Some ancient maps showed it joined to another landmass, making the Indian Ocean a closed sea.",[MAP,SCHOL],"fire",["nobody","joined","closed"]),
seg("In August 1487, Dias left Lisbon with two caravels and a supply ship. Our sources are later Portuguese chronicles, especially João de Barros, since Dias's own report does not survive.",[CARAVELS,LISBON],"wind",["1487","caravels","Barros"]),
seg("A caravel was small, perhaps twenty to thirty metres long, with a crew of a few dozen. Food was salted meat, biscuit, wine and water, stored in barrels that spoiled over months at sea.",[CARAVELS,CREW],"fire",["small","biscuit","spoiled"]),
seg("They sailed south past the furthest point reached by earlier explorers, along the coast of what is now Namibia, leaving stone pillars called padrões to claim the land for Portugal.",[COAST,PADRAO],"fire",["Namibia","padrões","claim"]),
seg("Then the storm hit. Around January 1488, strong winds drove the ships far out to sea, southward, for about thirteen days.",[STORM,OCEAN],"wind",["January","southward","thirteen"],"ACT TWO • THE STORM"),
seg("Think about the crew's experience. Cold, wet, tossed for days, with no idea where they were. Sailors of the time feared the far south, where sea monsters and boiling waters were said to wait.",[CREW,STORM],"wind",["cold","fear","monsters"]),
seg("When the weather eased, Dias turned east to find the coast again. Nothing. So he turned north. In early February, he finally sighted land, at a bay he named after the herders he saw, now called Mossel Bay.",[OCEAN,MOSSEL],"fire",["east","north","Mossel Bay"]),
seg("He realised the coast was now running east. Without knowing it, they had rounded the southern tip of Africa during the storm.",[MOSSEL,MAP],"wind",["east","rounded","storm"]),
seg("At Mossel Bay, they met Khoikhoi herders. The encounter went badly. There was a misunderstanding over water, and stones were thrown. Dias's crew fired a crossbow and a Khoikhoi man was killed.",[KHOIKHOI,MOSSEL],"fire",["Khoikhoi","water","killed"]),
seg("It was the first recorded violent encounter between Europeans and the people of southern Africa, and a grim sign of what was to come.",[KHOIKHOI,SCHOL],"wind",["first","encounter","sign"]),
seg("The Khoikhoi had lived along this coast with their cattle for many centuries. To them, the strangers who arrived from the sea and took water without asking were the intruders.",[KHOIKHOI,MOSSEL],"fire",["centuries","water","intruders"]),
seg("Dias sailed on east, along the coast. The crew were exhausted, short of food, and frightened. The supply ship had been left far behind. They were at the very edge of the known world.",[CREW,OCEAN],"fire",["exhausted","supply","edge"],"ACT THREE • THE DECISION"),
seg("Near what is now the Eastern Cape, the officers and crew demanded to turn back. Dias wanted to continue. Chronicles say he called a council, as Portuguese practice required.",[COUNCIL,CREW],"wind",["Eastern Cape","turn back","council"]),
seg("The council voted to return. Dias asked for a few more days. They agreed to sail on a little further. They reached a river, probably the Great Fish River, and the coast was clearly turning northeast toward India.",[COUNCIL,COAST],"fire",["voted","few days","northeast"]),
seg("Then Dias turned back. Barros writes that when he left the last pillar, he did so with great sorrow, as if leaving a son in exile forever.",[PADRAO,DIAS],"wind",["turned","sorrow","exile"]),
seg("On the way home, they finally saw the great cape they had missed. Dias reportedly named it the Cape of Storms. King João, chronicles say, renamed it the Cape of Good Hope, for the hope of reaching India.",[CAPE,JOAO],"fire",["Storms","Good Hope","India"]),
seg("Historians note the cape is not actually Africa's southernmost point. That is Cape Agulhas, further east. But the Cape of Good Hope became the famous symbol of the passage.",[CAPE,SCHOL],"wind",["southernmost","Agulhas","symbol"]),
seg("On the return voyage, they found the supply ship again after nine months apart. Chronicles say only a few of its crew were still alive, and one man died of joy at seeing his comrades.",[CARAVELS,CREW],"wind",["supply ship","nine months","joy"]),
seg("Dias returned to Lisbon in December 1488, after sixteen months. He had proved that Africa could be sailed around.",[LISBON,DIAS],"fire",["December","sixteen","proved"],"ACT FOUR • THE LEGACY"),
seg("Nine years later, in 1497, Vasco da Gama followed his route and reached India. Dias helped prepare that voyage, but did not command it.",[DAGAMA,MAP],"wind",["1497","da Gama","India"]),
seg("In 1500, Dias sailed with another fleet to India. Near the Cape he had found, a storm struck. His ship was lost with all hands. The Cape of Storms had lived up to its first name.",[STORM,CAPE],"fire",["1500","lost","name"]),
seg("Was turning back the right decision? Some say Dias could have reached India himself. But with a broken crew, little food and no supply ship, pushing on might have killed them all. Knowing when to stop is also a survival skill.",[DIAS,CREW],"wind",["right","broken","stop"]),
seg("A replica of his caravel stands in a museum at Mossel Bay today.",[MOSSEL,CARAVELS],"fire",["replica","museum"]),
seg("Next episode, we hear from people left behind. Castaways abandoned or shipwrecked on islands, and how some of them survived alone for years.",[OCEAN,COAST],"wind",["left behind","castaways","years"],"NEXT • THE MAN LEFT ON AN ISLAND"),
seg("For now, one question. If you were a day from your greatest goal, but your crew was ready to collapse, would you turn back or push on?",[DIAS,OCEAN],"fire",["goal","crew","push"]),
]
H=["#UntoldHistory","#AgeOfExploration","#SouthAfrica","#Survival","#HistoryDocumentary"]
R1=[
seg("In 1488, a Portuguese expedition rounded the southern tip of Africa without seeing it.",[STORM,OCEAN],"wind",["1488","without"]),
seg("A storm drove Bartolomeu Dias's ships out to sea for about thirteen days.",[STORM,DIAS],"fire",["Dias","thirteen"]),
seg("When he turned east to find land, there was none.",[OCEAN,MAP],"wind",["east","none"]),
seg("He turned north and found the coast running east.",[MOSSEL,COAST],"fire",["north","east"]),
seg("They had passed the cape during the storm.",[CAPE,STORM],"wind",["passed","storm"]),
seg("On the way home, they finally saw it.",[CAPE,CARAVELS],"fire",["home","saw"]),
seg("A storm made the discovery.",[STORM,CAPE],"wind",["storm","discovery"]),
seg("Dias named the first bay after the herders he saw.",[MOSSEL,KHOIKHOI],"fire",["bay","herders"]),
seg("Today it is called Mossel Bay.",[MOSSEL,COAST],"wind",["Mossel Bay"]),
seg("Full story in Season Four, Episode Seven. How many discoveries were accidents?",[CAPE,OCEAN],"fire",["discoveries","accidents"]),
]
R2=[
seg("Bartolomeu Dias was days from opening the route to India. His crew made him turn back.",[DIAS,CREW],"wind",["days","India"]),
seg("Exhausted, hungry and frightened, they demanded to go home.",[CREW,OCEAN],"fire",["exhausted","home"]),
seg("Dias called a council. It voted to return.",[COUNCIL,CREW],"wind",["council","voted"]),
seg("He won a few more days, and saw the coast turning toward India.",[COAST,MAP],"fire",["few","India"]),
seg("Then he turned back, with great sorrow, the chronicles say.",[PADRAO,DIAS],"wind",["sorrow","chronicles"]),
seg("Nine years later, Vasco da Gama took the glory.",[DAGAMA,MAP],"fire",["da Gama","glory"]),
seg("Knowing when to stop can also save lives.",[DIAS,SCHOL],"wind",["stop","lives"]),
seg("He did help prepare that later voyage.",[DIAS,DAGAMA],"fire",["prepare","voyage"]),
seg("Full story in Season Four, Episode Seven. Would you have pushed on?",[DIAS,OCEAN],"fire",["pushed","on"]),
]
R3=[
seg("Dias called it the Cape of Storms. A king renamed it the Cape of Good Hope.",[CAPE,JOAO],"wind",["Storms","Good Hope"]),
seg("The new name promised a route to India.",[MAP,DAGAMA],"fire",["promised","India"]),
seg("But the cape is not Africa's southernmost point. That is Cape Agulhas.",[CAPE,SCHOL],"wind",["southernmost","Agulhas"]),
seg("In 1500, Dias himself was lost in a storm near the cape.",[STORM,CAPE],"fire",["1500","lost"]),
seg("Rebranding did not change the weather.",[STORM,MAP],"wind",["rebranding","weather"]),
seg("The waters there are still among the roughest on earth.",[CAPE,OCEAN],"fire",["roughest","earth"]),
seg("Both names were true.",[CAPE,STORM],"wind",["both","true"]),
seg("Sailors still treat these waters with great respect.",[OCEAN,STORM],"fire",["sailors","respect"]),
seg("Full story in Season Four, Episode Seven. What's in a name?",[CAPE,JOAO],"fire",["name"]),
]
meta={
"EP":m(DATE,"EP","Bartolomeu Dias and the Cape of Storms: Turn Back or Push On? 1488 | S04 EP07",
 "In 1488 a storm carried Bartolomeu Dias around the southern tip of Africa without his seeing it. Days from opening the route to India, his exhausted crew voted to turn back. He saw the cape only on the way home.\n\nAgainst the Odds • Season 4, Episode 7: Rounding the Cape of Storms.\nDocumented: Portuguese chronicles (João de Barros). Debated: who named the cape and the exact turning point.\n\nA day from your greatest goal with a crew ready to collapse, would you turn back or push on?",H,
 "Dias was lost in a storm near the cape in 1500. Episode 8: The Man Left on an Island."),
"R1":m(DATE,"R1","1488: Bartolomeu Dias Rounded Africa's Tip Without Seeing It | S04 EP07",
 "How a storm made a discovery.\nDocumented: Portuguese chronicles."+"\n\nHow many discoveries were accidents?",["#UntoldHistory","#AgeOfExploration","#SouthAfrica","#Portugal"],
 "Dias first sighted land again at Mossel Bay. Full story: S04 EP07."),
"R2":m(DATE,"R2","Bartolomeu Dias's Crew Forced Him to Turn Back Days From India's Route | S04 EP07",
 "The council vote at the edge of the known world.\nDocumented: chronicles of João de Barros."+"\n\nWould you have pushed on?",["#UntoldHistory","#AgeOfExploration","#Survival","#Portugal"],
 "Vasco da Gama reached India in 1498 by Dias's route. Full story: S04 EP07."),
"R3":m(DATE,"R3","Cape of Storms or Cape of Good Hope? The Story Behind the Name | S04 EP07",
 "Naming, rebranding and the real southern tip.\nDocumented: chronicles. Debated: who named it."+"\n\nWhat's in a name?",["#UntoldHistory","#SouthAfrica","#AgeOfExploration","#WhatReallyHappened"],
 "Cape Agulhas is Africa's true southernmost point. Full story: S04 EP07."),
}
write(D,TAG,"S04E07",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
