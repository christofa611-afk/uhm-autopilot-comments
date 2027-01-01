import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-24"; D="days/"+DATE; TAG="S03 • EP. 04"
ELMINA="whitewashed Elmina Castle on a rocky point of the Ghana coast, fishing canoes on the beach, morning"
GOLD="West African gold dust and small gold ornaments on a cloth, warm light"
MANILLA="horseshoe-shaped copper and brass manilla bracelets piled on a wooden table, close up"
BRASS="brass basins and bowls stacked on a West African beach for trade, fifteenth century"
CLOTH="bolts of North African and European cloth and beads on a trading table, fifteenth century"
LISBON="Lisbon harbour in the late fifteenth century with tall ships unloading chests, golden light"
MINT="fifteenth century European mint workers striking gold coins, sparks, workshop"
CRUZADO="Portuguese gold cruzado coin, close up, warm light"
BENIN="the walls and wide streets of Benin City in the fifteenth century, large compound, palm trees"
OBA="Oba of Benin in coral bead regalia seated in a court, attendants, fifteenth century"
RIVER="West African river mouth with mangroves and a small Portuguese ship at anchor"
CARAVEL="fifteenth century Portuguese caravel sailing along a green West African coast, distant view"
TRADE="Portuguese and Akan traders exchanging brass bowls and cloth for gold on a beach, fifteenth century"
AKAN="Akan forest with tall trees and a narrow path, traders carrying loads, fifteenth century"
LEDGER="fifteenth century account book with columns of numbers and Portuguese writing, candlelight"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="fifteenth century portolan chart of the West African coast, candlelight"
SUGAR="sugar cane fields on a volcanic tropical island with a mill and smoke, sixteenth century"
PEPPER="sacks of West African pepper and spices on a dock, fifteenth century"
EP=[
seg("For its first fifty years, Portugal's trade with West Africa was mostly not about people. It was about gold, copper, cloth and pepper. And in a twist few people know, the Portuguese even sold captives to African buyers on the Gold Coast.",[GOLD,MANILLA],"wind",["fifty","gold","twist"]),
seg("How did a trade in gold become a trade in human beings? The answer is not one decision, but a slow shift in what made money.",[LEDGER,MAP],"fire",["gold","shift","money"]),
seg("Last episode, the fortress of Elmina rose on the Gold Coast in 1482, built by negotiation with the ruler Caramansa. Its first purpose was gold.",[ELMINA,GOLD],"fire",["Elmina","1482","gold"],"ACT ONE • THE GOLD YEARS"),
seg("How much gold? By the early fifteen hundreds, Portuguese records suggest that Elmina was sending tens of thousands of ounces of gold to Lisbon every year.",[LISBON,GOLD],"wind",["records","thousands","Lisbon"]),
seg("That gold was minted into coins like the cruzado. It helped pay for Portugal's voyages to India and its growing empire.",[MINT,CRUZADO],"fire",["minted","cruzado","India"]),
seg("And what did Portugal give in return? Brass and copper. Basins, bowls, bracelets, and a ring-shaped item called the manilla, which became a form of currency along the coast.",[BRASS,MANILLA],"wind",["brass","copper","manilla"]),
seg("Metals were valuable in West Africa. Brass and copper were melted and recast into jewellery, ritual objects and art. Some of the famous Benin bronzes were made from metal that arrived through this trade.",[MANILLA,OBA],"fire",["metals","recast","Benin"]),
seg("Portuguese traders discovered that African buyers were demanding customers. If the brass was poor quality or the wrong shape, they refused it. Ships sometimes carried goods home unsold.",[TRADE,BRASS],"wind",["demanding","refused","unsold"]),
seg("Cloth was the other major import, from North Africa, Europe and later India. Beads too. These were not trinkets. They were goods that people wanted and paid well for.",[CLOTH,TRADE],"wind",["cloth","beads","trinkets"]),
seg("Portugal also traded pepper from the Benin region and Upper Guinea, ivory, and other goods. Before 1500, people were part of the trade, but not its centre.",[PEPPER,RIVER],"fire",["pepper","ivory","centre"],"ACT TWO • THE TWIST"),
seg("Upper Guinea, around the rivers of Senegal and Gambia, was a different story. There, Portuguese traders had bought captives since the 1440s, and that trade continued alongside the gold.",[RIVER,MAP],"fire",["Senegal","Gambia","continued"]),
seg("Here is the part that surprises many. The Akan traders who brought gold to Elmina wanted labour. Gold mining and forest clearing needed many workers.",[AKAN,TRADE],"wind",["surprises","Akan","labour"]),
seg("So the Portuguese bought captives in other parts of the coast, especially around Benin and the rivers to the east, and shipped them to Elmina, where they were sold to Akan buyers in exchange for gold.",[CARAVEL,ELMINA],"fire",["bought","Benin","exchange"]),
seg("In other words, in these early decades, the Portuguese acted as carriers in a trade that moved people from one part of Africa to another. Historians estimate that thousands of people were moved this way.",[MAP,SCHOL],"wind",["carriers","Africa","thousands"]),
seg("This is uncomfortable to hear, and it should be told carefully. Slavery and servitude existed in many societies, in Africa, Europe, the Middle East and elsewhere, in very different forms.",[SCHOL,LEDGER],"fire",["uncomfortable","carefully","forms"]),
seg("What the Portuguese did was connect these systems, and turn them toward profit on a scale that would grow beyond anything before.",[MAP,LEDGER],"wind",["connect","profit","scale"]),
seg("Benin is a useful example. Around the early fifteen hundreds, the Oba of Benin restricted the sale of male captives to Europeans. Historians debate why, but it shows that African rulers could and did set limits.",[OBA,BENIN],"fire",["Benin","restricted","limits"],"ACT THREE • THE LIMITS"),
seg("Benin preferred to trade pepper, cloth and ivory, and to receive brass and guns. It stayed a powerful independent kingdom for centuries.",[BENIN,MANILLA],"wind",["pepper","ivory","independent"]),
seg("Benin's choice reminds us that the trade depended on African political decisions as well as European demand. Where rulers refused, the trade moved elsewhere along the coast.",[OBA,MAP],"wind",["choice","decisions","elsewhere"]),
seg("So what changed? Two things. First, the gold trade had limits. Supply depended on Akan producers, and other Europeans soon competed for it.",[GOLD,TRADE],"fire",["changed","limits","competed"],"ACT FOUR • WHAT CHANGED"),
seg("Second, and far more important, a new kind of economy was growing on islands off the African coast and later across the Atlantic. Sugar.",[SUGAR,CARAVEL],"wind",["economy","islands","sugar"]),
seg("Portugal had already learned sugar on the islands of Madeira, where plantations grew rapidly in the fifteenth century. The model was ready to move south.",[SUGAR,MAP],"fire",["Madeira","rapidly","south"]),
seg("Sugar plantations needed huge amounts of labour, all year round. And the people who ran them were looking for workers they could force to stay.",[SUGAR,LEDGER],"fire",["plantations","labour","force"]),
seg("Once sugar became profitable, the value of a human being in the ledgers of European merchants rose above the value of gold. That is the moment everything turned.",[LEDGER,GOLD],"wind",["profitable","ledgers","turned"]),
seg("Gold built Elmina. Sugar would build something much larger, and much darker, across the ocean.",[ELMINA,SUGAR],"fire",["gold","sugar","darker"]),
seg("Next episode, we go to a small island in the Gulf of Guinea, São Tomé, where Portugal built the first sugar plantation economy of the Atlantic world, and created the model that would spread to the Americas.",[SUGAR,MAP],"wind",["São Tomé","plantation","Americas"],"NEXT • THE SUGAR MACHINE"),
seg("For now, one question. If a trade can change from gold to people simply because the numbers change, who should be held responsible, the traders, the buyers, or the system?",[LEDGER,GOLD],"fire",["numbers","responsible","system"]),
]
adds=[(4,seg("Our sources include Portuguese trade records, royal letters, and the accounts of travellers. They are fragmentary, and the numbers are estimates, but the pattern is clear.",[LEDGER,SCHOL],"fire",["records","estimates","pattern"])),
(10,seg("Millions of manillas were shipped to West Africa over the following centuries. Some were still used as money in parts of Nigeria into the twentieth century.",[MANILLA,BRASS],"wind",["millions","Nigeria","twentieth"])),
(16,seg("Portuguese records show the crown carefully controlling this trade, licensing ships and taking taxes, as it did with gold.",[LEDGER,LISBON],"fire",["crown","licensing","taxes"])),
(22,seg("Some captives were also taken to Portugal and Spain, where they worked in households, ports and fields. By the early fifteen hundreds, Lisbon had a significant African population.",[LISBON,SCHOL],"wind",["Portugal","Lisbon","population"])),
(27,seg("This shows something important. The Atlantic slave trade was not inevitable. It grew because of choices, and the profits they promised.",[SCHOL,MAP],"fire",["inevitable","choices","profits"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("For its first fifty years, Portugal's trade with West Africa was mostly about gold.",[GOLD,ELMINA],"wind",["fifty","gold"]),
seg("By the early 1500s, Elmina was sending tens of thousands of ounces a year to Lisbon.",[LISBON,ELMINA],"fire",["thousands","Lisbon"]),
seg("That gold was minted into coins and helped fund voyages to India.",[MINT,CRUZADO],"wind",["minted","India"]),
seg("In return, Portugal traded brass, copper, cloth and beads.",[BRASS,CLOTH],"fire",["brass","cloth"]),
seg("People were part of the trade, but not yet its centre.",[MAP,LEDGER],"wind",["people","centre"]),
seg("Then sugar arrived, and the numbers changed.",[SUGAR,LEDGER],"fire",["sugar","numbers"]),
seg("Choices, not fate, turned the trade.",[SCHOL,MAP],"wind",["choices","fate"]),
seg("Full story in Season Three, Episode Four. How does a trade in gold become a trade in people?",[GOLD,LEDGER],"fire",["gold","people"]),
]
R2=[
seg("They were shaped like horseshoes, made of copper and brass, and they became money.",[MANILLA,BRASS],"wind",["horseshoes","money"]),
seg("Manillas were shipped to West Africa by the millions over the centuries.",[MANILLA,CARAVEL],"fire",["Manillas","millions"]),
seg("Metal was valuable, melted and recast into jewellery and art.",[MANILLA,OBA],"wind",["valuable","art"]),
seg("Some Benin bronzes were made from metal that arrived through this trade.",[OBA,BENIN],"fire",["Benin","bronzes"]),
seg("In parts of Nigeria, manillas were still used as money into the twentieth century.",[MANILLA,SCHOL],"wind",["Nigeria","twentieth"]),
seg("A trade object can outlive the trade itself.",[MANILLA,LEDGER],"fire",["object","outlive"]),
seg("Today, collectors and museums hold thousands.",[MANILLA,SCHOL],"wind",["collectors","thousands"]),
seg("Full story in Season Three, Episode Four. What else was once used as money?",[MANILLA,GOLD],"fire",["else","money"]),
]
R3=[
seg("In the early 1500s, the Oba of Benin said no.",[OBA,BENIN],"wind",["Oba","no"]),
seg("Benin restricted the sale of male captives to European traders.",[OBA,CARAVEL],"fire",["restricted","European"]),
seg("Historians still debate the exact reasons.",[SCHOL,BENIN],"wind",["debate","reasons"]),
seg("Instead, Benin traded pepper, cloth and ivory.",[PEPPER,BENIN],"fire",["pepper","ivory"]),
seg("It stayed a powerful independent kingdom for centuries.",[BENIN,OBA],"wind",["powerful","independent"]),
seg("African rulers could, and sometimes did, set limits on the trade.",[OBA,MAP],"fire",["rulers","limits"]),
seg("That part of the story is often left out.",[SCHOL,BENIN],"wind",["often","left"]),
seg("It kept its own priorities in trade with Europe.",[BENIN,PEPPER],"fire",["priorities","Europe"]),
seg("Its rulers bargained from strength.",[OBA,MANILLA],"wind",["rulers","strength"]),
seg("Full story in Season Three, Episode Four. Why did Benin draw the line where it did?",[OBA,BENIN],"fire",["Benin","line"]),
]
H=["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#Elmina","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Gold Before People: What Portugal Really Traded in West Africa at First | S03 EP04",
 "For its first fifty years, Portugal's West African trade was mostly gold, brass, copper, cloth and pepper. Then sugar changed the numbers. Benin set limits; the Portuguese moved captives between African coasts; and the ledgers turned.\n\nThe Contract • Season 3, Episode 4: Gold Before People.\nDocumented: Portuguese trade records from Elmina; Benin's restrictions on sales of male captives. Debated: volumes and Benin's reasons.\n\nWho is responsible when a trade changes because the numbers change?",H,
 "Manillas were still used as money in parts of Nigeria into the 20th century. Episode 5: São Tomé and the Sugar Machine."),
"R1":m(DATE,"R1","Portugal's Early West African Trade Was About Gold, Not People. Then It Changed | S03 EP04",
 "Gold, brass and the turn toward sugar.\nDocumented: Portuguese trade records."+"\n\nHow does a trade in gold become a trade in people?",["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#Elmina"],
 "Elmina's gold helped fund Portugal's voyages to India. Full story: S03 EP04."),
"R2":m(DATE,"R2","Manillas: The Horseshoe-Shaped Metal Money of West Africa | S03 EP04",
 "Copper and brass bracelets that became currency.\nDocumented: museum collections and trade records."+"\n\nWhat else was once used as money?",["#UntoldHistory","#AfricanHistory","#Manilla","#Nigeria"],
 "Some Benin bronzes used metal that arrived through this trade. Full story: S03 EP04."),
"R3":m(DATE,"R3","The Oba of Benin Who Restricted the Sale of Captives to Europeans | S03 EP04",
 "How Benin set limits on the early Atlantic trade.\nDocumented: Portuguese records. Debated: Benin's reasons."+"\n\nWhy did Benin draw the line where it did?",["#UntoldHistory","#AfricanHistory","#Benin","#Nigeria"],
 "Benin traded pepper, cloth and ivory instead. Full story: S03 EP04."),
}
write(D,TAG,"S03E04",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
