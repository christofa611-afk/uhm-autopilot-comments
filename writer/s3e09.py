import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-29"; D="days/"+DATE; TAG="S03 • EP. 09"
CHARLES2="King Charles the Second of England in a long curled wig and rich robes, throne room, 1660s"
JAMES="James Duke of York in a wig and naval uniform, seventeenth century portrait style"
CHARTER="seventeenth century English royal charter on parchment with a large wax seal and ribbon"
LONDON="London riverside in the 1670s with sailing ships and warehouses on the Thames"
AFRICAHOUSE="seventeenth century London company headquarters with merchants and clerks at desks"
SHAREHOLDERS="seventeenth century English shareholders meeting in a wood-panelled hall, wigs and coats"
LEDGER="seventeenth century English account book with columns of numbers, candlelight"
GUINEA="gold guinea coin of Charles the Second with an elephant mark, close up"
CAPECOAST="Cape Coast Castle, a large white fortress on the Ghana coast with cannons facing the sea"
SHIPS="English sailing ships leaving the Thames, seventeenth century, distant view"
BARBADOS="Barbados sugar plantation landscape with a windmill, seventeenth century, distant view"
JAMAICA="Port Royal Jamaica harbour, seventeenth century, ships and houses"
PARLIAMENT="English Parliament debating in the House of Commons, 1690s"
INTERLOPERS="independent English merchant ship sailing toward a West African coast, seventeenth century"
MAP="seventeenth century English map of the Atlantic triangle with Britain, Africa and the Caribbean"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
STATUE="empty stone plinth in a modern city square, statue removed, overcast day"
PEPYS="seventeenth century English gentleman writing a diary by candlelight"
EP=[
seg("In 1672, a group of English aristocrats and merchants formed a company with one purpose: to dominate trade with West Africa. Its governor was the king's brother. Its shareholders included the king.",[CHARTER,CHARLES2],"wind",["1672","company","king"]),
seg("It was called the Royal African Company. And over the next decades, it shipped more enslaved Africans across the Atlantic than any other single institution in that era.",[AFRICAHOUSE,SHIPS],"fire",["Royal","African","Company"]),
seg("Last episode, the Dutch West India Company took Elmina, showing how companies, not just crowns, now drove the trade. England was about to build its own.",[MAP,LEDGER],"fire",["Dutch","companies","England"],"ACT ONE • THE CHARTER"),
seg("In 1660, the monarchy was restored in England, with Charles the Second on the throne. Royal finances were weak. Charles and his circle looked for new sources of wealth.",[CHARLES2,LONDON],"wind",["1660","restored","wealth"]),
seg("That same year, a company called the Company of Royal Adventurers into Africa was chartered. At first it focused on gold. It soon expanded into the trade in people, and fell into debt during war with the Dutch.",[CHARTER,LEDGER],"fire",["Adventurers","gold","debt"]),
seg("In 1672, it was replaced by a new and better-funded body: the Royal African Company. Its royal charter gave it a monopoly on English trade along thousands of kilometres of the African coast.",[CHARTER,MAP],"wind",["1672","charter","monopoly"]),
seg("Its governor was James, Duke of York, the king's brother and future King James the Second. Investors included nobles, merchants, and the philosopher John Locke.",[JAMES,SHAREHOLDERS],"fire",["James","nobles","Locke"]),
seg("That detail matters. Some of the most respected figures of the age, including a thinker famous for writing about liberty, held shares in this trade.",[SHAREHOLDERS,SCHOL],"wind",["respected","liberty","shares"]),
seg("The diarist Samuel Pepys, a naval official of the time, also recorded his involvement with the earlier African company in his famous diary. The trade was discussed openly in polite society, as a normal investment.",[PEPYS,SHAREHOLDERS],"wind",["Pepys","diary","investment"]),
seg("How did the company work? It raised money by selling shares. It built and maintained forts on the African coast, its headquarters being Cape Coast Castle in present-day Ghana.",[AFRICAHOUSE,CAPECOAST],"fire",["shares","forts","Cape Coast"],"ACT TWO • THE MACHINE"),
seg("Its ships carried goods from England to Africa: cloth, metal goods, guns and alcohol. These were traded for gold, ivory, and captives.",[SHIPS,LEDGER],"wind",["cloth","guns","captives"]),
seg("The captives were carried to English colonies in the Caribbean and North America, especially Barbados and Jamaica, where sugar plantations were expanding fast.",[BARBADOS,JAMAICA],"fire",["Caribbean","Barbados","Jamaica"]),
seg("Gold from Africa was turned into coins at the Royal Mint. The famous gold guinea coin got its name from the Guinea coast, and some carried a small elephant symbol showing the gold came from the company.",[GUINEA,LEDGER],"wind",["guinea","Mint","elephant"]),
seg("The company kept careful accounts of everything: ships, goods, prices, deaths at sea, and sales in the colonies. Those ledgers read like any other business, which is exactly what makes them so chilling.",[LEDGER,AFRICAHOUSE],"fire",["accounts","ledgers","chilling"]),
seg("Historians estimate that between 1672 and 1731, the Royal African Company transported around one hundred and eighty thousand to one hundred and ninety thousand Africans.",[SCHOL,MAP],"wind",["estimate","1672","thousand"]),
seg("African rulers and merchants on the coast negotiated hard with the company, demanding particular goods, fixing prices and sometimes closing trade. The company's forts depended on their goodwill.",[CAPECOAST,MAP],"wind",["rulers","negotiated","goodwill"]),
seg("But the company had a weakness: its monopoly was hated by other English merchants, who wanted a share of the trade. These independent traders were called interlopers.",[INTERLOPERS,SHAREHOLDERS],"fire",["weakness","hated","interlopers"],"ACT THREE • THE MONOPOLY BREAKS"),
seg("Colonists in the Caribbean complained constantly that the company sent too few people and charged too much.",[BARBADOS,LEDGER],"fire",["complained","few","much"]),
seg("Interlopers often undercut the company, and many colonists preferred them, because they delivered more captives at lower prices.",[INTERLOPERS,BARBADOS],"wind",["undercut","colonists","prices"]),
seg("After the Glorious Revolution of 1688 removed James the Second from the throne, the company lost its royal protector. Parliament began to debate the monopoly.",[PARLIAMENT,JAMES],"fire",["1688","protector","Parliament"]),
seg("In 1698, Parliament opened the trade to any English merchant who paid a ten percent duty to the company for fort upkeep. The so-called free trade in enslaved people followed.",[PARLIAMENT,CHARTER],"wind",["1698","ten percent","free trade"]),
seg("And here is the grim result. Ending the monopoly made the trade much bigger. Independent merchants from London, Bristol and later Liverpool flooded in. The volume of the British trade rose sharply in the eighteenth century.",[SHIPS,LONDON],"fire",["grim","bigger","Liverpool"]),
seg("Ports like Bristol and Liverpool grew rich on this trade. Their banks, shipbuilders, rope makers and sugar refiners all depended on it, as we will see next episode.",[LONDON,SHIPS],"fire",["Bristol","banks","refiners"]),
seg("Britain became the largest carrier of enslaved Africans across the Atlantic in the eighteenth century. The Royal African Company declined, and was finally dissolved in 1752.",[MAP,SCHOL],"wind",["largest","declined","1752"],"ACT FOUR • THE LEGACY"),
seg("In 2020, the Bank of England and other institutions acknowledged historic links to the trade, as research revealed how widely its profits had spread through British society.",[SCHOL,LONDON],"wind",["2020","acknowledged","research"]),
seg("Its legacy is still debated in Britain today. Statues and buildings linked to its investors have been questioned, renamed or removed, and institutions have studied their own historic links to the trade.",[STATUE,SCHOL],"fire",["debated","statues","institutions"]),
seg("Next episode, we follow the money further: the insurers, banks and port cities that profited from the trade at a distance, including Bristol, Liverpool and Nantes.",[LONDON,LEDGER],"wind",["insurers","banks","Nantes"],"NEXT • FOLLOWING THE MONEY"),
seg("For now, one question. If a company is owned by respected people and approved by the law, can it still be doing something deeply wrong?",[SHAREHOLDERS,CHARTER],"fire",["respected","law","wrong"]),
]
adds=[(5,seg("Our sources here are rich: the company's own records survive in large numbers in the National Archives in London, along with parliamentary debates.",[LEDGER,SCHOL],"fire",["records","Archives","debates"])),
(12,seg("Cape Coast Castle was rebuilt and expanded by the English. Like Elmina, it is now part of Ghana's World Heritage listing and a place of remembrance.",[CAPECOAST,SCHOL],"wind",["rebuilt","Heritage","remembrance"])),
(18,seg("Behind every figure is a person with a name, a family and a home, almost none of which the records preserved.",[MAP,SCHOL],"fire",["person","family","preserved"])),
(25,seg("This pattern repeats in history. Restrictions are lifted in the name of freedom of trade, and the human cost grows.",[PARLIAMENT,SCHOL],"wind",["restrictions","freedom","cost"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("In 1672, England's king and his brother co-founded a company to dominate trade with West Africa.",[CHARLES2,CHARTER],"wind",["1672","company"]),
seg("The Royal African Company had a royal monopoly on English trade along the African coast.",[CHARTER,MAP],"fire",["Royal","monopoly"]),
seg("Its governor was James, Duke of York, the future King James the Second.",[JAMES,AFRICAHOUSE],"wind",["James","York"]),
seg("Its investors included nobles, merchants and the philosopher John Locke.",[SHAREHOLDERS,SCHOL],"fire",["investors","Locke"]),
seg("Historians estimate it shipped around 180,000 to 190,000 Africans by 1731.",[SHIPS,MAP],"wind",["estimate","1731"]),
seg("Its own records survive in the National Archives in London.",[LEDGER,SCHOL],"fire",["records","Archives"]),
seg("Respectability did not mean innocence.",[SHAREHOLDERS,CHARTER],"wind",["respectability","innocence"]),
seg("Full story in Season Three, Episode Nine. Can respected people run a deeply wrong business?",[SHAREHOLDERS,LEDGER],"fire",["respected","wrong"]),
]
R2=[
seg("The gold guinea coin got its name from the coast of West Africa.",[GUINEA,MAP],"wind",["guinea","coast"]),
seg("It was first struck in 1663, using gold brought from the Guinea coast.",[GUINEA,LEDGER],"fire",["1663","gold"]),
seg("Some coins carried a small elephant, marking gold supplied by the African company.",[GUINEA,GUINEA],"wind",["elephant","company"]),
seg("That company also traded in enslaved people.",[AFRICAHOUSE,SHIPS],"fire",["company","enslaved"]),
seg("The word guinea stayed in British use for centuries, even after the coin ended.",[GUINEA,LONDON],"wind",["guinea","centuries"]),
seg("Horse races and auctions of fine goods were still priced in guineas long afterwards.",[LONDON,GUINEA],"fire",["races","guineas"]),
seg("Everyday words can hide uncomfortable origins.",[SCHOL,GUINEA],"wind",["words","origins"]),
seg("Full story in Season Three, Episode Nine. What other words carry hidden history?",[GUINEA,SCHOL],"fire",["words","history"]),
]
R3=[
seg("In 1698, England opened the slave trade to all its merchants. The trade then grew much bigger.",[PARLIAMENT,SHIPS],"wind",["1698","bigger"]),
seg("Before that, the Royal African Company held a monopoly.",[CHARTER,AFRICAHOUSE],"fire",["Royal","monopoly"]),
seg("Independent traders, called interlopers, lobbied hard against it.",[INTERLOPERS,PARLIAMENT],"wind",["interlopers","lobbied"]),
seg("Parliament allowed anyone to trade who paid a ten percent duty.",[PARLIAMENT,LEDGER],"fire",["Parliament","ten percent"]),
seg("Merchants from London, Bristol and Liverpool flooded in.",[SHIPS,LONDON],"wind",["Bristol","Liverpool"]),
seg("Britain became the largest carrier of the eighteenth century.",[MAP,SCHOL],"fire",["largest","eighteenth"]),
seg("Opening a market can multiply its harm.",[SCHOL,PARLIAMENT],"wind",["market","harm"]),
seg("The Royal African Company declined and was dissolved in 1752.",[AFRICAHOUSE,SCHOL],"fire",["declined","1752"]),
seg("Full story in Season Three, Episode Nine. Is free trade always freedom?",[PARLIAMENT,SHIPS],"fire",["free","freedom"]),
]
H=["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#BritishHistory","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","The Royal African Company: England's King, His Brother and the Trade | S03 EP09",
 "Founded in 1672 with the Duke of York as governor and investors including John Locke, the Royal African Company held England's West African monopoly. When Parliament opened the trade in 1698, Britain's share grew to become the largest of the 18th century.\n\nThe Contract • Season 3, Episode 9: The Royal African Company.\nDocumented: company records in the National Archives; the 1698 Act. Debated: exact numbers transported.\n\nIf a company is owned by respected people and approved by law, can it still be deeply wrong?",H,
 "The gold guinea coin is named after the Guinea coast. Episode 10: Following the Money."),
"R1":m(DATE,"R1","Royal African Company: Founded by England's Royals and Backed by Locke | S03 EP09",
 "Who owned England's slave-trading monopoly.\nDocumented: company records."+"\n\nCan respected people run a deeply wrong business?",["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#BritishHistory"],
 "The company's governor became King James II. Full story: S03 EP09."),
"R2":m(DATE,"R2","The Gold Guinea Coin: Named After the West African Coast in 1663 | S03 EP09",
 "The hidden history behind a famous British coin.\nDocumented: Royal Mint history."+"\n\nWhat other words carry hidden history?",["#UntoldHistory","#BritishHistory","#AfricanHistory","#Coins"],
 "Some guineas carried an elephant mark for the African company's gold. Full story: S03 EP09."),
"R3":m(DATE,"R3","1698: When England Opened the Slave Trade and It Grew Even Bigger | S03 EP09",
 "How ending a monopoly multiplied the trade.\nDocumented: the 1698 Act of Parliament."+"\n\nIs free trade always freedom?",["#UntoldHistory","#AtlanticHistory","#BritishHistory","#WhatReallyHappened"],
 "Independent traders paid a 10% duty for fort upkeep. Full story: S03 EP09."),
}
write(D,TAG,"S03E09",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
