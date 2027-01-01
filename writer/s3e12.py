import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-01"; D="days/"+DATE; TAG="S03 • EP. 12"
PALMARES="seventeenth century fortified village of Palmares in the forested hills of northeast Brazil, palisades and houses"
ZUMBI="seventeenth century Afro-Brazilian leader with a determined expression standing in a forest settlement"
MAROONS="Jamaican maroon village in the misty Blue Mountains, eighteenth century, distant view"
NANNY="eighteenth century Jamaican maroon woman leader in head wrap standing in mountain forest, confident"
TREATY="eighteenth century treaty document with signatures and seals, close up, candlelight"
AMISTAD="nineteenth century schooner ship on the sea near Cuba, distant view, 1839"
COURT="nineteenth century American courtroom with judges and lawyers, 1841"
HAITI="Haitian mountains and a fortress on a peak, Citadelle Laferrière, aerial view"
TOUSSAINT="Toussaint Louverture in a military uniform with a bicorne hat, portrait style, 1790s"
FOREST="dense tropical forest with a narrow hidden path, morning light"
MOUNTAINS="misty tropical mountains with steep valleys, Jamaica"
SHIP="eighteenth century slave ship sailing on the Atlantic, distant view, dark clouds"
COAST="West African coast with a European fort and canoes, eighteenth century, distant view"
SURINAME="rainforest river in Suriname with dugout canoes and a village, present day"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="eighteenth century map of the Atlantic with Brazil, the Caribbean and West Africa"
COUNCIL="maroon leaders meeting in a forest clearing, eighteenth century, serious discussion"
FIELDS="tropical sugar cane fields at dusk with hills behind, eighteenth century, distant view"
EP=[
seg("For nearly a hundred years in the sixteen hundreds, thousands of people who had escaped slavery ran their own state in the hills of Brazil. It had towns, farms, a king, and an army. Portugal sent expedition after expedition to destroy it.",[PALMARES,ZUMBI],"wind",["hundred","escaped","state"]),
seg("Its name was Palmares. And it was only one of many ways that enslaved people fought for freedom, on land and at sea.",[PALMARES,FOREST],"fire",["Palmares","freedom","sea"]),
seg("Last episode, Queen Nzinga resisted Portuguese power in Angola. This episode is about resistance by the enslaved themselves, told through their decisions: when to run, when to fight, when to bargain.",[COUNCIL,MAP],"fire",["Nzinga","decisions","bargain"],"ACT ONE • RESISTANCE BEGINS EARLY"),
seg("Resistance started before the ships even left Africa. Communities defended themselves against raids. Some moved to hills and marshes that were hard to reach. Some states built defences specifically against slave raiders.",[COAST,MOUNTAINS],"wind",["before","defended","defences"]),
seg("At sea, revolts were far more common than once believed. The Slave Voyages database suggests that roughly one voyage in ten experienced some form of uprising.",[SHIP,SCHOL],"fire",["revolts","database","ten"]),
seg("Ship owners knew this. They spent money on extra crew and defences because they feared revolt. Historians argue that resistance raised the cost of the trade, and may have reduced the number of people carried.",[SHIP,MAP],"wind",["feared","cost","reduced"]),
seg("One of the most famous ship revolts came in 1839, aboard the Spanish schooner Amistad, off Cuba. The captives, led by a man named Sengbe Pieh, known as Joseph Cinqué, took control of the ship.",[AMISTAD,SHIP],"fire",["1839","Amistad","Cinqué"],"ACT TWO • THE AMISTAD"),
seg("They ordered the surviving crew to sail to Africa. The crew secretly steered north instead, and the ship ended up off Long Island, New York, where the US Navy seized it.",[AMISTAD,MAP],"wind",["Africa","steered","Navy"]),
seg("The captives had been taken from Mende country, in present-day Sierra Leone, and illegally sold in Havana, since the international trade was already banned by then.",[COAST,AMISTAD],"wind",["Mende","Havana","banned"]),
seg("A legal battle followed. Spain demanded the return of the captives as property. Abolitionists organised their defence. In 1841, the case reached the US Supreme Court, where former President John Quincy Adams argued for their freedom.",[COURT,SCHOL],"fire",["Spain","1841","Adams"]),
seg("The court ruled that they had been illegally enslaved and were free. In 1842, the survivors returned to Sierra Leone. It was a rare victory, won by people who refused to accept their fate.",[COURT,COAST],"wind",["ruled","free","Sierra Leone"]),
seg("Think about the decision each person faced. Escape meant leaving family behind, crossing unknown country, and risking everything. Staying meant a life without freedom. Every choice had a cost.",[FOREST,FIELDS],"wind",["decision","family","cost"]),
seg("On land, the most common resistance was escape. People who escaped formed free communities called maroons, from the Spanish word cimarrón.",[FOREST,MAROONS],"fire",["escape","maroons","cimarrón"],"ACT THREE • THE MAROONS"),
seg("Palmares, in northeastern Brazil, grew from the early sixteen hundreds into a federation of settlements, possibly with thousands of people. It defeated Dutch and Portuguese expeditions for decades.",[PALMARES,COUNCIL],"wind",["Palmares","federation","decades"]),
seg("In 1678, its leader Ganga Zumba accepted a peace deal with Portugal. Many in Palmares rejected it. A younger leader, Zumbi, took command and continued the fight.",[COUNCIL,ZUMBI],"fire",["1678","Ganga Zumba","Zumbi"]),
seg("Palmares fell in 1694 to a large Portuguese force. Zumbi was killed in 1695. Today, his death date, the twentieth of November, is marked in Brazil as the Day of Black Consciousness, a national holiday.",[ZUMBI,PALMARES],"wind",["1694","Zumbi","November"]),
seg("The name Zumbi is still a rallying cry for Black Brazilian movements today.",[ZUMBI,PALMARES],"fire",["rallying","movements","today"]),
seg("In Jamaica, maroon communities in the mountains fought the British for decades. One of their leaders was a woman known as Queen Nanny, remembered for leading resistance in the 1720s and 1730s.",[MAROONS,NANNY],"fire",["Jamaica","Nanny","1730s"]),
seg("In 1739 and 1740, the British signed treaties with the Jamaican maroons, recognising their freedom and land. In return, the maroons agreed to some conditions, including returning future runaways. It was a hard bargain, and historians still debate it.",[TREATY,MAROONS],"wind",["1739","treaties","bargain"]),
seg("Nanny is today one of Jamaica's National Heroes, and her face appears on the Jamaican five hundred dollar note.",[NANNY,MOUNTAINS],"fire",["Heroes","five hundred","note"]),
seg("In Suriname, maroon peoples won treaties with the Dutch in the 1760s. Their descendants still live in the rainforest today, keeping cultures with deep African roots.",[SURINAME,FOREST],"wind",["Suriname","1760s","descendants"]),
seg("Maroon communities existed across the Americas: in Colombia, where San Basilio de Palenque won recognition in the seventeenth century, in Cuba, Mexico, Florida and beyond. Some survive to this day.",[FOREST,MAP],"fire",["Colombia","Palenque","survive"]),
seg("And in 1791, in the French colony of Saint-Domingue, enslaved people rose up in the largest and most successful revolt of all. Led by figures like Toussaint Louverture, they defeated French, Spanish and British forces.",[TOUSSAINT,HAITI],"fire",["1791","Saint-Domingue","Toussaint"],"ACT FOUR • THE REVOLUTION"),
seg("In 1804, they declared independence as Haiti, the first nation founded by formerly enslaved people, and the second independent republic in the Americas.",[HAITI,MAP],"wind",["1804","Haiti","republic"]),
seg("The Haitian Revolution terrified slaveholders across the Americas, and inspired enslaved people everywhere. France demanded a huge indemnity from Haiti in 1825 in exchange for recognition, a debt that burdened the country for generations.",[HAITI,TOUSSAINT],"wind",["terrified","indemnity","generations"]),
seg("Resistance did not end the trade by itself. But it made it more expensive, more dangerous, and harder to defend morally. And it proved, again and again, the humanity that the trade tried to deny.",[COUNCIL,SCHOL],"fire",["expensive","dangerous","humanity"]),
seg("Next episode, we hear voices that wrote back: people who survived slavery and used books and testimony to change minds, like Olaudah Equiano and Ottobah Cugoano.",[SCHOL,MAP],"wind",["voices","Equiano","Cugoano"],"NEXT • VOICES THAT WROTE BACK"),
seg("For now, one question. Facing overwhelming power, is freedom won by fighting, by bargaining, or by surviving long enough to be heard?",[MAROONS,TREATY],"fire",["freedom","bargaining","heard"]),
]
adds=[(6,seg("Day-to-day resistance was constant too: working slowly, breaking tools, keeping languages, religions and songs alive. These quiet choices preserved identity and dignity.",[FIELDS,COUNCIL],"wind",["slowly","languages","dignity"])),
(13,seg("Palmares grew food, traded with nearby settlers, and had its own government. Portuguese writers called it a kingdom, and its leaders kings.",[PALMARES,FIELDS],"fire",["food","government","kingdom"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("For almost a century, people who escaped slavery ran their own state in Brazil.",[PALMARES,FOREST],"wind",["century","state"]),
seg("Palmares had towns, farms, a government and an army.",[PALMARES,COUNCIL],"fire",["towns","army"]),
seg("It defeated Dutch and Portuguese expeditions for decades.",[PALMARES,ZUMBI],"wind",["defeated","decades"]),
seg("Its last leader, Zumbi, refused a peace deal and fought on.",[ZUMBI,COUNCIL],"fire",["Zumbi","refused"]),
seg("Palmares fell in 1694. Zumbi died in 1695.",[PALMARES,FOREST],"wind",["1694","1695"]),
seg("Today, Brazil marks his death date as the Day of Black Consciousness.",[ZUMBI,MAP],"fire",["Brazil","Consciousness"]),
seg("It became a national holiday in 2024.",[ZUMBI,SCHOL],"wind",["national","2024"]),
seg("Brazil's Zumbi dos Palmares airport and many schools carry his name.",[ZUMBI,MAP],"fire",["airport","schools"]),
seg("Full story in Season Three, Episode Twelve. Why isn't Palmares better known?",[PALMARES,SCHOL],"fire",["Palmares","known"]),
]
R2=[
seg("In 1839, captives took over a Spanish ship off Cuba.",[AMISTAD,SHIP],"wind",["1839","Cuba"]),
seg("The ship was the Amistad, and their leader was Sengbe Pieh, called Joseph Cinqué.",[AMISTAD,COUNCIL],"fire",["Amistad","Cinqué"]),
seg("They told the crew to sail to Africa. The crew secretly steered north.",[AMISTAD,MAP],"wind",["Africa","north"]),
seg("The ship was seized off New York, and a legal battle began.",[COURT,AMISTAD],"fire",["New York","legal"]),
seg("In 1841, the US Supreme Court ruled they were free.",[COURT,SCHOL],"wind",["1841","free"]),
seg("Former President John Quincy Adams argued their case.",[COURT,COURT],"fire",["Adams","argued"]),
seg("In 1842, the survivors returned to Sierra Leone.",[COAST,AMISTAD],"wind",["1842","Sierra Leone"]),
seg("Full story in Season Three, Episode Twelve. What would you have risked for freedom?",[AMISTAD,COUNCIL],"fire",["risked","freedom"]),
]
R3=[
seg("Her face is on Jamaica's five hundred dollar note.",[NANNY,MOUNTAINS],"wind",["Jamaica","note"]),
seg("Queen Nanny led maroon communities in the Blue Mountains in the 1720s and 1730s.",[NANNY,MAROONS],"fire",["Nanny","Blue Mountains"]),
seg("The maroons were people who escaped slavery and built free settlements.",[MAROONS,FOREST],"wind",["maroons","free"]),
seg("They fought the British for years in the mountains.",[MOUNTAINS,MAROONS],"fire",["fought","British"]),
seg("In 1739 and 1740, Britain signed treaties recognising their freedom and land.",[TREATY,MAROONS],"wind",["treaties","freedom"]),
seg("Nanny is one of Jamaica's National Heroes.",[NANNY,MOUNTAINS],"fire",["National","Heroes"]),
seg("Maroon communities still exist in Jamaica today.",[MAROONS,MOUNTAINS],"wind",["communities","today"]),
seg("Their towns, like Moore Town, are still there.",[MAROONS,MOUNTAINS],"fire",["Moore Town","still"]),
seg("Full story in Season Three, Episode Twelve. How do you defeat an empire from the mountains?",[MOUNTAINS,NANNY],"fire",["empire","mountains"]),
]
H=["#UntoldHistory","#AfricanHistory","#Resistance","#BlackHistory","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Palmares, Queen Nanny and the Amistad: Resistance to the Slave Trade | S03 EP12",
 "From ship revolts like the Amistad (1839) to maroon states like Palmares in Brazil and Queen Nanny's Jamaica, enslaved people resisted at every stage. In 1804, Haiti became the first nation founded by formerly enslaved people.\n\nThe Contract • Season 3, Episode 12: Resistance on Land and Sea.\nDocumented: Amistad case (1841); Jamaican maroon treaties (1739-40); Haitian independence (1804). Debated: size of Palmares and the terms of the maroon treaties.\n\nIs freedom won by fighting, by bargaining, or by surviving long enough to be heard?",H,
 "Roughly one slave voyage in ten saw some form of revolt. Episode 13: Voices That Wrote Back."),
"R1":m(DATE,"R1","Palmares: The Free State Built by People Who Escaped Slavery in Brazil | S03 EP12",
 "Nearly a century of independence in the hills of Brazil.\nDocumented: Portuguese records. Debated: its population."+"\n\nWhy isn't Palmares better known?",["#UntoldHistory","#AfricanHistory","#Brazil","#Resistance"],
 "20 November, Zumbi's death date, is Brazil's Day of Black Consciousness. Full story: S03 EP12."),
"R2":m(DATE,"R2","The Amistad Revolt of 1839 and the Supreme Court Case That Freed Them | S03 EP12",
 "Sengbe Pieh and the legal battle for freedom.\nDocumented: US Supreme Court, 1841."+"\n\nWhat would you have risked for freedom?",["#UntoldHistory","#AfricanHistory","#Amistad","#BlackHistory"],
 "The survivors returned to Sierra Leone in 1842. Full story: S03 EP12."),
"R3":m(DATE,"R3","Queen Nanny of the Maroons: Jamaica's National Hero on the 500 Note | S03 EP12",
 "Maroon resistance in Jamaica's Blue Mountains.\nDocumented: British treaties of 1739-1740."+"\n\nHow do you defeat an empire from the mountains?",["#UntoldHistory","#AfricanHistory","#Jamaica","#Resistance"],
 "Maroon communities still live in Jamaica today. Full story: S03 EP12."),
}
write(D,TAG,"S03E12",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
