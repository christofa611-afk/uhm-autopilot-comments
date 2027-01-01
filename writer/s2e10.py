import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-16"; D="days/"+DATE; TAG="S02 • EP. 10"
CARAVEL="Portuguese caravel ships with red cross sails arriving at an East African harbour, 1505, dramatic sky"
SOFALA="Portuguese stone fort on a low sandy coast of Mozambique, palm trees, sixteenth century"
SENA="Portuguese trading post with a small wooden fort on the banks of the Zambezi river, sixteenth century"
FEIRA="riverside trading fair with thatched huts, African and Swahili traders exchanging cloth and gold"
SWAHILI="Swahili merchants in white robes with dhows behind them on an East African beach"
KING="medieval southern African king in leopard skin and gold ornaments seated on a mat, attendants around him"
COURT="southern African royal court in a stockade of wooden poles, king seated, attendants kneeling"
GOLDMINE="southern African miners digging a narrow shaft into a hillside for gold ore, firelight"
GOLD="small gold beads and gold dust on a cloth, close up, warm light"
CLOTH="bolts of colourful Indian cotton cloth and glass beads stacked on a riverbank market"
PORTREC="sixteenth century Portuguese official writing a report by candlelight, quill pen"
LISBON="Lisbon harbour in the sixteenth century with tall ships and merchants, golden light"
ZAMBEZI="the Zambezi River valley with green hills and a wide river, aerial view"
INDIA="Portuguese ships in an Indian port with spice sacks on the dock, sixteenth century"
MAP="old sixteenth century Portuguese map of the African coast with compass roses, candlelight"
COUNCIL="southern African elders in a council meeting under a tree, serious faces"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
KILWA="ruins of the Great Mosque of Kilwa Kisiwani with coral stone domes, Tanzania coast"
EP=[
seg("In 1505, Portuguese ships arrived on the coast of Mozambique with one goal: the gold of Monomotapa. They expected to take it. It took them a century to learn they could not.",[CARAVEL,GOLD],"wind",["1505","Monomotapa","century"]),
seg("This is the story of how an African kingdom set the rules for a European empire, and how that balance slowly shifted.",[KING,CARAVEL],"fire",["rules","empire","shifted"]),
seg("Last episode, Nyatsimba Mutota founded the Mutapa kingdom in the Zambezi region, controlling gold that flowed to Swahili merchants on the coast.",[ZAMBEZI,SWAHILI],"fire",["Mutota","Zambezi","Swahili"],"ACT ONE • WHY THEY CAME"),
seg("Why did the Portuguese want that gold so badly? Because of India. Their ships had reached India in 1498, but Indian merchants did not want European goods. They wanted gold, silver, and cotton cloth.",[INDIA,GOLD],"wind",["India","1498","gold"]),
seg("East African gold could pay for spices in India. If Portugal controlled the gold coast of Mozambique, it could fund its whole Indian Ocean trade.",[INDIA,MAP],"fire",["spices","fund","Indian"]),
seg("So in 1505, they built a fort at Sofala, the old Swahili port that had shipped Great Zimbabwe's gold for centuries.",[SOFALA,CARAVEL],"wind",["1505","fort","Sofala"]),
seg("The same year, a Portuguese fleet sacked Kilwa, the great Swahili trading city we met in Episode Six. They meant to take over the gold trade by force.",[KILWA,CARAVEL],"fire",["sacked","Kilwa","force"]),
seg("It did not work the way they hoped. Gold arriving at Sofala dropped sharply. Swahili traders simply moved their routes, using smaller ports and rivers the Portuguese did not control.",[SWAHILI,ZAMBEZI],"wind",["dropped","routes","smaller"],"ACT TWO • THE FAILURE"),
seg("And the Portuguese had a bigger problem. They had nothing the inland gold producers particularly wanted. The goods that sold were Indian cotton cloth and glass beads, which the Swahili already supplied.",[CLOTH,FEIRA],"fire",["nothing","cloth","beads"]),
seg("So the Portuguese had to become middlemen in a trade they thought they could command. They bought Indian cloth in India, shipped it to Africa, and traded it for gold.",[CLOTH,INDIA],"wind",["middlemen","cloth","gold"]),
seg("To get closer to the source, they moved inland. In the 1530s, they set up posts up the Zambezi river at Sena and Tete.",[SENA,ZAMBEZI],"fire",["inland","Sena","Tete"]),
seg("And this is where they met the real power. The Mutapa ruler controlled access to the gold fairs. Portuguese traders could operate only with his permission.",[KING,FEIRA],"fire",["power","fairs","permission"],"ACT THREE • THE KING'S RULES"),
seg("Each new Portuguese captain at Mozambique had to pay the Mutapa a large gift in cloth, known as the curva, at the start of his term. It was, in effect, a tax for the right to trade.",[COURT,CLOTH],"wind",["captain","curva","tax"]),
seg("Portuguese writers grumbled about it, but they paid. Without the king's approval, the fairs would close, and the gold would stop.",[PORTREC,FEIRA],"fire",["grumbled","paid","stop"]),
seg("Traders had to follow court etiquette, approach on their knees, and respect local law. A Portuguese merchant inside Mutapa was a guest, not a ruler.",[COURT,FEIRA],"wind",["etiquette","guest","ruler"]),
seg("The Mutapa also managed how much gold was mined. Some sources suggest rulers discouraged too much mining, perhaps to protect farming or to stop foreigners from growing too greedy.",[GOLDMINE,KING],"fire",["managed","discouraged","greedy"]),
seg("This is a point often missed. For most of the sixteenth century, the relationship between Portugal and Mutapa was trade on African terms.",[KING,MAP],"fire",["missed","sixteenth","terms"]),
seg("But the Portuguese were patient, and they had other tools. Some traders settled in the interior, married into local families, and built their own networks.",[SENA,COUNCIL],"wind",["patient","settled","networks"],"ACT FOUR • THE SHIFT"),
seg("These settlers, later called prazeiros, would eventually control large estates along the Zambezi. That came later, but the roots were planted now.",[SENA,ZAMBEZI],"wind",["prazeiros","estates","roots"]),
seg("And there was another idea forming in Lisbon. If trade was slow, perhaps conversion could open the door. Convert the king, and his gold would follow.",[LISBON,PORTREC],"fire",["Lisbon","conversion","king"]),
seg("Not all Portuguese newcomers were officials. Some were traders working for themselves, called sertanejos, the backlanders. They learned local languages and lived by local rules.",[FEIRA,SENA],"wind",["sertanejos","languages","rules"]),
seg("Swahili Muslim merchants were still there too, and they resented the newcomers. Portuguese reports often blamed them for turning African rulers against Portugal. The truth was more complicated.",[SWAHILI,PORTREC],"fire",["Swahili","resented","complicated"]),
seg("Inside the Mutapa kingdom, politics were changing as well. Rival chiefs and royal relatives competed for power, and some saw the Portuguese as useful allies against their own rivals.",[COUNCIL,KING],"fire",["rival","allies","rivals"]),
seg("There is an irony here. The gold Portugal wanted from Mutapa was not enough to make it rich. Portugal's African and Indian empire cost enormous sums to run, and often lost money.",[GOLD,SCHOL],"fire",["irony","enough","lost"]),
seg("Mutapa's real power was not in gold alone. It was in controlling access, the gate between foreign demand and African supply.",[KING,FEIRA],"fire",["access","gate","supply"]),
seg("Keep that in mind. Every outside power that later shaped this region found a local rival willing to help. The gate was never opened from outside alone.",[COUNCIL,CARAVEL],"fire",["rival","gate","alone"]),
seg("Next episode, a Jesuit priest named Gonçalo da Silveira travels to the Mutapa court in 1561. What happens there will change everything.",[PORTREC,COURT],"wind",["Gonçalo","Silveira","1561"],"NEXT • A PRIEST AT COURT"),
seg("For now, one question. If you held the gate to something a powerful empire wanted, how long could you keep it closed?",[KING,CARAVEL],"fire",["gate","empire","closed"]),
]
adds=[(4,seg("Our sources here are mostly Portuguese letters and chronicles, written by people with their own interests. Shona oral history adds a second view.",[PORTREC,COUNCIL],"fire",["letters","interests","oral"])),
(9,seg("Smuggling became common. Gold leaked out of Portuguese hands at every stage, through rivers, private traders and officials pocketing their share.",[SWAHILI,GOLD],"wind",["smuggling","leaked","pocketing"])),
(13,seg("Tete became an important centre, a meeting point between African, Swahili and Portuguese traders, and later a town in its own right.",[SENA,FEIRA],"wind",["Tete","meeting","town"])),
(18,seg("Imagine a Portuguese trader crossing hundreds of kilometres of hills to reach a fair, only to be told it was closed by royal order. That happened.",[FEIRA,ZAMBEZI],"fire",["hundreds","closed","royal"])),
(23,seg("Some Portuguese officials began to dream of something else. Not trade, but conquest of the gold mines themselves.",[PORTREC,GOLDMINE],"fire",["dream","conquest","mines"])),
(26,seg("Historians now see these decades as a period of African agency, where local rulers made real choices that shaped the outcome.",[SCHOL,KING],"fire",["agency","choices","outcome"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("Portugal came to Mozambique in 1505 to take the gold of Monomotapa.",[CARAVEL,GOLD],"wind",["1505","Monomotapa"]),
seg("They built a fort at Sofala and attacked the Swahili city of Kilwa.",[SOFALA,KILWA],"fire",["Sofala","Kilwa"]),
seg("Instead of rising, the gold arriving at Sofala dropped sharply.",[GOLD,SOFALA],"wind",["dropped","sharply"]),
seg("Swahili traders simply moved their routes to rivers and ports Portugal did not control.",[SWAHILI,ZAMBEZI],"fire",["routes","control"]),
seg("And the Portuguese had little that inland gold producers wanted.",[FEIRA,CLOTH],"wind",["little","wanted"]),
seg("They ended up buying Indian cloth to trade for African gold.",[CLOTH,INDIA],"fire",["Indian","cloth"]),
seg("Force alone could not take a trade network.",[CARAVEL,SWAHILI],"wind",["force","network"]),
seg("Full story in Season Two, Episode Ten. Why do invaders so often misread trade?",[MAP,SWAHILI],"fire",["invaders","misread"]),
]
R2=[
seg("Every new Portuguese captain in Mozambique had to pay the Mutapa king.",[COURT,CARAVEL],"wind",["captain","pay"]),
seg("The payment, a large gift of cloth called the curva, came at the start of each captain's term.",[CLOTH,KING],"fire",["curva","cloth"]),
seg("Without the king's approval, the gold fairs would close.",[FEIRA,KING],"wind",["approval","close"]),
seg("Portuguese traders inside Mutapa had to kneel and follow court etiquette.",[COURT,FEIRA],"fire",["kneel","etiquette"]),
seg("Portuguese writers grumbled, but they paid.",[PORTREC,CLOTH],"wind",["grumbled","paid"]),
seg("For much of the sixteenth century, trade happened on African terms.",[KING,MAP],"fire",["sixteenth","terms"]),
seg("That rarely makes the textbooks.",[SCHOL,KING],"wind",["rarely","textbooks"]),
seg("It was a guest's trade, not a conqueror's.",[FEIRA,COURT],"fire",["guest","conqueror"]),
seg("Full story in Season Two, Episode Ten. Who really held the power here?",[KING,COURT],"fire",["power","here"]),
]
R3=[
seg("Why did Portugal want African gold so badly? The answer is India.",[GOLD,INDIA],"wind",["Portugal","India"]),
seg("After reaching India in 1498, Portuguese ships found that Indian merchants did not want European goods.",[INDIA,CARAVEL],"fire",["1498","European"]),
seg("They wanted gold, silver and cotton.",[GOLD,CLOTH],"wind",["gold","cotton"]),
seg("East African gold could pay for spices, and fund the whole Indian Ocean trade.",[INDIA,MAP],"fire",["spices","fund"]),
seg("So Mozambique's gold coast became a target.",[SOFALA,MAP],"wind",["Mozambique","target"]),
seg("Even so, Portugal's empire often cost more to run than it earned.",[LISBON,SCHOL],"fire",["cost","earned"]),
seg("One trade route in Asia shaped the fate of a kingdom in Africa.",[MAP,KING],"wind",["Asia","Africa"]),
seg("Full story in Season Two, Episode Ten. Was the gold worth the empire?",[GOLD,LISBON],"fire",["gold","worth"]),
]
H=["#UntoldHistory","#AfricanHistory","#Mutapa","#Mozambique","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Portugal Came for Monomotapa's Gold. Why Couldn't It Simply Take It? | S02 EP10",
 "In 1505 Portugal built a fort at Sofala to seize the gold of Monomotapa. Instead the gold dried up, Swahili traders rerouted, and the Mutapa king made Portuguese captains pay for the right to trade.\n\nThe Stone City • Season 2, Episode 10: The Portuguese and the Gold.\nDocumented: Portuguese forts at Sofala, Sena and Tete; the curva payment. Debated: how much gold Mutapa produced and how far rulers limited mining.\n\nIf you held the gate to something an empire wanted, how long could you keep it closed?",H,
 "The curva was paid in cloth by each new captain of Mozambique. Episode 11: a Jesuit priest at the Mutapa court, 1561."),
"R1":m(DATE,"R1","Portugal Attacked the Swahili Coast for Gold. The Gold Disappeared | S02 EP10",
 "How Portugal's grab for Mozambique's gold backfired.\nDocumented: Sofala fort 1505; sack of Kilwa 1505."+"\n\nWhy do invaders so often misread trade?",["#UntoldHistory","#AfricanHistory","#Mutapa","#Mozambique"],
 "Gold reaching Sofala fell sharply after the Portuguese arrived. Full story: S02 EP10."),
"R2":m(DATE,"R2","The African King Who Made Portuguese Captains Pay to Trade | S02 EP10",
 "The curva: the gift every Portuguese captain owed the Mutapa ruler.\nDocumented: Portuguese records."+"\n\nWho really held the power here?",["#UntoldHistory","#AfricanHistory","#Mutapa","#Zimbabwe"],
 "Traders inside Mutapa had to follow court etiquette and local law. Full story: S02 EP10."),
"R3":m(DATE,"R3","Why Portugal Needed African Gold to Buy Indian Spices | S02 EP10",
 "The Indian Ocean link behind Portugal's push into Mozambique.\nDocumented: Portuguese trade records."+"\n\nWas the gold worth the empire?",["#UntoldHistory","#AfricanHistory","#Portugal","#WhatReallyHappened"],
 "Indian cotton cloth became the main trade good for African gold. Full story: S02 EP10."),
}
write(D,TAG,"S02E10",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
