import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-19"; D="days/"+DATE; TAG="S05 • EP. 02"
MEROE="dozens of steep narrow pyramids of Meroë on desert dunes at sunrise, Sudan, aerial view"
MEROE2="close view of a steep sandstone pyramid of Meroë with a small chapel entrance"
GIZA="the pyramids of Giza at dusk, Egypt"
CHAPEL="carved relief of a Kushite queen inside a pyramid chapel, sandstone"
SLAG="dark iron slag mounds beside ancient ruins in the Sudanese desert"
FURNACE="ancient African iron smelting furnace glowing at night, painterly"
SCRIPT="ancient Meroitic cursive script carved on a sandstone block"
FERLINI="nineteenth century European treasure hunter with workers at a desert pyramid, 1834, painterly"
GOLD="ancient Kushite gold jewellery with enamel in a museum case"
NILE="the Nile winding through the Sudanese desert, aerial view at sunrise"
CITY="ruins of the royal city of Meroë with temple columns, Sudan"
QUEEN="ancient Kushite queen in royal regalia, painterly"
AKSUM="ancient stone stelae of Aksum in Ethiopia"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="ancient map of the Nile valley from Egypt to Nubia, candlelight"
CARAVAN="ancient trade caravan with donkeys and camels along the Nile, painterly"
EP=[
seg("Ask most people which country has the most pyramids, and they will say Egypt. They would be wrong. Sudan has around two hundred ancient pyramids, more than Egypt.",[MEROE,GIZA],"wind",["most pyramids","Sudan","more than Egypt"]),
seg("And many of them were built centuries after Egypt stopped building its own.",[MEROE2,NILE],"fire",["centuries after"]),
seg("Last episode, the kings of Kush ruled Egypt and then returned home. This episode follows them south, to the city of Meroë and its pyramid fields.",[NILE,CITY],"fire",["Kush","Meroë","pyramid fields"],"ACT ONE • THE CITY OF MEROË"),
seg("Our sources are archaeology at Meroë and the royal cemeteries, Greek and Roman writers, and inscriptions in a script that can be read aloud but still cannot be fully understood. We will come back to that mystery.",[SCHOL,SCRIPT],"wind",["archaeology","Roman","mystery"]),
seg("After losing Egypt, the kings of Kush ruled from Napata. Over the following centuries, the royal centre moved south to Meroë, between the Nile and the Atbara River.",[NILE,MAP],"fire",["Napata","Meroë","Atbara"]),
seg("Meroë had advantages. It lay in a region with more rainfall, grazing land for cattle, and access to trade routes reaching the Red Sea and the interior of Africa.",[CARAVAN,NILE],"wind",["rainfall","cattle","trade routes"]),
seg("The city had a royal enclosure with palaces, temples to Amun and to local gods, and even a building with water channels that archaeologists once nicknamed the Royal Baths.",[CITY,NILE],"wind",["royal enclosure","temples","Royal Baths"]),
seg("From around the third century BC, royal burials took place at Meroë itself. Rulers, queens and nobles were buried under pyramids in cemeteries east of the city.",[MEROE,CITY],"fire",["royal burials","queens","cemeteries"]),
seg("These pyramids look very different from Giza. They are smaller, steeper and narrower, rising at sharp angles, usually with a small chapel built against one side.",[MEROE2,GIZA],"wind",["smaller","steeper","chapel"],"ACT TWO • WHY SO MANY"),
seg("And here is a key difference. The burial chamber was not inside the pyramid. It was cut into the rock underneath. The pyramid was a monument above the grave.",[MEROE2,CHAPEL],"fire",["burial chamber","underneath","monument"]),
seg("The steep angle may have been practical as well as stylistic. A narrow, steep pyramid needs far less stone and labour than a giant one, so a kingdom could build many of them.",[MEROE2,MEROE],"wind",["steep angle","less stone","many"]),
seg("So why so many? Part of the answer is time. Kushite rulers built pyramids for roughly a thousand years, from el-Kurru around 750 BC to Meroë in the fourth century AD.",[MEROE,NILE],"wind",["why so many","thousand years","fourth century"]),
seg("Another part is who received them. In Kush, pyramids were not only for kings. Queens and high-ranking nobles were buried under pyramids too.",[QUEEN,MEROE],"fire",["not only for kings","queens","nobles"]),
seg("The chapels show rulers making offerings to gods, often with Egyptian-style imagery mixed with local Kushite gods like Apedemak, a lion-headed war god.",[CHAPEL,QUEEN],"wind",["offerings","Apedemak","lion-headed"]),
seg("Meroë was famous for women in power. Several ruling queens, known by the title Kandake, governed Kush. Their images show them as powerful, broad figures wearing royal regalia.",[QUEEN,CHAPEL],"fire",["women in power","Kandake","regalia"],"ACT THREE • IRON AND WEALTH"),
seg("Kush grew wealthy through trade. Gold, ivory, ebony, incense and exotic animals passed through its territory toward Egypt and the Mediterranean world.",[CARAVAN,GOLD],"wind",["gold","ivory","Mediterranean"]),
seg("And Meroë produced iron. Around the city, archaeologists found huge mounds of iron slag, the waste left over from smelting.",[SLAG,FURNACE],"fire",["iron","slag","smelting"]),
seg("A British scholar once called Meroë the Birmingham of Africa, after the industrial English city. That description is now considered an exaggeration, but iron working was clearly important there.",[FURNACE,SCHOL],"wind",["Birmingham of Africa","exaggeration","iron working"]),
seg("Smelting needed huge amounts of charcoal, which means cutting a great deal of wood. Some researchers think this may have damaged the local environment over time, though the scale is debated.",[FURNACE,SLAG],"wind",["charcoal","environment","debated"]),
seg("Iron tools helped farming, and iron weapons strengthened the army. Kush remained a serious regional power that dealt with Ptolemaic Egypt and later with Rome.",[FURNACE,CITY],"fire",["farming","army","Rome"]),
seg("Now, the great mystery. Meroë developed its own writing system, known as Meroitic, in two forms: one based on hieroglyphs and one cursive.",[SCRIPT,CHAPEL],"wind",["mystery","Meroitic","cursive"],"ACT FOUR • THE SILENT SCRIPT"),
seg("In 1909, the British Egyptologist Francis Llewellyn Griffith worked out the sound values of the signs. So today, scholars can read Meroitic out loud.",[SCRIPT,SCHOL],"fire",["1909","Griffith","read out loud"]),
seg("But they still cannot understand most of it. The language has no close living relative to compare it with, and no long bilingual text like the Rosetta Stone has been found.",[SCRIPT,SCHOL],"wind",["cannot understand","no relative","Rosetta Stone"]),
seg("Meroitic is one of the oldest writing systems in sub-Saharan Africa, and it was used for centuries in temples, tombs and royal inscriptions.",[SCRIPT,CHAPEL],"wind",["oldest","sub-Saharan","centuries"]),
seg("Imagine reading a book aloud perfectly, without knowing what the words mean. That is where Meroitic studies stand, although scholars have identified some words and names.",[SCHOL,SCRIPT],"fire",["reading aloud","words mean","some words"]),
seg("The pyramids also suffered. In 1834, an Italian treasure hunter named Giuseppe Ferlini demolished the tops of several pyramids at Meroë looking for gold.",[FERLINI,MEROE2],"wind",["1834","Ferlini","demolished"]),
seg("In the pyramid of Queen Amanishakheto, he claimed to have found a hoard of gold jewellery. Much of it is now in museums in Munich and Berlin. Many of the pyramids still stand with their tops missing.",[GOLD,MEROE],"fire",["Amanishakheto","Munich","tops missing"]),
seg("The kingdom of Meroë declined in the fourth century AD. Its trade routes shifted, and a rising power to the southeast, Aksum, claimed victory in the region.",[AKSUM,CITY],"wind",["declined","trade","Aksum"]),
seg("In 2011, the archaeological sites of the Island of Meroë were listed as a UNESCO World Heritage Site. Yet very few tourists visit compared with Egypt.",[MEROE,NILE],"fire",["2011","UNESCO","few tourists"]),
seg("The lesson of Meroë is that a civilisation can be hidden in plain sight. The pyramids stand in the open desert, but the voices of their builders are still locked in an unread language.",[MEROE,SCRIPT],"wind",["plain sight","voices","unread language"]),
seg("Next episode, we meet the most famous queen of Kush, a one-eyed Kandake who fought the Roman Empire and won a treaty on her terms.",[QUEEN,CITY],"wind",["queen","Roman Empire","treaty"],"NEXT • THE QUEENS OF MEROË"),
seg("For now, one question. If scholars finally decipher Meroitic, what do you think the pyramid builders will tell us?",[SCRIPT,MEROE],"fire",["decipher","tell us"]),
]
R1=[
seg("Which country has the most ancient pyramids?",[GIZA,MEROE],"wind",["most"]),
seg("Not Egypt. Sudan.",[MEROE,NILE],"fire",["Sudan"]),
seg("Sudan has around two hundred pyramids, more than Egypt.",[MEROE,MEROE2],"wind",["two hundred"]),
seg("They are smaller and steeper than the pyramids of Giza.",[MEROE2,GIZA],"fire",["steeper"]),
seg("Queens and nobles were buried under them, not only kings.",[QUEEN,CHAPEL],"wind",["queens","nobles"]),
seg("Many were built centuries after Egypt stopped building its own.",[MEROE,NILE],"fire",["centuries after"]),
seg("Kushite rulers built pyramids for about a thousand years.",[MEROE2,MAP],"wind",["thousand years"]),
seg("Their burial chambers were cut into the rock below.",[MEROE2,CHAPEL],"fire",["rock below"]),
seg("Most tourists have never seen them.",[MEROE,NILE],"wind",["never seen"]),
seg("Full story in Season Five, Episode Two. Did you know Sudan had more pyramids than Egypt?",[MEROE,GIZA],"fire",["more pyramids"]),
]
R2=[
seg("The kingdom of Meroë had its own writing system.",[SCRIPT,CITY],"wind",["Meroë","writing"]),
seg("In 1909, a scholar worked out how to read its signs aloud.",[SCHOL,SCRIPT],"fire",["1909","aloud"]),
seg("But more than a century later, we still cannot understand most of it.",[SCRIPT,SCHOL],"wind",["cannot understand"]),
seg("The language has no close living relative.",[SCRIPT,MAP],"fire",["no relative"]),
seg("No Rosetta Stone for Meroitic has been found.",[SCHOL,SCRIPT],"wind",["Rosetta Stone"]),
seg("We can read it, but we cannot hear what it says.",[SCRIPT,CHAPEL],"fire",["read","says"]),
seg("An African civilisation still waiting to speak.",[MEROE,SCRIPT],"wind",["waiting to speak"]),
seg("Scholars have identified only some words and names.",[SCHOL,SCRIPT],"wind",["some words"]),
seg("Full story in Season Five, Episode Two. Could you be the one to crack it?",[SCRIPT,SCHOL],"fire",["crack it"]),
]
R3=[
seg("In 1834, an Italian treasure hunter arrived at the pyramids of Meroë.",[FERLINI,MEROE],"wind",["1834","Meroë"]),
seg("His name was Giuseppe Ferlini.",[FERLINI,MEROE2],"fire",["Ferlini"]),
seg("Looking for gold, he demolished the tops of several pyramids.",[MEROE2,FERLINI],"wind",["gold","demolished"]),
seg("He claimed he found a hoard of jewellery in Queen Amanishakheto's pyramid.",[GOLD,QUEEN],"fire",["Amanishakheto"]),
seg("Much of that gold is now in museums in Munich and Berlin.",[GOLD,SCHOL],"wind",["Munich","Berlin"]),
seg("Many of Meroë's pyramids still stand with their tops missing.",[MEROE,MEROE2],"fire",["tops missing"]),
seg("Treasure for one man, a loss for history.",[MEROE2,SCHOL],"wind",["treasure","loss"]),
seg("Today the site is protected by UNESCO.",[MEROE,NILE],"fire",["UNESCO"]),
seg("Full story in Season Five, Episode Two. Should that gold return to Sudan?",[GOLD,MEROE],"fire",["return","Sudan"]),
]
H=["#UntoldHistory","#AfricanHistory","#AncientAfrica","#Sudan","#Pyramids"]
meta={
"EP":m(DATE,"EP","More Pyramids Than Egypt: The Lost Pyramid Fields of Meroë in Sudan | S05 EP02",
 "Sudan has around 200 ancient pyramids, more than Egypt. At Meroë, queens and nobles were buried beneath steep pyramids, iron was smelted on a large scale, and a writing system was invented that we can read aloud but still not understand.\n\nKingdoms Forgotten • Season 5, Episode 2: More Pyramids Than Egypt.\nDocumented: archaeology at Meroë; Griffith's work on Meroitic (1909).\nDebated: the 'Birmingham of Africa' label.\n\nIf scholars decipher Meroitic, what will the pyramid builders tell us?",H,
 "Meroë's pyramids rise at much steeper angles than Giza's. Episode 3: The Queens of Meroë."),
"R1":m(DATE,"R1","Sudan Has More Pyramids Than Egypt: The Forgotten Pyramids of Kush | S05 EP02",
 "The steep pyramid fields of Meroë.\nDocumented: archaeology in Sudan."+"\n\nDid you know Sudan had more pyramids than Egypt?",["#UntoldHistory","#AfricanHistory","#Sudan","#Pyramids"],
 "Kushite pyramids were built for about a thousand years. Full story: S05 EP02."),
"R2":m(DATE,"R2","Meroitic: The African Script We Can Read Aloud but Still Cannot Understand | S05 EP02",
 "An undeciphered language of ancient Sudan.\nDocumented: Griffith's sign values (1909)."+"\n\nCould you be the one to crack it?",["#UntoldHistory","#AncientAfrica","#Sudan","#HistoricalMystery"],
 "Meroitic had a hieroglyphic form and a cursive form. Full story: S05 EP02."),
"R3":m(DATE,"R3","The Treasure Hunter Who Demolished the Tops of Meroë's Pyramids in 1834 | S05 EP02",
 "Giuseppe Ferlini and the gold of Queen Amanishakheto.\nDocumented: museum collections in Munich and Berlin."+"\n\nShould that gold return to Sudan?",["#UntoldHistory","#AfricanHistory","#Sudan","#Meroe"],
 "Many of Meroë's pyramids still stand without their tops. Full story: S05 EP02."),
}
write(D,TAG,"S05E02",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
