import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-27"; D="days/"+DATE; TAG="S03 • EP. 07"
CHARLES="young Spanish King Charles the First in black velvet and gold chain of office, throne room, 1518"
CONTRACT="sixteenth century Spanish legal contract with seals and signatures on parchment, close up"
SEVILLE="Seville harbour on the Guadalquivir river in the sixteenth century with galleons and merchants"
CASA="Casa de Contratación trade house in Seville, officials at desks with ledgers, sixteenth century"
LASCASAS="sixteenth century Spanish Dominican friar in white and black habit writing at a desk"
CARIB="Caribbean island coast with a Spanish colonial town and galleons, sixteenth century, distant view"
GENOESE="Genoese bankers in rich robes counting coins in a counting house, sixteenth century"
LEDGER="sixteenth century account book with columns of numbers, candlelight"
SHIPS="Spanish galleons sailing across the Atlantic, distant view, dramatic clouds"
PORTUGAL="Portuguese merchants and Spanish officials signing an agreement at a table, seventeenth century"
CARTAGENA="Cartagena de Indias port with stone fortifications, colonial era, distant view"
UTRECHT="1713 European diplomats signing the Treaty of Utrecht in a grand hall"
SOUTHSEA="London South Sea Company office with traders and share certificates, 1720"
BUBBLE="crowded London Exchange Alley with speculators waving papers, 1720"
MAP="sixteenth century map of the Atlantic with Spain, Africa and the Caribbean, candlelight"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
COUNCIL="Spanish Council of the Indies in session, officials in black around a table, sixteenth century"
MINE="Spanish colonial silver mine in the Andes with mountains, sixteenth century, distant view"
EP=[
seg("In 1518, a Spanish king signed a licence that allowed four thousand enslaved Africans to be shipped to the Americas. It was the start of a legal contract system that would run for almost two centuries.",[CHARLES,CONTRACT],"wind",["1518","licence","contract"]),
seg("The system had a name: the asiento. And it turned human lives into a tradeable government contract, bought and sold by companies and even nations.",[CONTRACT,LEDGER],"fire",["asiento","tradeable","nations"]),
seg("Last episode, Afonso of Kongo begged Portugal to stop its merchants. Portugal did not. Now the trade was about to cross the Atlantic in a new way, through Spanish law.",[MAP,SHIPS],"fire",["Afonso","Atlantic","law"],"ACT ONE • WHY SPAIN NEEDED A CONTRACT"),
seg("By 1518, Spain ruled islands in the Caribbean, including Hispaniola and Cuba. Spanish colonists forced the Indigenous Taíno people to work in mines and fields.",[CARIB,MINE],"wind",["Caribbean","Hispaniola","Taíno"]),
seg("Disease, overwork and violence caused the Indigenous population to collapse catastrophically within a few decades. Colonists looked for other workers.",[CARIB,SCHOL],"fire",["disease","collapse","workers"]),
seg("Here is a painful irony. Some who campaigned to protect Indigenous people, including at first the friar Bartolomé de las Casas, suggested bringing enslaved Africans instead. Las Casas later deeply regretted this and condemned African slavery too.",[LASCASAS,SCHOL],"wind",["irony","Las Casas","regretted"]),
seg("But Spain had a problem. Under the papal bulls and the 1494 Treaty of Tordesillas, Africa was Portugal's zone. Spain had no trading forts on the African coast.",[MAP,PORTUGAL],"fire",["problem","Tordesillas","forts"]),
seg("The Spanish crown also did not want to lose control or tax revenue. A licence system let it keep both, while others took the risk and did the work.",[COUNCIL,LEDGER],"fire",["control","revenue","risk"]),
seg("So Spain did what governments do when they want something done without doing it themselves. It sold a licence.",[COUNCIL,CONTRACT],"wind",["licence","sold","themselves"]),
seg("In 1518, King Charles the First granted a licence to one of his Flemish courtiers to ship four thousand enslaved Africans to the Spanish Indies. The courtier sold it on to Genoese merchants for a profit.",[CHARLES,GENOESE],"fire",["Charles","Flemish","Genoese"],"ACT TWO • THE LICENCE"),
seg("The Flemish courtier never touched a ship. He simply held a royal favour and sold it.",[CHARLES,GENOESE],"wind",["courtier","favour","sold"]),
seg("Notice what just happened. The right to transport people became a piece of paper that could be resold, like a bond or a share. That is the heart of the asiento.",[CONTRACT,LEDGER],"wind",["right","resold","heart"]),
seg("Over the following decades, Spain issued many such licences. The word asiento, meaning a contract or agreement, came to describe the main monopoly contract to supply enslaved Africans to Spanish America.",[COUNCIL,CONTRACT],"fire",["licences","asiento","monopoly"]),
seg("The crown earned money twice: from selling the contract, and from taxes on every person transported. Royal officials counted people in a unit called the pieza de India, a measure based on an adult in prime health.",[LEDGER,CASA],"wind",["twice","taxes","pieza"]),
seg("That accounting term tells you everything. People were converted into units for tax purposes. The language of bureaucracy hid the reality.",[LEDGER,SCHOL],"fire",["accounting","units","bureaucracy"]),
seg("Contractors had to pay the crown large sums up front, and then deliver a set number of people over several years. If they failed, they paid penalties. It was organised exactly like a supply contract for grain or timber.",[CONTRACT,GENOESE],"fire",["up front","penalties","supply"]),
seg("Who held the asiento? For long periods, Portuguese merchants, because they had the African trading networks. Between 1580 and 1640, when Spain and Portugal shared a king, Portuguese contractors dominated.",[PORTUGAL,SHIPS],"wind",["Portuguese","1580","dominated"],"ACT THREE • THE BUSINESS"),
seg("Ports like Cartagena in present-day Colombia and Veracruz in Mexico became official arrival points. From there, people were sent to mines, cities and plantations across Spanish America.",[CARTAGENA,MINE],"fire",["Cartagena","Veracruz","mines"]),
seg("And since the official system was expensive and limited, smuggling flourished. Dutch, English and French traders sold to Spanish colonies illegally, often with the help of local officials.",[SHIPS,CARIB],"wind",["smuggling","Dutch","officials"]),
seg("Over its lifetime, the asiento system and the trade around it carried hundreds of thousands of Africans to Spanish America. Historians' estimates vary, partly because so much of the trade was smuggled and never recorded.",[SCHOL,MAP],"wind",["hundreds","estimates","smuggled"]),
seg("Later, the asiento became a prize in international diplomacy. In 1713, at the end of the War of the Spanish Succession, the Treaty of Utrecht gave Britain the asiento for thirty years.",[UTRECHT,CONTRACT],"fire",["prize","1713","Britain"],"ACT FOUR • A PRIZE OF NATIONS"),
seg("Britain handed it to the South Sea Company. The company's shares soared on expectations of profit, and in 1720 the famous South Sea Bubble burst, ruining many investors.",[SOUTHSEA,BUBBLE],"wind",["South Sea","1720","Bubble"]),
seg("The company's real asiento trade was smaller than investors imagined. But the episode shows how deeply this contract was tied into European finance and politics.",[SOUTHSEA,LEDGER],"fire",["smaller","finance","politics"]),
seg("The asiento finally ended for Britain in 1750, when Spain bought out the remaining rights. By then, the Atlantic trade was larger than ever, dominated by British, French and Portuguese ships.",[UTRECHT,SHIPS],"fire",["1750","bought","larger"]),
seg("From a courtier's licence in 1518 to a treaty between great powers in 1713, the asiento turned a human catastrophe into an ordinary item of trade law. That normalisation is part of what made the trade so hard to stop.",[CONTRACT,UTRECHT],"wind",["licence","normalisation","stop"]),
seg("Next episode, a new power arrives on the Gold Coast. In 1637, the Dutch attack and capture Elmina, the Portuguese fortress we saw built in Episode Three.",[SHIPS,MAP],"wind",["Dutch","1637","Elmina"],"NEXT • THE DUTCH TAKE ELMINA"),
seg("For now, one question. When a crime becomes a contract with stamps and taxes, does it become easier for ordinary people to look away?",[CONTRACT,LEDGER],"fire",["crime","contract","away"]),
]
adds=[(5,seg("Our sources include Spanish royal decrees, contracts and port records, many held in the General Archive of the Indies in Seville.",[CASA,SCHOL],"fire",["decrees","records","Seville"])),
(12,seg("The House of Trade in Seville oversaw Atlantic commerce, recording ships, cargoes and taxes in meticulous detail.",[CASA,SEVILLE],"wind",["Seville","recording","meticulous"])),
(18,seg("Enslaved Africans in Spanish America also resisted, escaped, formed free communities, bought their freedom, and built families and cultures that shaped the region forever.",[CARIB,SCHOL],"fire",["resisted","freedom","cultures"])),
(23,seg("The War of Jenkins' Ear in 1739 between Britain and Spain was partly sparked by disputes over trade and smuggling linked to the asiento.",[SHIPS,UTRECHT],"wind",["1739","Jenkins","disputes"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("In 1518, a Spanish king turned the transport of human beings into a resellable licence.",[CHARLES,CONTRACT],"wind",["1518","licence"]),
seg("Charles the First granted a courtier the right to ship four thousand enslaved Africans to the Americas.",[CHARLES,SHIPS],"fire",["four thousand","Americas"]),
seg("The courtier sold the licence to Genoese merchants for a profit.",[GENOESE,CONTRACT],"wind",["sold","Genoese"]),
seg("This became the asiento, Spain's contract system for the trade.",[COUNCIL,CONTRACT],"fire",["asiento","contract"]),
seg("The crown earned from the contract and from taxes on every person.",[LEDGER,CASA],"wind",["crown","taxes"]),
seg("It lasted almost two centuries.",[CONTRACT,MAP],"fire",["two","centuries"]),
seg("Paperwork made a catastrophe look ordinary.",[LEDGER,SCHOL],"wind",["paperwork","ordinary"]),
seg("Full story in Season Three, Episode Seven. Can a law make a wrong look normal?",[CONTRACT,COUNCIL],"fire",["law","normal"]),
]
R2=[
seg("In 1720, one of history's most famous financial crashes was tied to the slave trade.",[BUBBLE,SOUTHSEA],"wind",["1720","crash"]),
seg("Britain won the asiento contract in the 1713 Treaty of Utrecht.",[UTRECHT,CONTRACT],"fire",["asiento","Utrecht"]),
seg("It gave the contract to the South Sea Company.",[SOUTHSEA,CONTRACT],"wind",["South Sea","Company"]),
seg("Investors expected huge profits, and the share price soared.",[BUBBLE,LEDGER],"fire",["investors","soared"]),
seg("Then the South Sea Bubble burst, ruining many investors.",[BUBBLE,SCHOL],"wind",["burst","ruining"]),
seg("Even Isaac Newton is said to have lost a fortune.",[BUBBLE,SOUTHSEA],"fire",["Newton","fortune"]),
seg("Behind the speculation was a trade in human lives.",[SHIPS,LEDGER],"wind",["speculation","lives"]),
seg("Full story in Season Three, Episode Seven. How far did the trade reach into ordinary finance?",[SOUTHSEA,LEDGER],"fire",["reach","finance"]),
]
R3=[
seg("Spanish officials counted enslaved people in a unit called the pieza de India.",[LEDGER,CASA],"wind",["pieza","India"]),
seg("It was based on an adult in prime health.",[LEDGER,SCHOL],"fire",["adult","health"]),
seg("Children, older people and the sick counted as fractions of a pieza.",[LEDGER,LEDGER],"wind",["fractions","pieza"]),
seg("The unit was used for contracts and taxes under the asiento system.",[CONTRACT,COUNCIL],"fire",["contracts","taxes"]),
seg("Bureaucratic language turned people into numbers on a page.",[LEDGER,CASA],"wind",["language","numbers"]),
seg("Historians study these records to recover the scale of the trade.",[SCHOL,CASA],"fire",["records","scale"]),
seg("The same ledgers that hid lives now help reveal them.",[LEDGER,SCHOL],"wind",["ledgers","reveal"]),
seg("Full story in Season Three, Episode Seven. What does the language of power hide today?",[LEDGER,COUNCIL],"fire",["language","hide"]),
]
H=["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#SpanishEmpire","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","The Asiento: How Spain Turned the Slave Trade Into a Government Contract | S03 EP07",
 "In 1518 Charles I of Spain granted a licence to ship 4,000 enslaved Africans to the Americas, and it was resold to Genoese merchants. The asiento contract system lasted nearly two centuries, passed to Britain in 1713, and was tied to the South Sea Bubble of 1720.\n\nThe Contract • Season 3, Episode 7: The Asiento.\nDocumented: Spanish royal licences and contracts; Treaty of Utrecht (1713); South Sea Company. Debated: total numbers transported under the asiento.\n\nWhen a crime becomes a contract with stamps and taxes, is it easier to look away?",H,
 "Las Casas later regretted his early suggestion and condemned African slavery too. Episode 8: The Dutch take Elmina, 1637."),
"R1":m(DATE,"R1","Charles I of Spain's 1518 Licence: How the Asiento System Began | S03 EP07",
 "A resellable licence that became a two-century contract system.\nDocumented: Spanish royal records."+"\n\nCan a law make a wrong look normal?",["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#SpanishEmpire"],
 "The first licence was resold to Genoese merchants. Full story: S03 EP07."),
"R2":m(DATE,"R2","The South Sea Bubble of 1720 and the Asiento Contract Behind It | S03 EP07",
 "How a famous financial crash was linked to the slave trade.\nDocumented: Treaty of Utrecht; South Sea Company records."+"\n\nHow far did the trade reach into ordinary finance?",["#UntoldHistory","#AtlanticHistory","#FinancialHistory","#WhatReallyHappened"],
 "Britain won the asiento for 30 years in 1713. Full story: S03 EP07."),
"R3":m(DATE,"R3","Pieza de India: The Accounting Unit That Turned People Into Numbers | S03 EP07",
 "Bureaucracy and the language of the asiento.\nDocumented: Spanish colonial records."+"\n\nWhat does the language of power hide today?",["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#HistoryDocumentary"],
 "These same records now help historians measure the trade's scale. Full story: S03 EP07."),
}
write(D,TAG,"S03E07",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
