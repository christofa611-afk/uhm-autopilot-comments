import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-30"; D="days/"+DATE; TAG="S03 • EP. 10"
LIVERPOOL="Liverpool docks in the eighteenth century crowded with sailing ships and warehouses"
BRISTOL="Bristol harbour in the eighteenth century with ships moored beside the quay and merchant houses"
NANTES="Nantes on the Loire river in the eighteenth century with merchant mansions and ships"
LLOYDS="Lloyd's Coffee House in London in the eighteenth century, merchants reading shipping lists"
BANK="eighteenth century English bank interior with clerks and ledgers, candlelight"
LEDGER="eighteenth century merchant ledger with columns of numbers, quill pen, candlelight"
MANCH="eighteenth century textile workshop with looms in Lancashire, workers at machines"
GUNS="eighteenth century Birmingham metal workshop with craftsmen making muskets and tools"
SUGARREF="eighteenth century sugar refinery in an English port, tall brick building with smoke"
COFFEE="eighteenth century English coffee house with gentlemen drinking tea and coffee with sugar"
SHIPYARD="eighteenth century shipyard building a large wooden sailing ship, Liverpool"
TRIANGLE="eighteenth century map of the Atlantic with arrows between Europe, Africa and the Caribbean"
MANSION="grand eighteenth century English country house with gardens"
ZONG="eighteenth century sailing ship alone on a stormy Atlantic sea, distant view, dark clouds"
COURT="eighteenth century English courtroom with judges in wigs"
CARIB="Caribbean sugar plantation landscape with a windmill, eighteenth century, distant view"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
DATABASE="historian using a computer database of historical records in a modern library"
TREASURY="UK Treasury building in London, modern day, overcast"
EP=[
seg("In 1781, the owners of a British ship called the Zong went to court. They were not on trial for what happened on board. They were claiming an insurance payout for people who had been thrown overboard, as if they were lost cargo.",[ZONG,COURT],"wind",["1781","Zong","insurance"]),
seg("That case reveals a truth at the heart of this season. The Atlantic slave trade was not only run by ship captains. It was financed, insured, and profited from by people who never saw a ship.",[LLOYDS,LEDGER],"fire",["financed","insured","never"]),
seg("Last episode, England's Royal African Company lost its monopoly in 1698, and the trade grew. Now we follow the money through Britain and France.",[TRIANGLE,LEDGER],"fire",["monopoly","1698","money"],"ACT ONE • THE TRIANGLE"),
seg("Historians often describe a triangular trade. Ships left European ports carrying goods. They sailed to West Africa and traded those goods for captives. Then they crossed the Atlantic, and returned with sugar, tobacco, cotton and rum.",[TRIANGLE,LIVERPOOL],"wind",["triangular","goods","sugar"]),
seg("It was more complicated in practice, with many routes and ships. But the idea helps us see how many industries were connected.",[TRIANGLE,SCHOL],"fire",["complicated","routes","connected"]),
seg("Start with the goods. Textiles from Manchester and Lancashire. Guns, brass and iron goods from Birmingham. Alcohol. Indian cotton re-exported through London. Each was made by workers and businesses in Europe.",[MANCH,GUNS],"wind",["Manchester","Birmingham","workers"]),
seg("Then the ships. Shipbuilders, rope makers, sail makers, and provision merchants in ports like Liverpool, Bristol and London all depended on the trade.",[SHIPYARD,BRISTOL],"fire",["shipbuilders","Liverpool","Bristol"],"ACT TWO • THE PORTS"),
seg("By the late eighteenth century, Liverpool had become the leading slave-trading port in Europe. Historians estimate that ships from Liverpool made around five thousand voyages in the trade.",[LIVERPOOL,LEDGER],"wind",["Liverpool","leading","five thousand"]),
seg("Bristol was a major port earlier in the century. London also played a large role, especially in finance.",[BRISTOL,BANK],"fire",["Bristol","London","finance"]),
seg("In France, the city of Nantes was the leading slave-trading port, responsible for more than forty percent of French voyages. Its grand merchant houses on the Loire still stand today.",[NANTES,MANSION],"wind",["Nantes","forty","merchant"]),
seg("French ports like Bordeaux, La Rochelle and Le Havre were also involved, alongside Dutch, Danish and Portuguese ports. Across Europe, whole communities built their prosperity on this system.",[NANTES,TRIANGLE],"fire",["Bordeaux","Le Havre","prosperity"]),
seg("Then there was money itself. A voyage could take more than a year, so merchants needed credit. Banks and lenders provided it. Some banks that grew in this period built part of their early capital from the trade and plantation economy.",[BANK,LEDGER],"fire",["credit","banks","capital"],"ACT THREE • THE MONEY"),
seg("Insurance was essential. Marine insurance, much of it arranged through Lloyd's in London, covered ships and cargoes. Enslaved people were legally classed as cargo, which brings us back to the Zong.",[LLOYDS,ZONG],"wind",["insurance","Lloyd's","cargo"]),
seg("In 1781, the Zong was overcrowded and short of water. The crew threw more than one hundred and thirty captives into the sea. The owners then claimed insurance.",[ZONG,COURT],"fire",["overcrowded","water","claimed"]),
seg("The case went to court in 1783 as a dispute over insurance, not as a crime. The campaigner Olaudah Equiano brought it to the attention of Granville Sharp, who tried to have the crew prosecuted for murder. He failed. But the case shocked many, and fed the growing abolition movement.",[COURT,SCHOL],"wind",["1783","Equiano","abolition"]),
seg("And then there was the return trade. Sugar refined in Bristol and London sweetened the tea and coffee of millions of ordinary Europeans. Tobacco and later cotton fed industries and habits.",[SUGARREF,COFFEE],"fire",["sugar","tea","millions"],"ACT FOUR • COMPLICITY AT A DISTANCE"),
seg("Historians still debate how much the trade and plantation profits contributed to Britain's Industrial Revolution. Some, like the Trinidadian historian Eric Williams in 1944, argued the link was decisive. Others argue it was important, but one factor among many.",[SCHOL,MANCH],"wind",["debate","Williams","factor"]),
seg("This is what historians mean by complicity at a distance. A shop owner, a rope maker, an investor, a tea drinker. None of them saw the trade directly. All of them were linked to it.",[COFFEE,MANCH],"wind",["complicity","distance","linked"]),
seg("When Britain abolished slavery in its colonies in 1833, it paid compensation of twenty million pounds, not to the enslaved, but to the slave owners. It was a huge sum, about forty percent of government spending that year.",[TREASURY,LEDGER],"fire",["1833","twenty million","owners"]),
seg("The formerly enslaved received nothing. Worse, most were forced to keep working for their former owners for several more years under a so-called apprenticeship system, until protests ended it in 1838.",[CARIB,LEDGER],"wind",["nothing","apprenticeship","1838"]),
seg("The loan Britain raised to pay it was only fully paid off in 2015. Modern researchers at University College London created a database of the claimants, revealing names that include ancestors of well-known families.",[DATABASE,TREASURY],"wind",["2015","database","families"]),
seg("Some universities, churches and companies in Britain, France and the United States have since researched their historic links and set up programmes of repair and education.",[SCHOL,DATABASE],"fire",["universities","researched","repair"]),
seg("Following the money shows that the trade was woven into the economies of Europe, not a far-off side business.",[TRIANGLE,BANK],"fire",["woven","economies","side"]),
seg("Next episode, we meet a queen who refused to be a pawn in this system: Nzinga of Ndongo and Matamba, who negotiated with Portugal, and fought it, for four decades.",[TRIANGLE,SCHOL],"wind",["queen","Nzinga","decades"],"NEXT • QUEEN NZINGA"),
seg("For now, one question. If something you use every day was linked to injustice far away, how far does your responsibility reach?",[COFFEE,LEDGER],"fire",["every day","injustice","responsibility"]),
]
adds=[(5,seg("Our sources include port records, merchant papers, insurance documents and court records. The Slave Voyages database, compiled by historians, gathers details of more than thirty-six thousand voyages.",[DATABASE,LEDGER],"fire",["records","database","voyages"])),
(12,seg("Many families who grew rich from the trade invested in country houses, land and art. Some of those houses are now heritage sites that openly explain these links.",[MANSION,SCHOL],"wind",["families","houses","explain"])),
(19,seg("Lord Mansfield, the judge, said the case was the same as if horses had been thrown overboard. That sentence shows how the law saw human beings.",[COURT,ZONG],"fire",["Mansfield","horses","law"])),
(25,seg("Today, cities like Liverpool, Bristol and Nantes have museums and memorials that confront this past. Liverpool's International Slavery Museum opened in 2007.",[LIVERPOOL,NANTES],"wind",["museums","memorials","2007"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("In 1781, a ship's owners claimed insurance for captives who died on the crew's orders.",[ZONG,COURT],"wind",["1781","insurance"]),
seg("The ship was the Zong, overcrowded and short of water.",[ZONG,ZONG],"fire",["Zong","water"]),
seg("More than one hundred and thirty captives were killed at sea.",[ZONG,SCHOL],"wind",["hundred","sea"]),
seg("In court, the case was argued as an insurance dispute, not a crime.",[COURT,LLOYDS],"fire",["insurance","crime"]),
seg("Olaudah Equiano and Granville Sharp tried to bring the crew to justice.",[SCHOL,COURT],"wind",["Equiano","Sharp"]),
seg("They failed, but the case fuelled the movement to end the trade.",[COURT,SCHOL],"fire",["failed","movement"]),
seg("The law called them cargo. History remembers them as people.",[ZONG,SCHOL],"wind",["cargo","people"]),
seg("Full story in Season Three, Episode Ten. What does it take for a law to change?",[COURT,ZONG],"fire",["law","change"]),
]
R2=[
seg("When Britain abolished slavery in 1833, it paid compensation of twenty million pounds.",[TREASURY,LEDGER],"wind",["1833","twenty million"]),
seg("The money went to slave owners, not to the people who had been enslaved.",[LEDGER,MANSION],"fire",["owners","enslaved"]),
seg("It was about forty percent of government spending that year.",[TREASURY,BANK],"wind",["forty","spending"]),
seg("The loan raised to pay it was only fully repaid in 2015.",[TREASURY,DATABASE],"fire",["loan","2015"]),
seg("Researchers at University College London built a database of the claimants.",[DATABASE,SCHOL],"wind",["UCL","database"]),
seg("It revealed links to many well-known families.",[MANSION,DATABASE],"fire",["revealed","families"]),
seg("History is closer than it looks.",[SCHOL,TREASURY],"wind",["history","closer"]),
seg("The people freed received nothing.",[LEDGER,SCHOL],"wind",["freed","nothing"]),
seg("Full story in Season Three, Episode Ten. Who should have been compensated?",[LEDGER,SCHOL],"fire",["who","compensated"]),
]
R3=[
seg("By the late 1700s, one British port led Europe's slave trade.",[LIVERPOOL,TRIANGLE],"wind",["1700s","port"]),
seg("Ships from Liverpool made around five thousand voyages in the trade.",[LIVERPOOL,LEDGER],"fire",["Liverpool","five thousand"]),
seg("Shipbuilders, rope makers and banks all grew with it.",[SHIPYARD,BANK],"wind",["shipbuilders","banks"]),
seg("In France, Nantes played the same role.",[NANTES,MANSION],"fire",["France","Nantes"]),
seg("Today, Liverpool's International Slavery Museum confronts that history.",[LIVERPOOL,SCHOL],"wind",["museum","confronts"]),
seg("It opened in 2007, two hundred years after Britain abolished the trade.",[LIVERPOOL,TREASURY],"fire",["2007","abolished"]),
seg("Cities can choose to remember.",[NANTES,LIVERPOOL],"wind",["cities","remember"]),
seg("Bristol's statue of the merchant Edward Colston was pulled down in 2020 and later placed in a museum.",[BRISTOL,SCHOL],"fire",["Colston","2020"]),
seg("Full story in Season Three, Episode Ten. How should cities face their past?",[LIVERPOOL,NANTES],"fire",["cities","past"]),
]
H=["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#BritishHistory","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Following the Money: Banks, Insurers and Ports Behind the Atlantic Trade | S03 EP10",
 "Insurers, bankers, shipbuilders and tea drinkers: the Atlantic slave trade was woven into the economies of Liverpool, Bristol, London and Nantes. The 1781 Zong case was argued as insurance, and Britain's 1833 compensation went to slave owners, a loan repaid only in 2015.\n\nThe Contract • Season 3, Episode 10: Following the Money.\nDocumented: Zong case (1783); Slavery Abolition Act and compensation (1833); UCL Legacies of British Slavery database.\n\nIf something you use every day was linked to injustice far away, how far does your responsibility reach?",H,
 "The Slave Voyages database records over 36,000 voyages. Episode 11: Queen Nzinga's diplomacy."),
"R1":m(DATE,"R1","The Zong Case of 1781: When People Were Claimed as Insured Cargo | S03 EP10",
 "The insurance case that fuelled abolition.\nDocumented: court records (1783)."+"\n\nWhat does it take for a law to change?",["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#Abolition"],
 "Olaudah Equiano alerted Granville Sharp to the case. Full story: S03 EP10."),
"R2":m(DATE,"R2","Britain's 1833 Compensation Went to Slave Owners. The Loan Ended in 2015 | S03 EP10",
 "Twenty million pounds and who received it.\nDocumented: Slavery Abolition Act 1833; UK Treasury; UCL database."+"\n\nWho should have been compensated?",["#UntoldHistory","#BritishHistory","#Abolition","#WhatReallyHappened"],
 "The UCL Legacies of British Slavery database lists the claimants. Full story: S03 EP10."),
"R3":m(DATE,"R3","Liverpool and Nantes: The Port Cities That Led Europe's Slave Trade | S03 EP10",
 "Port cities, their wealth and how they remember today.\nDocumented: voyage records; museums."+"\n\nHow should cities face their past?",["#UntoldHistory","#AtlanticHistory","#Liverpool","#Nantes"],
 "Liverpool's International Slavery Museum opened in 2007. Full story: S03 EP10."),
}
write(D,TAG,"S03E10",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
