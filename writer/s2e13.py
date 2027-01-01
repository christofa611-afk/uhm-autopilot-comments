import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-19"; D="days/"+DATE; TAG="S02 • EP. 13"
DOMBO="seventeenth century southern African warrior king with a feathered headdress and shield leading an army across a plateau, dramatic sky"
HERDER="young southern African herdsman watching cattle on a grassy plateau, seventeenth century"
CATTLE="large herd of cattle on the Zimbabwe plateau at sunset"
WARRIORS="southern African warriors with shields and spears charging down a hill, dust, wide shot"
DAMBARARE="Portuguese trading settlement with small church and thatched houses on the Zimbabwe plateau, seventeenth century"
FEIRA="riverside trading fair with thatched huts, African and Portuguese traders, seventeenth century"
MUTAPA="seventeenth century southern African king in leopard skin seated in a pole stockade, worried advisers"
PRAZO="Portuguese colonial estate house beside the Zambezi with armed African guards, seventeenth century"
KHAMI="stone-walled terraced platforms of Khami ruins with decorative chequered patterns, Zimbabwe"
DANANGOMBE="stone-walled ruins of Danangombe with decorated walls among trees, Zimbabwe"
STONE="dry-stone wall with chequered decorative pattern, close up, warm light"
COUNCIL="southern African elders in a council meeting under a tree, serious faces"
SPIRIT="southern African spirit medium in a trance, wearing beads and cloth, firelight"
GOLDMINE="southern African miners digging a narrow shaft into a hillside, firelight"
PORTREC="seventeenth century Portuguese official writing a report by candlelight, quill pen"
RUNNING="Portuguese settlers fleeing toward a river with belongings, dust and smoke behind them, seventeenth century"
ZAMBEZI="the Zambezi River valley with green hills and a wide river, aerial view"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="old map of southern Africa with the Zambezi and Limpopo rivers, candlelight"
EP=[
seg("In 1693, a southern African army swept down on a Portuguese settlement in the heart of the gold country. Within a few years, the Portuguese were pushed off the Zimbabwe plateau almost entirely.",[WARRIORS,DAMBARARE],"wind",["1693","swept","pushed"]),
seg("The man who led them had started life, according to tradition, as a herdsman. He became Changamire Dombo, founder of the Rozvi state.",[HERDER,DOMBO],"wind",["herdsman","Changamire","Rozvi"]),
seg("Last episode, the Barreto expedition was destroyed by disease. But Portugal did not leave. Over the next century, it crept back in by other means.",[ZAMBEZI,PRAZO],"fire",["disease","century","crept"],"ACT ONE • THE CREEP"),
seg("In the 1600s, the Mutapa kingdom weakened. Rival claimants to the throne fought each other, and some turned to the Portuguese for help.",[MUTAPA,COUNCIL],"fire",["weakened","rival","help"]),
seg("In 1629, a Mutapa ruler named Mamvura signed a treaty that made him, on paper, a vassal of Portugal. Portuguese traders gained the right to move freely and to mine.",[MUTAPA,PORTREC],"wind",["1629","Mamvura","vassal"]),
seg("It was not a conquest by battle. It was a conquest by alliance, debt and civil war. The Portuguese backed the claimant who promised most.",[COUNCIL,PORTREC],"fire",["alliance","debt","civil"]),
seg("Along the Zambezi, Portuguese and mixed Afro-Portuguese families built huge estates called prazos, with private armies of African soldiers known as chikunda.",[PRAZO,ZAMBEZI],"wind",["prazos","armies","chikunda"]),
seg("On the plateau, Portuguese traders set up fairs and settlements. One of the most important was Dambarare, a small town with a church, near the gold fields.",[DAMBARARE,FEIRA],"fire",["fairs","Dambarare","church"]),
seg("For local people, this period was often hard. Portuguese traders and estate holders took tribute, labour and land, and their armed followers raided neighbours.",[PRAZO,COUNCIL],"wind",["hard","tribute","raided"]),
seg("The Mutapa kings did not simply accept this. Several tried to throw off Portuguese control, and some succeeded for a time. But each civil war opened the door again.",[MUTAPA,WARRIORS],"fire",["accept","throw","door"]),
seg("Meanwhile, to the southwest, the Torwa state at Khami, which we met in Episode Eight, was also changing. And from the southwest, a new power was rising.",[KHAMI,MAP],"fire",["Torwa","Khami","rising"],"ACT TWO • THE HERDSMAN"),
seg("Traditions say Changamire Dombo began as a herdsman for the Mutapa ruler, and built up his own following of cattle and men.",[HERDER,CATTLE],"wind",["herdsman","cattle","following"]),
seg("The name Changamire was a title, which appears in Portuguese records from the late 1400s. Dombo was the man who made it famous.",[PORTREC,DOMBO],"fire",["title","1400s","famous"]),
seg("Oral traditions credit him with powerful magic and remarkable military skill. Portuguese sources simply describe him as a formidable and feared enemy.",[SPIRIT,WARRIORS],"wind",["magic","military","feared"]),
seg("By the 1680s, Dombo had broken with the Mutapa, defeated Portuguese-backed forces, and taken over the Torwa lands in the southwest. His followers became known as the Rozvi.",[DOMBO,KHAMI],"fire",["1680s","Torwa","Rozvi"]),
seg("Why did people follow him? Probably because many had suffered under Portuguese traders and estate holders, and because he was winning. Success attracts followers fast.",[DOMBO,COUNCIL],"wind",["follow","suffered","winning"]),
seg("Then he turned toward the Portuguese on the plateau. In 1693, Rozvi forces attacked Dambarare.",[WARRIORS,DAMBARARE],"wind",["Portuguese","1693","Dambarare"],"ACT THREE • THE STRIKE"),
seg("Portuguese reports describe the settlement being overrun, the traders killed or scattered, and the buildings destroyed. The survivors fled toward the Zambezi.",[RUNNING,DAMBARARE],"fire",["overrun","scattered","fled"]),
seg("Other Portuguese fairs on the plateau were abandoned soon afterwards. Dombo even attacked Portuguese positions in the eastern highlands.",[FEIRA,WARRIORS],"wind",["fairs","abandoned","highlands"]),
seg("Some accounts say the Mutapa ruler of the time had invited Dombo to help against rivals, and then lost control of his powerful ally. If true, it is a familiar story.",[MUTAPA,DOMBO],"fire",["invited","ally","familiar"]),
seg("Later Portuguese writers described the Rozvi ruler as the most feared power in the interior. Coming from the side that lost, that is quite a statement.",[PORTREC,DOMBO],"wind",["Portuguese","feared","statement"]),
seg("Dombo died around 1695 or 1696. But the result held. For more than a century, the Portuguese were kept largely off the plateau, confined to the Zambezi valley and the coast.",[DOMBO,ZAMBEZI],"fire",["1695","century","confined"]),
seg("The Rozvi state built its capitals at sites like Danangombe and Naletale, with stone walls decorated in patterns that continue the Great Zimbabwe tradition.",[DANANGOMBE,STONE],"wind",["Danangombe","Naletale","patterns"],"ACT FOUR • THE ROZVI STATE"),
seg("These were not copies. Rozvi builders developed their own style: platforms and terraces built against hills, topped with richly patterned walls, rather than vast free-standing enclosures.",[DANANGOMBE,STONE],"fire",["copies","terraces","patterned"]),
seg("Rozvi rulers, called Mambo, controlled trade carefully. Portuguese merchants could trade only at fairs the Rozvi permitted, much as the early Mutapa kings had demanded.",[DOMBO,FEIRA],"fire",["Mambo","permitted","demanded"]),
seg("So the Rozvi brought back the old system: African control of the gate. The stone-building tradition that began at Great Zimbabwe lived on for another century and more.",[STONE,DANANGOMBE],"wind",["control","gate","tradition"]),
seg("The Rozvi state lasted until the 1830s, when it was overrun during a period of upheaval in southern Africa known as the Mfecane. That story is for another season.",[WARRIORS,MAP],"fire",["1830s","upheaval","season"]),
seg("Changamire Dombo is remembered in Zimbabwe today as one of the great figures of resistance. Outside the region, he is almost unknown.",[DOMBO,SCHOL],"wind",["remembered","resistance","unknown"]),
seg("Next episode is our finale. We go back to the beginning, to the question of who built Great Zimbabwe, and the lie that tried to steal the answer for nearly a century.",[STONE,SCHOL],"wind",["finale","built","lie"],"NEXT • THE FINALE"),
seg("For now, one question. How did a herdsman become a king feared by an empire, and why have so few people heard his name?",[HERDER,DOMBO],"fire",["herdsman","feared","name"]),
]
adds=[(4,seg("Our sources are Portuguese records and Shona and Rozvi oral traditions. They agree on the outline, and differ on the details. Dates are approximate.",[SCHOL,COUNCIL],"fire",["records","traditions","approximate"])),
(10,seg("The chikunda soldiers and the prazo families would become a powerful force in the Zambezi valley for two centuries, sometimes loyal to Portugal, often acting for themselves.",[PRAZO,WARRIORS],"fire",["chikunda","centuries","themselves"])),
(16,seg("Cattle were wealth and power on the plateau. A man who controlled many cattle could reward followers, arrange marriages, and build an army.",[CATTLE,COUNCIL],"wind",["cattle","reward","army"])),
(22,seg("There are hints that the Rozvi used fast, disciplined tactics, and that their reputation for magic made enemies afraid before battles began.",[WARRIORS,SPIRIT],"fire",["disciplined","reputation","afraid"])),
(27,seg("Naletale's walls are among the most decorated in Zimbabwe, with chequered, herringbone and chevron patterns running along the top.",[STONE,DANANGOMBE],"fire",["Naletale","chequered","chevron"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("Tradition says he started as a herdsman. He ended up driving Portugal off the Zimbabwe plateau.",[HERDER,DOMBO],"wind",["herdsman","Portugal"]),
seg("His name was Changamire Dombo, founder of the Rozvi state.",[DOMBO,WARRIORS],"fire",["Changamire","Rozvi"]),
seg("In 1693, his forces overran the Portuguese settlement of Dambarare.",[WARRIORS,DAMBARARE],"wind",["1693","Dambarare"]),
seg("Other Portuguese fairs on the plateau were abandoned.",[FEIRA,RUNNING],"fire",["fairs","abandoned"]),
seg("For more than a century, the Portuguese were largely kept off the plateau.",[ZAMBEZI,MAP],"wind",["century","plateau"]),
seg("Portuguese records called him formidable and feared.",[PORTREC,DOMBO],"fire",["formidable","feared"]),
seg("Oral traditions remember his skill and his magic.",[SPIRIT,COUNCIL],"wind",["skill","magic"]),
seg("He died around 1695, but his victory held.",[DOMBO,ZAMBEZI],"wind",["1695","held"]),
seg("Full story in Season Two, Episode Thirteen. Why don't more people know his name?",[DOMBO,HERDER],"fire",["know","name"]),
]
R2=[
seg("Portugal never conquered the Mutapa kingdom in battle. It did something slower.",[MUTAPA,PORTREC],"wind",["never","slower"]),
seg("Rival claimants to the throne fought each other in the 1600s.",[COUNCIL,MUTAPA],"fire",["rival","1600s"]),
seg("The Portuguese backed whichever one promised most.",[PORTREC,COUNCIL],"wind",["backed","promised"]),
seg("In 1629, a Mutapa ruler signed a treaty making him, on paper, Portugal's vassal.",[MUTAPA,PORTREC],"fire",["1629","vassal"]),
seg("Traders gained the right to move freely and to mine.",[FEIRA,GOLDMINE],"wind",["traders","mine"]),
seg("It was conquest through alliance, debt and civil war.",[COUNCIL,PRAZO],"fire",["alliance","civil"]),
seg("Divided kingdoms are easier to influence.",[MUTAPA,MAP],"wind",["divided","influence"]),
seg("Afro-Portuguese estates with private armies spread along the Zambezi.",[PRAZO,ZAMBEZI],"wind",["estates","armies"]),
seg("Full story in Season Two, Episode Thirteen. Is a treaty signed in civil war really a choice?",[PORTREC,COUNCIL],"fire",["treaty","choice"]),
]
R3=[
seg("The stone-building tradition of Great Zimbabwe did not die. It moved.",[STONE,DANANGOMBE],"wind",["tradition","moved"]),
seg("Under the Rozvi state, new stone capitals rose at Danangombe and Naletale.",[DANANGOMBE,STONE],"fire",["Danangombe","Naletale"]),
seg("Naletale's walls carry chequered, herringbone and chevron patterns.",[STONE,STONE],"wind",["chequered","chevron"]),
seg("Some consider them the most decorated walls in Zimbabwe.",[STONE,DANANGOMBE],"fire",["decorated","Zimbabwe"]),
seg("They were built in the late 1600s and 1700s, centuries after Great Zimbabwe.",[DANANGOMBE,SCHOL],"wind",["1600s","centuries"]),
seg("One tradition, more than four hundred years of stone.",[STONE,KHAMI],"fire",["tradition","stone"]),
seg("Most visitors have never heard of them.",[DANANGOMBE,STONE],"wind",["visitors","heard"]),
seg("They continue a story that began at Great Zimbabwe itself.",[STONE,KHAMI],"wind",["continue","began"]),
seg("Full story in Season Two, Episode Thirteen. How many great ruins are hiding in plain sight?",[DANANGOMBE,STONE],"fire",["ruins","sight"]),
]
H=["#UntoldHistory","#AfricanHistory","#Rozvi","#Zimbabwe","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Changamire Dombo: The Herdsman King Who Drove Portugal Off the Plateau | S02 EP13",
 "In 1693 the Rozvi forces of Changamire Dombo overran the Portuguese settlement of Dambarare, and for over a century the Portuguese were largely kept off the Zimbabwe plateau. The stone-building tradition lived on at Danangombe and Naletale.\n\nThe Stone City • Season 2, Episode 13: The Rozvi.\nDocumented: the 1629 treaty; the 1693 attack on Dambarare in Portuguese records. Tradition: Dombo's origins as a herdsman.\n\nHow did a herdsman become a king feared by an empire?",H,
 "The Rozvi state lasted until the 1830s. Finale tomorrow: Who built Great Zimbabwe, and the lie that lasted nearly a century."),
"R1":m(DATE,"R1","Changamire Dombo: The Herdsman Who Drove Portugal From Zimbabwe | S02 EP13",
 "The founder of the Rozvi state and the 1693 attack on Dambarare.\nDocumented: Portuguese records. Tradition: his early life."+"\n\nWhy don't more people know his name?",["#UntoldHistory","#AfricanHistory","#Rozvi","#Zimbabwe"],
 "Changamire was a title; Dombo is the ruler who made it famous. Full story: S02 EP13."),
"R2":m(DATE,"R2","How Portugal Took Influence Over Monomotapa Without Winning a Battle | S02 EP13",
 "Civil war, alliances and the 1629 treaty.\nDocumented: Portuguese records."+"\n\nIs a treaty signed in civil war really a choice?",["#UntoldHistory","#AfricanHistory","#Mutapa","#WhatReallyHappened"],
 "Afro-Portuguese prazo estates along the Zambezi had private armies. Full story: S02 EP13."),
"R3":m(DATE,"R3","Naletale and Danangombe: The Stone Cities Built After Great Zimbabwe | S02 EP13",
 "The Rozvi capitals that carried on the stone tradition.\nDocumented: archaeological sites in Zimbabwe."+"\n\nHow many great ruins are hiding in plain sight?",["#UntoldHistory","#AfricanHistory","#Zimbabwe","#GreatZimbabwe"],
 "Naletale's decorated wall is one of the finest in Zimbabwe. Full story: S02 EP13."),
}
write(D,TAG,"S02E13",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
