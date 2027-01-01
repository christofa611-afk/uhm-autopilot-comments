import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-10"; D="days/"+DATE; TAG="S02 • EP. 04"
TOWER="conical stone tower inside the Great Enclosure of Great Zimbabwe, narrow passage, dramatic light"
PASS="narrow curving passage between two tall dry stone walls, Great Zimbabwe, shafts of light"
ENCL="aerial view of the Great Enclosure of Great Zimbabwe, elliptical stone walls among green trees"
WALL="massive curved dry stone granite wall of Great Zimbabwe, chevron pattern along the top, golden light"
GRAIN="traditional southern African granary of clay and thatch on stilts, village"
KING="medieval southern African king in leopard skin and gold ornaments on a hilltop, attendants around him"
QUEEN="dignified medieval southern African royal woman in beads and cloth seated in a stone courtyard"
DIG="1890s treasure hunters digging at the base of a stone tower, sepia photograph style"
ARCH="modern archaeologist measuring a dry stone wall with a tape, southern Africa"
CEREMONY="southern African ritual gathering at night, drums and dancers around a fire inside stone walls"
INIT="young southern African women in beads at an initiation ceremony, singing, medieval village"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
HILL="Hill Complex of Great Zimbabwe, stone walls built among huge granite boulders on a hilltop, morning mist"
CHEV="close up of the chevron decorative pattern on top of an ancient stone wall"
NIGHT="Great Zimbabwe stone walls under a starry night sky, Milky Way"
PHALLIC="weathered stone monolith pillars standing in a ruined enclosure, southern Africa"
BIRD="carved soapstone bird on top of a stone pillar, Great Zimbabwe, dramatic sky"
EP=[
seg("In the heart of Great Zimbabwe stands a tower of solid stone. No door. No stairs. No room inside. So what was it for?",[TOWER,PASS],"wind",["solid","door","inside"]),
seg("For more than a century, people have dug under it, measured it, and argued about it. The conical tower is one of Africa's great architectural mysteries.",[DIG,TOWER],"wind",["dug","argued","mystery"]),
seg("Last episode, we followed the kings north from Mapungubwe to the Zimbabwe plateau. Now we go inside their greatest building.",[ENCL,HILL],"fire",["north","plateau","inside"],"ACT ONE • THE ENCLOSURE"),
seg("The Great Enclosure is an oval of massive walls in the valley below the Hill Complex. Its outer wall is the largest single stone structure in sub-Saharan Africa.",[ENCL,WALL],"wind",["oval","largest","sub-Saharan"]),
seg("Along the top of part of the outer wall runs a chevron pattern, the most elaborate decoration at the site. It faces the area where the tower stands.",[CHEV,WALL],"wind",["chevron","decoration","tower"]),
seg("Inside, a second wall runs parallel to the outer one, forming a narrow passage over fifty metres long. It is so tight in places that only one person can walk through.",[PASS,WALL],"wind",["passage","fifty","one"]),
seg("Walk to the end of that passage, and it opens onto a space dominated by the conical tower.",[PASS,TOWER],"fire",["end","opens","tower"]),
seg("The tower is about nine metres tall and over five metres across at the base. It is built of carefully fitted blocks, and it is completely solid.",[TOWER,TOWER],"wind",["nine","metres","solid"],"ACT TWO • THE TOWER"),
seg("Treasure hunters in the 1890s were convinced it hid gold. They dug at its base, and later explorers even tunnelled beneath it. They found nothing.",[DIG,TOWER],"wind",["treasure","dug","nothing"]),
seg("There was no burial, no hidden chamber, no hoard. Just stone, all the way through.",[TOWER,ARCH],"fire",["burial","chamber","stone"]),
seg("So if it held nothing, it must have meant something. And here the theories begin. Remember: none of these is proven. They are interpretations.",[SCHOL,TOWER],"fire",["meant","theories","proven"]),
seg("Theory one: a granary. In Shona villages, grain bins are often round with conical shapes. A giant stone granary could symbolise the ruler's role in feeding the people.",[GRAIN,TOWER],"wind",["granary","Shona","feeding"],"THEORY 1 • THE GRANARY"),
seg("In many southern African societies, the ruler received tribute in grain and redistributed it in hard times. A symbolic granary would say: abundance flows from the king.",[KING,GRAIN],"fire",["tribute","redistributed","abundance"]),
seg("Theory two: a symbol of male power or fertility. Some researchers have compared its shape to other symbols of masculinity found in the region. This idea is popular but contested.",[PHALLIC,TOWER],"fire",["male","fertility","contested"],"THEORY 2 • POWER AND FERTILITY"),
seg("Theory three: an initiation site. Some archaeologists, notably Thomas Huffman, have argued that the Great Enclosure was linked to the initiation of young women into adulthood, and that the tower played a role in those rituals.",[INIT,ENCL],"fire",["initiation","Huffman","rituals"],"THEORY 3 • INITIATION"),
seg("Others strongly disagree with that reading, and argue the Enclosure was mainly a royal residence. The debate between archaeologists has run for decades.",[ARCH,SCHOL],"fire",["disagree","residence","decades"]),
seg("Theory four: a symbol of the royal court itself, a monument to authority built where only the elite could see it, at the end of a passage the public could not enter.",[TOWER,QUEEN],"wind",["royal","monument","elite"],"THEORY 4 • A ROYAL MONUMENT"),
seg("Think about that passage again. Narrow, curving, high-walled. You cannot see the tower until you are almost on top of it. That is not an accident. It is theatre.",[PASS,TOWER],"fire",["narrow","see","theatre"]),
seg("Architecture can control how people feel. Make them squeeze through a tight space, then reveal something huge. It is the same trick used in temples and palaces all over the world.",[PASS,ENCL],"fire",["control","reveal","palaces"]),
seg("So which theory is right? Possibly more than one. A granary shape that also stood for royal abundance, in a space used for important ceremonies.",[TOWER,CEREMONY],"fire",["right","granary","ceremonies"],"ACT THREE • WHAT WE KNOW"),
seg("What we do know is that the people who built it never needed to explain it. Its meaning was obvious to them. We are the ones who lost the key.",[TOWER,NIGHT],"fire",["know","obvious","key"]),
seg("And we lost it partly because of the treasure hunters. Their digging destroyed the layers of soil around the tower that might have told us how the space was used.",[DIG,ARCH],"wind",["lost","digging","layers"]),
seg("Floors, hearths, small objects, even pollen and seeds can reveal what happened in a space. Once they are dug out carelessly, that evidence is gone forever.",[ARCH,SCHOL],"fire",["hearths","pollen","forever"]),
seg("Shona oral tradition offers its own perspectives, with the site remembered as an important ancestral and spiritual place. Many local people see it as sacred, not as a puzzle.",[CEREMONY,HILL],"fire",["Shona","ancestral","sacred"],"ACT FOUR • THE LIVING SITE"),
seg("Today, ceremonies are still held at Great Zimbabwe at certain times, and some groups claim a special connection to the site.",[CEREMONY,ENCL],"wind",["ceremonies","still","connection"]),
seg("That is worth remembering. The tower is a mystery to archaeologists. To some of the people whose ancestors built it, it is a place of meaning that does not need to be solved.",[TOWER,NIGHT],"fire",["mystery","ancestors","meaning"]),
seg("Next episode, we follow some of the most famous objects ever found at Great Zimbabwe: carved soapstone birds, carried off to museums abroad, and the long fight to bring them home.",[BIRD,HILL],"wind",["soapstone","birds","home"],"NEXT • THE SOAPSTONE BIRDS"),
seg("For now, one question. If you could ask the builders one thing about the tower, what would you ask them?",[TOWER,WALL],"fire",["ask","builders","tower"]),
]
adds=[(5,seg("The builders did not just stack stone. They planned how people would move through the space, where they would stop, and what they would see first.",[PASS,ENCL],"fire",["planned","move","see"])),
(9,seg("Close up, you can see how the blocks get slightly smaller near the top, and how the courses curve around the tower's body. It took real skill.",[TOWER,ARCH],"wind",["smaller","curve","skill"])),
(13,seg("A second, smaller tower stands next to it, much more ruined. Whatever the big tower meant, it may have had a partner.",[TOWER,PHALLIC],"wind",["second","ruined","partner"])),
(22,seg("Some researchers have even suggested astronomical alignments, but there is little solid evidence for that idea, and most archaeologists treat it with caution.",[NIGHT,SCHOL],"fire",["astronomical","evidence","caution"])),
(26,seg("Imagine the tower as part of a living compound, surrounded by houses of clay and thatch that have long since disappeared, full of people, smoke and sound.",[ENCL,CEREMONY],"wind",["living","houses","sound"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(i,sg)
R1=[
seg("Inside Great Zimbabwe stands a solid stone tower with no door, no stairs, and nothing inside.",[TOWER,PASS],"wind",["solid","door","nothing"]),
seg("The conical tower is about nine metres tall and over five metres wide at the base.",[TOWER,ENCL],"wind",["nine","five"]),
seg("Treasure hunters in the 1890s dug beneath it, sure it hid gold. They found only stone.",[DIG,TOWER],"fire",["treasure","1890s","stone"]),
seg("Theories say it was a symbolic granary, a sign of royal power, or part of initiation rituals.",[GRAIN,INIT],"fire",["granary","royal","initiation"]),
seg("None is proven, and archaeologists still argue.",[SCHOL,ARCH],"fire",["proven","argue"]),
seg("Its builders never needed to explain it. We are the ones who lost the key.",[TOWER,NIGHT],"wind",["builders","key"]),
seg("Full story in Season Two, Episode Four. What do you think it was for?",[TOWER,WALL],"fire",["think","for"]),
]
R2=[
seg("To reach Great Zimbabwe's mysterious tower, you had to squeeze through a passage only one person wide.",[PASS,TOWER],"wind",["squeeze","one","person"]),
seg("Inside the Great Enclosure, two parallel stone walls create a narrow corridor more than fifty metres long.",[PASS,WALL],"wind",["parallel","fifty"]),
seg("You cannot see the tower until you are almost on top of it.",[PASS,TOWER],"fire",["see","tower"]),
seg("Architects call this controlled revelation: squeeze people, then show them something huge.",[ENCL,TOWER],"fire",["controlled","huge"]),
seg("Temples and palaces around the world use the same trick.",[WALL,CHEV],"wind",["temples","palaces"]),
seg("The builders were designing an experience, not just a building.",[PASS,ENCL],"fire",["designing","experience"]),
seg("Full story in Season Two, Episode Four. Have you ever felt a building change your mood?",[PASS,TOWER],"fire",["building","mood"]),
]
R3=[
seg("Treasure hunters destroyed more of Great Zimbabwe's history than time ever did.",[DIG,ENCL],"wind",["treasure","destroyed"]),
seg("In the 1890s, after colonial occupation, prospectors dug through the site looking for gold.",[DIG,HILL],"wind",["1890s","prospectors"]),
seg("They cleared away layers of soil that held floors, hearths and small objects.",[ARCH,DIG],"fire",["layers","hearths"]),
seg("Those layers could have told archaeologists how the spaces were used and when.",[ARCH,SCHOL],"fire",["layers","used"]),
seg("Once dug out carelessly, that evidence is gone forever.",[TOWER,ARCH],"wind",["evidence","forever"]),
seg("That is one reason the tower's purpose remains a mystery.",[TOWER,NIGHT],"fire",["purpose","mystery"]),
seg("Some early diggers even melted down gold objects they found, destroying them completely.",[DIG,ARCH],"wind",["melted","gold"]),
seg("Full story in Season Two, Episode Four. What history might still be lost to careless digging?",[DIG,ARCH],"fire",["lost","digging"]),
]
H=["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#HistoricalMystery","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Great Zimbabwe's Conical Tower: The Solid Stone Mystery With No Door | S02 EP04",
 "At the end of a narrow passage inside the Great Enclosure stands a nine-metre tower of solid stone. Treasure hunters dug beneath it and found nothing. So what was it for?\n\nThe Stone City • Season 2, Episode 4: The Tower With No Door.\nDocumented: the tower's structure and the damage done by 1890s digging. Theories (all debated): symbolic granary, symbol of power and fertility, initiation site, royal monument.\n\nIf you could ask the builders one thing about the tower, what would you ask?",H,
 "A smaller, ruined tower stands beside the great one. Episode 5: the soapstone birds of Great Zimbabwe and their long road home."),
"R1":m(DATE,"R1","Great Zimbabwe's Conical Tower: No Door, No Stairs, Nothing Inside | S02 EP04",
 "The solid stone tower in the Great Enclosure and the theories about it.\nDocumented: its structure. Debated: its purpose."+"\n\nWhat do you think it was for?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#HistoricalMystery"],
 "The theories range from a symbolic granary to a royal monument; none is proven. Full story: S02 EP04."),
"R2":m(DATE,"R2","The Narrow Passage of Great Zimbabwe: Ancient Architecture as Theatre | S02 EP04",
 "How the Great Enclosure's parallel passage controls what visitors see.\nDocumented: the site's layout."+"\n\nHave you ever felt a building change your mood?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#AncientEngineering"],
 "The parallel passage runs more than 50 metres between the outer and inner walls. Full story: S02 EP04."),
"R3":m(DATE,"R3","How 1890s Treasure Hunters Destroyed Great Zimbabwe's Evidence | S02 EP04",
 "The colonial-era digging that erased key archaeological layers.\nDocumented: early excavation history."+"\n\nWhat history might still be lost to careless digging?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#Archaeology"],
 "Professional excavation only began in 1905, after much damage was done. Full story: S02 EP04."),
}
write(D,TAG,"S02E04",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
