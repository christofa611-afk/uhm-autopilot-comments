import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-31"; D="days/"+DATE; TAG="S03 • EP. 11"
NZINGA="seventeenth century Central African queen in rich cloth, beads and a feathered headdress, commanding presence, royal court"
LUANDA="seventeenth century Luanda harbour with Portuguese fort and ships, Angola"
GOVERNOR="seventeenth century Portuguese governor in a ruff collar seated in a large chair in a colonial hall"
SEAT="African woman seated on the back of a kneeling attendant in a colonial hall, Portuguese officials watching, 1622, dignified"
NDONGO="seventeenth century Ndongo kingdom landscape with highlands and a royal town of thatched houses, Angola"
MATAMBA="hilly savanna landscape of Matamba with a fortified royal settlement, seventeenth century"
WARRIORS="seventeenth century Mbundu warriors with bows and shields moving through tall grass, distant view"
IMBANGALA="seventeenth century Imbangala war camp with banners in the Angolan highlands, distant view"
DUTCH="seventeenth century Dutch soldiers and an African queen's envoys meeting in a tent, Angola"
CHURCH="seventeenth century Portuguese colonial church in Luanda with whitewashed walls"
BAPTISM="African queen being baptised by a Portuguese priest in a colonial church, 1622, solemn"
TREATY="seventeenth century treaty document with Portuguese text and signatures, close up"
STATUE="bronze statue of Queen Nzinga in a square in Luanda, Angola, present day"
COUNCIL="Mbundu nobles in a royal council, seventeenth century, serious discussion"
MAP="seventeenth century map of Angola, Ndongo and Matamba, candlelight"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
RIVER="Kwanza River in Angola winding through green hills, aerial view"
EP=[
seg("In 1622, an African envoy walked into a meeting with the Portuguese governor in Luanda. There was a chair for him, and only a mat on the floor for her. So she had an attendant kneel, and sat on him, eye to eye with the governor.",[SEAT,GOVERNOR],"wind",["1622","chair","eye"]),
seg("Her name was Nzinga. For the next forty years she would negotiate with Portugal, fight it, ally with its enemies, and outlast almost all of her rivals.",[NZINGA,WARRIORS],"fire",["Nzinga","negotiate","outlast"]),
seg("Last episode, we followed the money behind the trade across Europe. Now we turn to Africa, and to a ruler who resisted Portugal's push into her lands, a push driven by the trade in captives.",[MAP,LUANDA],"fire",["money","resisted","captives"],"ACT ONE • THE KINGDOM UNDER PRESSURE"),
seg("Nzinga was born around 1583 into the royal family of Ndongo, a kingdom of the Mbundu people in what is now Angola. Ndongo lay inland from Luanda, the Portuguese colony founded in 1576.",[NDONGO,LUANDA],"wind",["1583","Ndongo","Luanda"]),
seg("Luanda became the busiest port of the Atlantic slave trade. Portuguese governors pushed inland, building forts and making war on Ndongo to capture people and land.",[LUANDA,MAP],"fire",["busiest","inland","forts"]),
seg("The Portuguese also allied with the Imbangala, feared bands of mercenary warriors, who raided across the region. Ndongo's king was forced to flee his capital.",[IMBANGALA,NDONGO],"wind",["Imbangala","mercenary","flee"]),
seg("In 1622, Nzinga's brother, King Ngola Mbandi, sent her to Luanda to negotiate peace. That is the meeting where she refused to sit on the floor.",[SEAT,NZINGA],"fire",["1622","brother","peace"],"ACT TWO • THE DIPLOMAT"),
seg("The story of the human chair comes from later Portuguese and Italian accounts, and some details may be dramatised. But the core message is well documented. She insisted on being treated as an equal.",[SEAT,SCHOL],"wind",["accounts","dramatised","equal"]),
seg("She negotiated firmly. She asked the Portuguese to withdraw a fort, return captured people, and stop supporting the Imbangala. In return, Ndongo would cooperate in trade.",[GOVERNOR,TREATY],"fire",["withdraw","return","cooperate"]),
seg("To strengthen the deal, she accepted baptism in Luanda, taking the name Ana de Sousa. The governor was her godfather. It was a diplomatic move as much as a spiritual one.",[BAPTISM,CHURCH],"wind",["baptism","Ana","diplomatic"]),
seg("Picture her position. A woman in her late thirties, representing a kingdom losing a war, facing an empire with guns, ships and allies. And she came home with a deal.",[NZINGA,GOVERNOR],"fire",["position","empire","deal"]),
seg("Portugal did not keep its promises. The raids continued. Her brother died in 1624, and Nzinga took power, ruling in her own name.",[LUANDA,NZINGA],"fire",["promises","1624","power"],"ACT THREE • THE QUEEN AT WAR"),
seg("Some Portuguese accounts accuse Nzinga of arranging her nephew's death to secure the throne. These claims come from her enemies, and historians treat them carefully.",[COUNCIL,SCHOL],"fire",["accuse","enemies","carefully"]),
seg("Many nobles opposed a woman on the throne. The Portuguese backed a rival claimant and declared her an enemy. She was driven from Ndongo.",[COUNCIL,GOVERNOR],"wind",["opposed","rival","driven"]),
seg("So she did something remarkable. She moved east and took over the kingdom of Matamba, building a new power base there. She allied with Imbangala groups, adopting some of their customs to win their loyalty.",[MATAMBA,IMBANGALA],"fire",["Matamba","allied","loyalty"]),
seg("She also welcomed people escaping Portuguese control, building her strength with refugees and runaways. She used guerrilla tactics in the hills, avoiding pitched battles she could not win.",[WARRIORS,MATAMBA],"wind",["escaping","refugees","guerrilla"]),
seg("Her kingdom in Matamba became a refuge and a trading power in its own right, controlling routes between the interior and the coast.",[MATAMBA,RIVER],"wind",["refuge","routes","coast"]),
seg("Then, in 1641, the Dutch captured Luanda, as we saw in Episode Eight. Nzinga saw an opportunity and allied with them against Portugal.",[DUTCH,LUANDA],"fire",["1641","Dutch","allied"]),
seg("For a few years, the Portuguese were on the defensive. But in 1648, a Portuguese-Brazilian fleet retook Luanda, and the Dutch left.",[LUANDA,MAP],"wind",["defensive","1648","left"]),
seg("Nzinga kept fighting, and kept negotiating. In 1656, now in her seventies, she signed a peace treaty with Portugal that recognised her kingdom and secured the return of her captured sister.",[TREATY,NZINGA],"fire",["1656","treaty","sister"],"ACT FOUR • THE LEGACY"),
seg("In her last years, she welcomed Capuchin missionaries, rebuilt churches, and worked to secure a peaceful succession. Her sister Barbara followed her as ruler.",[CHURCH,COUNCIL],"fire",["Capuchin","succession","Barbara"]),
seg("She ruled Matamba until her death in 1663, at around eighty years old. She had survived decades of war, betrayal and pressure from one of Europe's oldest empires.",[MATAMBA,NZINGA],"wind",["1663","eighty","survived"]),
seg("Here is the complex part. Nzinga's states also took part in the trade in captives, selling war captives to Europeans, as many African states did. She resisted Portuguese control, not the trade itself.",[MAP,SCHOL],"fire",["complex","captives","control"]),
seg("That complexity matters. History is rarely a story of pure heroes and villains. Nzinga fought for her people's independence in a world where the trade shaped every choice.",[NZINGA,SCHOL],"wind",["complexity","heroes","choice"]),
seg("Today, she is a national hero in Angola, with statues in Luanda, and a symbol of resistance and female leadership across Africa and the diaspora.",[STATUE,NZINGA],"fire",["hero","statues","leadership"]),
seg("Her life also shows the limits of Portuguese power. Even the busiest slave port of the Atlantic could not control the interior without African rulers' cooperation, and Nzinga refused to give it on Portugal's terms.",[LUANDA,NZINGA],"wind",["limits","interior","terms"]),
seg("Next episode, we look at resistance itself. On land and at sea, enslaved people made life-and-death decisions to win their freedom, from ship revolts to free maroon communities.",[WARRIORS,MAP],"wind",["resistance","freedom","maroon"],"NEXT • RESISTANCE"),
seg("For now, one question. When every option is bad, is it better to negotiate with a stronger enemy, or to fight it, and how did Nzinga manage to do both?",[NZINGA,TREATY],"fire",["negotiate","fight","both"]),
]
adds=[(5,seg("Our sources include Portuguese records, letters Nzinga herself dictated, and accounts by Italian Capuchin missionaries who lived at her court.",[SCHOL,TREATY],"fire",["records","letters","Capuchin"])),
(12,seg("Her letters to Portuguese governors and to the Pope survive. They show a sharp political mind, arguing about law, faith and broken promises.",[TREATY,NZINGA],"wind",["letters","Pope","promises"])),
(18,seg("She sometimes dressed as a man and led troops personally, and Capuchin writers describe her as a skilled commander even in old age.",[NZINGA,WARRIORS],"fire",["dressed","troops","commander"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("In 1622, an African envoy was offered only a mat to sit on. She refused.",[SEAT,GOVERNOR],"wind",["1622","refused"]),
seg("Nzinga of Ndongo had an attendant kneel, and sat eye to eye with the Portuguese governor.",[SEAT,NZINGA],"fire",["Nzinga","governor"]),
seg("The detail comes from later accounts and may be dramatised.",[SCHOL,SEAT],"wind",["accounts","dramatised"]),
seg("But her demand to be treated as an equal is well documented.",[NZINGA,TREATY],"fire",["equal","documented"]),
seg("She went on to rule for nearly forty years.",[NZINGA,MATAMBA],"wind",["forty","years"]),
seg("She negotiated with Portugal, fought it, and outlasted her rivals.",[WARRIORS,TREATY],"fire",["negotiated","outlasted"]),
seg("Today, she is a national hero in Angola.",[STATUE,NZINGA],"wind",["hero","Angola"]),
seg("Full story in Season Three, Episode Eleven. Would you have sat on the floor?",[SEAT,NZINGA],"fire",["sat","floor"]),
]
R2=[
seg("When Nzinga was driven out of her kingdom, she simply took another one.",[NZINGA,MATAMBA],"wind",["driven","another"]),
seg("Around 1631, she moved east and made Matamba her new base.",[MATAMBA,MAP],"fire",["1631","Matamba"]),
seg("She welcomed people escaping Portuguese control and built an army.",[WARRIORS,MATAMBA],"wind",["escaping","army"]),
seg("She used guerrilla tactics in the hills.",[WARRIORS,RIVER],"fire",["guerrilla","hills"]),
seg("In 1641, she allied with the Dutch against Portugal.",[DUTCH,LUANDA],"wind",["1641","Dutch"]),
seg("In 1656, in her seventies, she signed a peace that recognised her kingdom.",[TREATY,NZINGA],"fire",["1656","peace"]),
seg("She died in 1663, still ruling.",[MATAMBA,STATUE],"wind",["1663","ruling"]),
seg("She also led troops in battle personally.",[WARRIORS,NZINGA],"fire",["troops","battle"]),
seg("Full story in Season Three, Episode Eleven. What makes a leader impossible to defeat?",[NZINGA,WARRIORS],"fire",["leader","defeat"]),
]
R3=[
seg("Queen Nzinga is a symbol of resistance. Her story is also more complicated.",[STATUE,NZINGA],"wind",["resistance","complicated"]),
seg("She fought Portuguese control of her lands for four decades.",[WARRIORS,LUANDA],"fire",["Portuguese","decades"]),
seg("But her states also sold war captives to Europeans, as many African states did.",[MAP,SCHOL],"wind",["captives","states"]),
seg("She resisted Portuguese power, not the trade itself.",[NZINGA,TREATY],"fire",["power","trade"]),
seg("Historians say that complexity is the point.",[SCHOL,NZINGA],"wind",["complexity","point"]),
seg("The trade shaped every choice, even for those who fought it.",[MAP,WARRIORS],"fire",["shaped","choice"]),
seg("Real history rarely has pure heroes.",[STATUE,SCHOL],"wind",["heroes"]),
seg("She remains a powerful symbol of female leadership.",[STATUE,NZINGA],"wind",["symbol","leadership"]),
seg("Full story in Season Three, Episode Eleven. Can someone be a hero and complicit at once?",[NZINGA,SCHOL],"fire",["hero","complicit"]),
]
H=["#UntoldHistory","#AfricanHistory","#QueenNzinga","#Angola","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Queen Nzinga of Ndongo and Matamba: Forty Years Against Portugal | S03 EP11",
 "In 1622 Nzinga refused to sit on the floor before the Portuguese governor of Luanda. As queen she negotiated, fought, allied with the Dutch, built a new base in Matamba, and in 1656 won a peace recognising her kingdom.\n\nThe Contract • Season 3, Episode 11: Queen Nzinga's Diplomacy.\nDocumented: Portuguese records, her letters, Capuchin accounts. Debated: details of the 1622 meeting.\n\nWhen every option is bad, is it better to negotiate or to fight, and how did Nzinga do both?",H,
 "Nzinga's own letters to Portuguese governors and the Pope survive. Episode 12: Resistance on land and sea."),
"R1":m(DATE,"R1","Queen Nzinga's 1622 Meeting: The Envoy Who Refused to Sit on the Floor | S03 EP11",
 "Equality, diplomacy and a famous scene in Luanda.\nDocumented: her mission of 1622. Debated: the human-chair detail."+"\n\nWould you have sat on the floor?",["#UntoldHistory","#AfricanHistory","#QueenNzinga","#Angola"],
 "She was baptised Ana de Sousa in Luanda as part of the deal. Full story: S03 EP11."),
"R2":m(DATE,"R2","Driven Out of Ndongo, Queen Nzinga Built a New Kingdom in Matamba | S03 EP11",
 "Guerrilla war, alliances and a peace treaty in her seventies.\nDocumented: Portuguese records and Capuchin accounts."+"\n\nWhat makes a leader impossible to defeat?",["#UntoldHistory","#AfricanHistory","#QueenNzinga","#Angola"],
 "Nzinga signed a peace treaty with Portugal in 1656. Full story: S03 EP11."),
"R3":m(DATE,"R3","Queen Nzinga: Resistance Hero, and a More Complicated Story | S03 EP11",
 "Why historians stress the complexity of her legacy.\nDocumented: historical scholarship."+"\n\nCan someone be a hero and complicit at once?",["#UntoldHistory","#AfricanHistory","#QueenNzinga","#WhatReallyHappened"],
 "She is a national hero in Angola with statues in Luanda. Full story: S03 EP11."),
}
write(D,TAG,"S03E11",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
