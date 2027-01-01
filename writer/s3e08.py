import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-28"; D="days/"+DATE; TAG="S03 • EP. 08"
ELMINA="whitewashed Elmina Castle on a rocky point of the Ghana coast, fishing canoes on the beach, morning"
DUTCHSHIPS="seventeenth century Dutch warships with orange white blue flags anchored off a West African coast"
HILL="green hill overlooking Elmina castle on the Ghana coast, small fort on top, seventeenth century"
COENRAADSBURG="small square seventeenth century fort on a hill above Elmina, Ghana"
SOLDIERS="seventeenth century Dutch soldiers with muskets and broad hats landing on a beach, distant view"
CANNON="seventeenth century cannon firing from a hilltop, smoke drifting, distant view"
WIC="seventeenth century Dutch West India Company directors meeting in Amsterdam, black clothes and white collars"
AMSTERDAM="Amsterdam harbour in the seventeenth century with tall ships and gabled warehouses"
FANTE="seventeenth century Fante and Eguafo warriors with shields and muskets on the Gold Coast, distant view"
BRAZIL="Dutch colonial Recife in Brazil with sugar mills and ships, seventeenth century, distant view"
LUANDA="seventeenth century Luanda harbour with Portuguese fort and ships, Angola"
GOLD="West African gold dust and small gold ornaments on a cloth, warm light"
LEDGER="seventeenth century Dutch account book with columns of numbers, candlelight"
MAP="seventeenth century Dutch map of the Gold Coast with forts marked, candlelight"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
FORTS="chain of European coastal forts along the Ghana shoreline, aerial view, haze"
CHURCH="small Dutch Reformed church building inside a fortress courtyard, Ghana"
TOURISTS="visitors in the courtyard of Elmina Castle, present day, solemn"
EP=[
seg("In August 1637, Dutch soldiers dragged cannons up a hill above Elmina Castle and opened fire. Within days, the Portuguese fortress that had stood for a hundred and fifty years surrendered.",[CANNON,ELMINA],"wind",["1637","cannons","surrendered"]),
seg("The Dutch had arrived. And with them, the Atlantic trade entered a new phase, run not by kings but by a company with shareholders.",[DUTCHSHIPS,WIC],"fire",["Dutch","company","shareholders"]),
seg("Last episode, Spain's asiento turned the trade into a contract. Now we see a European rivalry fight over the African coast itself.",[MAP,DUTCHSHIPS],"fire",["asiento","rivalry","coast"],"ACT ONE • THE NEW RIVAL"),
seg("In the late fifteen hundreds, the Dutch Republic was fighting for independence from Spain. Since Portugal shared a king with Spain from 1580, Portuguese possessions became Dutch targets.",[AMSTERDAM,MAP],"wind",["Republic","independence","targets"]),
seg("Dutch merchants were already trading on the Gold Coast by the 1590s, offering cheaper and better goods than the Portuguese. African traders welcomed the competition.",[DUTCHSHIPS,GOLD],"fire",["1590s","cheaper","competition"]),
seg("In 1621, the Dutch founded the West India Company, the WIC, a chartered company with a monopoly on Dutch trade in the Atlantic. It was funded by investors, and it was built for war as well as trade.",[WIC,LEDGER],"wind",["1621","WIC","investors"]),
seg("Unlike the Portuguese crown, the WIC answered to shareholders in cities like Amsterdam and Middelburg. Profit was not a side effect. It was the reason the company existed.",[WIC,AMSTERDAM],"fire",["shareholders","Amsterdam","profit"]),
seg("The WIC's strategy was bold: attack Portugal's Atlantic empire at its key points. Sugar in Brazil. People in Angola. Gold on the Gold Coast.",[BRAZIL,LUANDA],"fire",["strategy","Brazil","Angola"],"ACT TWO • THE ATTACK"),
seg("A first Dutch attack on Elmina in 1625 failed badly. Portuguese defenders and their African allies drove the Dutch off with heavy losses.",[SOLDIERS,FANTE],"wind",["1625","failed","allies"]),
seg("The Dutch learned. By 1637, they had captured part of northeastern Brazil, including the sugar region of Pernambuco. Their governor there, Johan Maurits, sent a fleet to take Elmina.",[BRAZIL,DUTCHSHIPS],"fire",["1637","Pernambuco","Maurits"]),
seg("This time, the Dutch secured African allies first, including soldiers from the nearby Eguafo kingdom and other groups who resented the Portuguese.",[FANTE,SOLDIERS],"wind",["allies","Eguafo","resented"]),
seg("The fleet carried around eight hundred soldiers. A force that size would have been useless without allies who knew the land.",[SOLDIERS,FANTE],"fire",["eight hundred","useless","land"]),
seg("They landed and took the hill of Saint Iago overlooking the castle. From there, their cannons could fire straight into the fortress.",[HILL,CANNON],"fire",["hill","Iago","cannons"]),
seg("The Portuguese garrison was small and poorly supplied. After a short bombardment, the governor surrendered on the twenty-ninth of August 1637. The defenders were allowed to leave.",[ELMINA,SOLDIERS],"wind",["small","surrendered","leave"]),
seg("Notice the key factor: African allies. On the Gold Coast, Europeans could not hold forts without local support. Every shift in power depended on African political choices.",[FANTE,MAP],"fire",["allies","support","choices"],"ACT THREE • WHAT CHANGED"),
seg("For the Portuguese, the loss was a deep blow. Elmina had been the jewel of their West African trade, the place where the gold of the Akan forest had flowed for generations.",[ELMINA,GOLD],"wind",["blow","jewel","generations"]),
seg("By 1642, the Dutch had taken the remaining Portuguese forts on the Gold Coast. Elmina became the WIC's headquarters in West Africa.",[FORTS,ELMINA],"wind",["1642","forts","headquarters"]),
seg("And the business changed. Under the Portuguese, Elmina was mainly about gold. The Dutch needed enslaved labour for their new sugar lands in Brazil, and later for the Caribbean.",[GOLD,BRAZIL],"fire",["gold","labour","Caribbean"]),
seg("In 1641, the Dutch also captured Luanda in Angola, the biggest Portuguese source of captives. For a few years, the WIC controlled both ends of a vast trade.",[LUANDA,DUTCHSHIPS],"wind",["1641","Luanda","both"]),
seg("Elmina Castle itself was expanded. The Dutch built a fort on the hill they had attacked from, called Coenraadsburg. Inside the castle, spaces were used to hold captives before ships arrived.",[COENRAADSBURG,ELMINA],"fire",["expanded","Coenraadsburg","hold"]),
seg("The Dutch also got the asiento indirectly, supplying Spanish America through their Caribbean base at Curaçao, which became a major trading hub.",[DUTCHSHIPS,MAP],"wind",["asiento","Curaçao","hub"]),
seg("Dutch traders also kept buying gold, ivory and other goods. Gold remained important on this coast for decades. But over time, the trade in people came to dominate the business of the forts.",[GOLD,LEDGER],"wind",["gold","decades","dominate"]),
seg("The Portuguese fought back. In 1648, a Brazilian-Portuguese force retook Luanda. By 1654, the Dutch were expelled from Brazil too. But the Gold Coast stayed Dutch for over two centuries.",[LUANDA,BRAZIL],"fire",["1648","1654","centuries"],"ACT FOUR • THE LONG CONSEQUENCE"),
seg("The coast filled with rival forts: Dutch, English, Danish, Swedish, Brandenburger. More than thirty European forts and castles were built along a few hundred kilometres of the Gold Coast.",[FORTS,MAP],"wind",["rival","thirty","kilometres"]),
seg("Each fort competed for African trading partners, and African states such as the Fante, and later the Asante, used that competition to their advantage, setting prices and terms.",[FANTE,FORTS],"fire",["competed","Asante","terms"]),
seg("The Dutch sold Elmina and their other Gold Coast forts to Britain in 1872. Today, Elmina Castle stands as a UNESCO World Heritage Site and memorial, its walls holding the story of both empires.",[TOURISTS,ELMINA],"wind",["1872","UNESCO","memorial"]),
seg("So the capture of Elmina was more than a battle. It marked the moment when the Atlantic trade passed from royal crowns to joint-stock companies, with investors, dividends, and annual reports.",[WIC,LEDGER],"fire",["crowns","companies","dividends"]),
seg("Next episode, England enters the trade in force with a chartered company backed by royalty and shareholders: the Royal African Company.",[WIC,LEDGER],"wind",["England","chartered","Royal"],"NEXT • THE ROYAL AFRICAN COMPANY"),
seg("For now, one question. When ownership of a fortress changed from one empire to another, did anything change for the people inside its walls?",[ELMINA,COENRAADSBURG],"fire",["ownership","empire","walls"]),
]
adds=[(5,seg("Our sources include Dutch WIC records, Portuguese reports, and accounts of the siege. They agree on the main events.",[LEDGER,SCHOL],"fire",["WIC","records","siege"])),
(11,seg("Johan Maurits ran Dutch Brazil as a showcase colony, with scientists and painters. Its prosperity depended on sugar, and on enslaved labour.",[BRAZIL,WIC],"wind",["Maurits","showcase","sugar"])),
(22,seg("A Dutch church was set up inside the castle, a sign of how religion changed with the flag, while the trade itself continued.",[CHURCH,ELMINA],"wind",["church","flag","continued"])),
(27,seg("For African communities near the forts, life was shaped by trade, alliances, and conflict among the European newcomers, who were often dependent on their African hosts for food, water and labour.",[FANTE,FORTS],"fire",["communities","dependent","hosts"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("In 1637, Dutch cannons on a hill forced Elmina Castle to surrender.",[CANNON,ELMINA],"wind",["1637","surrender"]),
seg("The Portuguese fortress had stood for a hundred and fifty years.",[ELMINA,MAP],"fire",["hundred","fifty"]),
seg("A first Dutch attack in 1625 had failed.",[SOLDIERS,FANTE],"wind",["1625","failed"]),
seg("This time, they won African allies first, and took the hill overlooking the castle.",[FANTE,HILL],"fire",["allies","hill"]),
seg("Without local support, no European could hold a fort on this coast.",[FANTE,FORTS],"wind",["local","support"]),
seg("The Dutch then turned Elmina toward supplying labour for sugar.",[BRAZIL,ELMINA],"fire",["labour","sugar"]),
seg("It stayed Dutch until 1872.",[ELMINA,TOURISTS],"wind",["Dutch","1872"]),
seg("Full story in Season Three, Episode Eight. Who really decided who held the coast?",[FANTE,MAP],"fire",["decided","coast"]),
]
R2=[
seg("Along a few hundred kilometres of Ghana's coast, Europeans built more than thirty forts.",[FORTS,MAP],"wind",["thirty","forts"]),
seg("Portuguese, Dutch, English, Danish, Swedish and Brandenburger flags all flew there.",[FORTS,DUTCHSHIPS],"fire",["Dutch","Danish"]),
seg("Each fort competed for African trading partners.",[FORTS,FANTE],"wind",["competed","partners"]),
seg("States like the Fante and Asante used the rivalry to set prices and terms.",[FANTE,GOLD],"fire",["Fante","Asante"]),
seg("Many of these forts still stand today, listed together as a UNESCO site.",[TOURISTS,FORTS],"wind",["stand","UNESCO"]),
seg("No coastline in Africa has so many.",[FORTS,MAP],"fire",["coastline","many"]),
seg("Each one tells part of the same story.",[ELMINA,FORTS],"wind",["each","story"]),
seg("Full story in Season Three, Episode Eight. Why did so many empires crowd onto one coast?",[FORTS,MAP],"fire",["empires","coast"]),
]
R3=[
seg("In 1621, the Dutch built a company designed for both trade and war.",[WIC,AMSTERDAM],"wind",["1621","company"]),
seg("The West India Company had a monopoly on Dutch trade in the Atlantic.",[WIC,LEDGER],"fire",["West India","monopoly"]),
seg("It was funded by investors who expected returns.",[LEDGER,AMSTERDAM],"wind",["investors","returns"]),
seg("Its plan was to attack Portugal's empire: sugar in Brazil, people in Angola, gold in Ghana.",[BRAZIL,LUANDA],"fire",["Brazil","Angola"]),
seg("Within twenty years, it held parts of all three.",[MAP,DUTCHSHIPS],"wind",["twenty","three"]),
seg("Shareholders in Amsterdam profited from a trade they never saw.",[AMSTERDAM,LEDGER],"fire",["shareholders","never"]),
seg("Distance made complicity easy.",[SCHOL,LEDGER],"wind",["distance","complicity"]),
seg("Full story in Season Three, Episode Eight. Are investors responsible for what their money does?",[WIC,LEDGER],"fire",["investors","responsible"]),
]
H=["#UntoldHistory","#AfricanHistory","#Elmina","#DutchHistory","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","1637: How the Dutch Captured Elmina Castle From Portugal | S03 EP08",
 "In August 1637, Dutch West India Company forces and their African allies took the hill above Elmina and forced the Portuguese to surrender. The Dutch turned the castle toward supplying labour for sugar, and held it until 1872.\n\nThe Contract • Season 3, Episode 8: The Dutch Take Elmina.\nDocumented: WIC and Portuguese records of 1625 and 1637; sale of Dutch forts to Britain in 1872.\n\nWhen a fortress changed empires, did anything change for the people inside its walls?",H,
 "More than thirty European forts and castles were built along the Gold Coast. Episode 9: The Royal African Company."),
"R1":m(DATE,"R1","Elmina Castle Fell to the Dutch in 1637. African Allies Decided It | S03 EP08",
 "How the Dutch took Elmina after failing in 1625.\nDocumented: WIC and Portuguese records."+"\n\nWho really decided who held the coast?",["#UntoldHistory","#AfricanHistory","#Elmina","#Ghana"],
 "The Dutch attacked from the hill of Saint Iago. Full story: S03 EP08."),
"R2":m(DATE,"R2","Ghana's Coast of Forts: More Than Thirty European Castles in One Region | S03 EP08",
 "Rival European forts on the Gold Coast and the African states that played them.\nDocumented: UNESCO World Heritage listing."+"\n\nWhy did so many empires crowd onto one coast?",["#UntoldHistory","#AfricanHistory","#Ghana","#Elmina"],
 "The Fante and Asante used European rivalry to set terms. Full story: S03 EP08."),
"R3":m(DATE,"R3","The Dutch West India Company: Built in 1621 for Trade and War | S03 EP08",
 "Shareholders, monopoly and the Atlantic strategy.\nDocumented: WIC charter and records."+"\n\nAre investors responsible for what their money does?",["#UntoldHistory","#AtlanticHistory","#DutchHistory","#WhatReallyHappened"],
 "The WIC held parts of Brazil, Angola and the Gold Coast at once. Full story: S03 EP08."),
}
write(D,TAG,"S03E08",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
