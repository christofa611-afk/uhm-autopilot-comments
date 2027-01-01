import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-23"; D="days/"+DATE; TAG="S03 • EP. 03"
ELMINA="whitewashed Elmina Castle on a rocky point of the Ghana coast, fishing canoes on the beach, morning"
BUILD="fifteenth century Portuguese masons building stone walls of a fortress on a rocky West African shore, ships offshore"
STONES="pre-cut numbered stone blocks being unloaded from small boats onto a tropical beach, fifteenth century"
FLEET="fleet of Portuguese caravels and supply ships anchored off a West African coast, 1482"
AZAMBUJA="fifteenth century Portuguese commander in fine clothes and armour standing on a beach with officers"
CARAMANSA="dignified West African ruler of the Gold Coast in rich cloth and gold ornaments, attendants with umbrellas, drummers"
MEETING="fifteenth century meeting on a West African beach between a Portuguese commander and an African ruler with attendants, both sides in formal dress"
DRUMS="West African royal drummers and horn blowers at a ceremony, fifteenth century"
VILLAGE="fifteenth century Akan fishing village of round and rectangular houses with thatched roofs near the sea"
GOLD="West African gold dust and small gold ornaments on a cloth, warm light"
AKANGOLD="Akan goldsmith weighing gold dust with small brass weights, close up"
TRADE="Portuguese and Akan traders exchanging brass bowls and cloth for gold on a beach, fifteenth century"
JOAO="fifteenth century Portuguese King João II on a throne, serious, ambitious"
MAP="fifteenth century portolan chart of the West African coast with Elmina marked, candlelight"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
CANOES="West African fishing canoes on a beach near a fortress, waves, Ghana coast"
TOURISTS="visitors walking through the courtyard of Elmina Castle, present day, solemn"
CASTLE="interior courtyard of a whitewashed fortress with stone stairs and arches, Ghana"
EP=[
seg("In January 1482, a Portuguese fleet arrived on the Gold Coast carrying something unusual: a castle in pieces. Pre-cut stones, timber and tiles, ready to assemble. All they needed was permission.",[FLEET,STONES],"wind",["1482","castle","permission"]),
seg("The local ruler did not want to give it. What followed was a negotiation, and a warning, that still matters.",[CARAMANSA,MEETING],"fire",["ruler","negotiation","warning"]),
seg("Last episode, papal bulls gave Portugal a religious licence and a monopoly over the African coast. Now Portugal needed a base to defend that monopoly. It chose a place called Elmina.",[MAP,ELMINA],"fire",["bulls","monopoly","Elmina"],"ACT ONE • THE GOLD COAST"),
seg("Portuguese sailors had reached this coast, in present-day Ghana, around 1471. They found what they had been seeking since Prince Henry's time: gold.",[GOLD,CANOES],"wind",["1471","Ghana","gold"]),
seg("The gold came from the Akan forest inland, where people mined and panned it, and traded it to the coast. Akan goldsmiths used finely made brass weights to measure it.",[AKANGOLD,GOLD],"fire",["Akan","forest","weights"]),
seg("The Portuguese named the place A Mina, the mine, because of all the gold traded there. That name became Elmina.",[GOLD,MAP],"wind",["Mina","mine","Elmina"]),
seg("For a decade, Portuguese ships traded on the beach. But other Europeans were sailing in too, especially from Castile. Portugal's new king, João the Second, wanted a permanent fortress to keep them out.",[TRADE,JOAO],"fire",["decade","Castile","fortress"],"ACT TWO • THE MEETING"),
seg("João the Second was a determined, practical king. He saw the gold trade as the key to Portugal's wealth, and he wanted it protected by stone walls, cannons and a permanent garrison.",[JOAO,MAP],"fire",["determined","wealth","garrison"]),
seg("He sent Diogo de Azambuja with around six hundred men and the prefabricated castle. They arrived in January 1482.",[AZAMBUJA,FLEET],"wind",["Azambuja","six hundred","prefabricated"]),
seg("The local ruler was known to the Portuguese as Caramansa, which may be a version of a title or name. He met them with a grand ceremony of drums, horns and attendants.",[CARAMANSA,DRUMS],"fire",["Caramansa","ceremony","drums"]),
seg("The Portuguese, too, dressed formally to impress. Both sides understood that this was a diplomatic encounter, not a raid.",[MEETING,AZAMBUJA],"wind",["formally","diplomatic","encounter"]),
seg("Azambuja asked permission to build a fortress. He promised it would protect trade and bring benefits.",[MEETING,AZAMBUJA],"fire",["permission","protect","benefits"]),
seg("Portuguese chroniclers record Caramansa's reply. In substance, he said he preferred the occasional visits of traders. Friends who meet only now and then stay friends. Neighbours who live side by side can become enemies.",[CARAMANSA,MEETING],"wind",["reply","visits","enemies"]),
seg("It was a shrewd answer. He understood that a fort was not just a warehouse. It was a claim.",[CARAMANSA,ELMINA],"fire",["shrewd","fort","claim"]),
seg("In the end, he agreed, reluctantly, perhaps under pressure from six hundred armed men, perhaps for the trade benefits promised. The record is not clear about his reasons.",[MEETING,SCHOL],"wind",["agreed","pressure","reasons"],"ACT THREE • THE BUILDING"),
seg("Some historians think Caramansa saw advantages too. A permanent Portuguese presence could mean steady trade goods, and a powerful partner against local rivals. Rulers often weighed risks like these.",[CARAMANSA,SCHOL],"fire",["advantages","partner","rivals"]),
seg("Then the work began. Chroniclers say the Portuguese started quarrying a rock that local people considered sacred. There was a clash, which was settled with gifts.",[BUILD,VILLAGE],"fire",["quarrying","sacred","gifts"]),
seg("The fortress went up fast, within weeks. It was named São Jorge da Mina, Saint George of the Mine.",[BUILD,ELMINA],"wind",["weeks","São Jorge","Mine"]),
seg("A small chapel was built inside the walls, and Mass was said under a large tree on the site, a sign of how faith and trade travelled together.",[CASTLE,ELMINA],"wind",["chapel","Mass","together"]),
seg("It became the first European fortress in sub-Saharan Africa, and the headquarters of Portuguese trade on the Gold Coast for over a century and a half.",[ELMINA,CASTLE],"fire",["first","headquarters","century"]),
seg("And in these early decades, the main business at Elmina was gold, not people. Portugal was shipping gold home in large quantities.",[GOLD,ELMINA],"wind",["gold","decades","quantities"],"ACT FOUR • WHAT THE FORT BECAME"),
seg("What did Portugal trade for that gold? Mostly brass and copper basins and bracelets, cloth from North Africa and Europe, and beads. Brass was highly valued in the Akan world and melted down to make new objects.",[TRADE,AKANGOLD],"wind",["brass","cloth","valued"]),
seg("Caramansa's warning proved right. Over time, the fortress shaped local politics, backed some groups against others, and claimed authority over the town around it.",[CARAMANSA,ELMINA],"fire",["warning","politics","authority"]),
seg("And later, as we will see, the same fortress became a major site of the Atlantic slave trade, under both Portuguese and Dutch control.",[ELMINA,CASTLE],"wind",["later","Atlantic","Dutch"]),
seg("Today, Elmina Castle is a UNESCO World Heritage Site. Visitors walk through its courtyards and rooms in silence. It stands as a memorial to the millions whose lives were changed by the trade it served.",[TOURISTS,CASTLE],"fire",["UNESCO","silence","memorial"]),
seg("Remember Caramansa's words. They are one of the few African voices from this moment that survive, and they read like a prophecy.",[CARAMANSA,MAP],"fire",["words","voices","prophecy"]),
seg("Next episode, we look at a fact that surprises many people. For decades, the Portuguese trade with West Africa was mostly about gold, cloth and copper, and Portugal even brought captives to the Gold Coast to sell. How did that turn around?",[GOLD,TRADE],"wind",["gold","copper","turn"],"NEXT • GOLD BEFORE PEOPLE"),
seg("For now, one question. If strangers asked to build a fortress on your shore and promised it would only help you, what would you say?",[CARAMANSA,ELMINA],"fire",["fortress","promised","say"]),
]
adds=[(5,seg("Our sources are Portuguese chronicles written decades later, especially by Rui de Pina and João de Barros. They tell the story from the Portuguese side, but they preserve the African ruler's words in a striking way.",[SCHOL,MAP],"fire",["Pina","Barros","words"])),
(11,seg("Picture the scene. A beach full of people, drums echoing, a ruler under ceremonial umbrellas, and strangers in velvet and armour standing in the heat.",[MEETING,DRUMS],"wind",["beach","umbrellas","velvet"])),
(17,seg("Portugal had carried everything it needed: stones, beams, tiles, even lime for mortar. It was one of the earliest prefabricated buildings sent across an ocean.",[STONES,BUILD],"fire",["stones","lime","prefabricated"])),
(22,seg("The town of Elmina grew around the fortress, with Akan traders, fishers and craftspeople whose relationship with the Portuguese was a mix of cooperation and tension.",[VILLAGE,CANOES],"wind",["town","cooperation","tension"])),
(26,seg("Africans on the Gold Coast were not passive in any of this. Local rulers bargained hard, played Europeans against each other, and set prices.",[CARAMANSA,TRADE],"fire",["passive","bargained","prices"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("In 1482, Portugal shipped a castle in pieces to the coast of Ghana.",[STONES,FLEET],"wind",["1482","pieces"]),
seg("Pre-cut stones, timber and tiles, ready to assemble.",[STONES,BUILD],"fire",["stones","assemble"]),
seg("All they needed was the local ruler's permission.",[CARAMANSA,MEETING],"wind",["ruler","permission"]),
seg("Chronicles record his reply: friends who meet now and then stay friends.",[CARAMANSA,MEETING],"fire",["friends","now"]),
seg("Neighbours who live side by side can become enemies.",[CARAMANSA,ELMINA],"wind",["neighbours","enemies"]),
seg("He agreed, reluctantly, and the fort went up within weeks.",[BUILD,ELMINA],"fire",["reluctantly","weeks"]),
seg("His warning proved right.",[ELMINA,CASTLE],"wind",["warning","right"]),
seg("The fortress later shaped local politics and claimed authority over the town.",[ELMINA,VILLAGE],"fire",["fortress","authority"]),
seg("It was named São Jorge da Mina, Saint George of the Mine.",[ELMINA,GOLD],"wind",["São Jorge","Mine"]),
seg("Full story in Season Three, Episode Three. What would you have said?",[CARAMANSA,ELMINA],"fire",["you","said"]),
]
R2=[
seg("The first European fortress in sub-Saharan Africa was built for gold.",[ELMINA,GOLD],"wind",["first","gold"]),
seg("São Jorge da Mina, Elmina Castle, rose on the Ghana coast in 1482.",[ELMINA,BUILD],"fire",["Elmina","1482"]),
seg("The Portuguese called the place A Mina, the mine, for the gold traded there.",[GOLD,MAP],"wind",["Mina","mine"]),
seg("The gold came from the Akan forest, measured with finely made brass weights.",[AKANGOLD,GOLD],"fire",["Akan","weights"]),
seg("For decades, gold, not people, was the main business.",[GOLD,TRADE],"wind",["decades","business"]),
seg("Later, the same fortress became a major site of the Atlantic slave trade.",[CASTLE,ELMINA],"fire",["later","Atlantic"]),
seg("Today it is a UNESCO World Heritage Site and a memorial.",[TOURISTS,CASTLE],"wind",["UNESCO","memorial"]),
seg("Full story in Season Three, Episode Three. How does a trading post become something darker?",[ELMINA,CASTLE],"fire",["trading","darker"]),
]
R3=[
seg("Akan goldsmiths measured gold dust with tiny brass weights.",[AKANGOLD,GOLD],"wind",["Akan","brass"]),
seg("Many weights were shaped like animals, people, tools or symbols.",[AKANGOLD,AKANGOLD],"fire",["animals","symbols"]),
seg("Some carried proverbs, so a weight could also tell a lesson.",[AKANGOLD,VILLAGE],"wind",["proverbs","lesson"]),
seg("The system was precise and widely trusted along the Gold Coast.",[TRADE,AKANGOLD],"fire",["precise","trusted"]),
seg("When Portuguese traders arrived in the 1470s, they had to work within it.",[TRADE,CANOES],"wind",["1470s","within"]),
seg("Gold drew Europe to this coast long before anything else.",[GOLD,ELMINA],"fire",["gold","Europe"]),
seg("Thousands of these weights survive in museums today.",[AKANGOLD,SCHOL],"wind",["thousands","museums"]),
seg("Full story in Season Three, Episode Three. What can a tiny brass weight tell us about a civilisation?",[AKANGOLD,GOLD],"fire",["weight","civilisation"]),
]
H=["#UntoldHistory","#AfricanHistory","#Elmina","#Ghana","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Elmina Castle, 1482: The African Ruler Who Warned Portugal Not to Stay | S03 EP03",
 "In 1482 Portugal arrived on the Gold Coast with a prefabricated castle. The local ruler, Caramansa, warned that friends who meet occasionally stay friends, while neighbours can become enemies. He agreed reluctantly, and São Jorge da Mina became the first European fortress in sub-Saharan Africa.\n\nThe Contract • Season 3, Episode 3: Elmina, 1482.\nDocumented: Portuguese chronicles (Rui de Pina, João de Barros). Debated: Caramansa's reasons for agreeing.\n\nIf strangers asked to build a fortress on your shore, what would you say?",H,
 "Elmina Castle is a UNESCO World Heritage Site and memorial in Ghana. Episode 4: Gold Before People."),
"R1":m(DATE,"R1","Caramansa's Warning: The 1482 Reply to Portugal's Castle at Elmina | S03 EP03",
 "The ruler who doubted Portugal's fortress on the Gold Coast.\nDocumented: Portuguese chronicles."+"\n\nWhat would you have said?",["#UntoldHistory","#AfricanHistory","#Elmina","#Ghana"],
 "The Portuguese brought pre-cut stones from Europe. Full story: S03 EP03."),
"R2":m(DATE,"R2","Elmina Castle: The First European Fortress in Sub-Saharan Africa | S03 EP03",
 "Built for gold in 1482, later central to the Atlantic slave trade.\nDocumented: UNESCO World Heritage Site."+"\n\nHow does a trading post become something darker?",["#UntoldHistory","#AfricanHistory","#Elmina","#Ghana"],
 "The Portuguese name A Mina means the mine. Full story: S03 EP03."),
"R3":m(DATE,"R3","Akan Gold Weights: The Tiny Brass Figures That Measured a Gold Coast | S03 EP03",
 "Precision, proverbs and the gold trade of the Akan.\nDocumented: museum collections."+"\n\nWhat can a tiny brass weight tell us about a civilisation?",["#UntoldHistory","#AfricanHistory","#Akan","#Ghana"],
 "Many Akan gold weights carry proverbs in their shapes. Full story: S03 EP03."),
}
write(D,TAG,"S03E03",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
