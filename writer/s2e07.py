import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-13"; D="days/"+DATE; TAG="S02 • EP. 07"
SHERD="broken fragments of green celadon and blue and white Chinese porcelain on red soil, archaeological find, close up"
CELADON="intact green celadon Chinese bowl from the Yuan dynasty in soft light"
ENCL="aerial view of the Great Enclosure of Great Zimbabwe, elliptical stone walls among green trees"
HILL="Hill Complex of Great Zimbabwe, stone walls built among huge granite boulders on a hilltop, morning mist"
KILNS="medieval Chinese kilns at Jingdezhen with smoke rising and potters at work"
JUNK="giant Chinese treasure ship with red sails on the ocean, early fifteenth century, wide shot"
DHOW="Swahili dhow ship with a triangular sail on the Indian Ocean, medieval era, turquoise sea"
GIRAFFE="giraffe being led on a ship's deck by sailors, Chinese treasure fleet, fifteenth century painting style"
COURT="Ming dynasty imperial court with officials in silk robes admiring a giraffe, painting style"
COINS="small medieval copper coins with Arabic inscriptions on sand, close up"
BEADS="colourful glass trade beads from the Indian Ocean spread on a mat, close up"
GLASS="medieval Persian and Syrian glass vessels in soft museum light"
KING="medieval southern African king in leopard skin and gold ornaments on a hilltop, attendants around him"
TRADERS="Swahili traders in white robes meeting southern African traders on a riverbank, cloth and gold"
ARCH="archaeologist brushing soil from a pottery fragment in a trench, southern Africa"
MAP="old map of the Indian Ocean showing Africa, Arabia, India and China, candlelight"
MALINDI="medieval Swahili town of Malindi on the Kenyan coast with coral houses and palm trees"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
EP=[
seg("Archaeologists digging at Great Zimbabwe found pieces of Chinese porcelain, more than ten thousand kilometres from the kilns where it was made.",[SHERD,KILNS],"wind",["Chinese","porcelain","kilometres"]),
seg("How did a bowl from China end up on a hilltop in the middle of southern Africa, in the thirteen hundreds?",[CELADON,HILL],"wind",["China","hilltop","southern"]),
seg("Last episode, we visited Kilwa, the Swahili city that controlled the gold trade. Today, we trace the objects that came the other way.",[DHOW,TRADERS],"fire",["Kilwa","gold","other"],"ACT ONE • THE FINDS"),
seg("The porcelain found at Great Zimbabwe includes green celadon wares and some blue-and-white pieces. Most of it dates to roughly the thirteen and fourteen hundreds.",[SHERD,CELADON],"wind",["celadon","blue-and-white","fourteen"]),
seg("It was not alone. Excavators have also found Persian pottery, glass from the Middle East, and thousands of glass beads from India and beyond.",[GLASS,BEADS],"fire",["Persian","glass","beads"]),
seg("And one of the most remarkable finds of all: a copper coin from Kilwa, minted for Sultan al-Hasan ibn Sulaiman, the same sultan who built the great palace on the cliff.",[COINS,HILL],"fire",["coin","Kilwa","al-Hasan"]),
seg("Think about that. A coin from the coast, carried hundreds of kilometres inland to the capital whose gold paid for it.",[COINS,TRADERS],"wind",["coast","inland","gold"]),
seg("These objects are mostly fragments, but where they were found matters. Many came from the Hill Complex and elite areas, places linked to rulers.",[ARCH,HILL],"fire",["fragments","Hill","rulers"]),
seg("That suggests they were luxury goods. Imported porcelain was a sign of status, a way for the elite to show they were connected to the wider world.",[CELADON,KING],"fire",["luxury","status","connected"],"ACT TWO • THE MEANING"),
seg("It is the same reason people today display expensive foreign goods. Owning something rare, from far away, says something about who you are.",[CELADON,KING],"fire",["rare","far","who"]),
seg("Some fragments were even repaired, or kept long after they broke. To their owners, even a piece of a Chinese bowl was worth keeping.",[SHERD,ARCH],"fire",["repaired","piece","keeping"]),
seg("Now, the big question. Did Chinese traders come to Great Zimbabwe themselves?",[JUNK,HILL],"wind",["Chinese","traders","themselves"],"ACT THREE • THE CHINESE QUESTION"),
seg("The evidence says almost certainly not. The porcelain came through a long relay of trade, passed from merchant to merchant across the Indian Ocean.",[DHOW,MAP],"fire",["evidence","relay","merchant"]),
seg("Chinese goods reached ports in India, Southeast Asia and the Persian Gulf. From there, Arab, Persian, Indian and Swahili traders carried them on to the East African coast.",[MAP,DHOW],"wind",["India","Gulf","Swahili"]),
seg("Swahili merchants then traded them inland, along with cloth and beads, in exchange for gold and ivory.",[TRADERS,BEADS],"wind",["inland","cloth","ivory"]),
seg("So the bowl at Great Zimbabwe may have changed hands many times before it arrived. Each trader added a price, and the final owner paid for the whole journey.",[CELADON,TRADERS],"fire",["changed","hands","journey"]),
seg("But Chinese ships did reach East Africa, briefly. Between 1405 and 1433, Admiral Zheng He led huge fleets across the Indian Ocean for the Ming emperor.",[JUNK,MAP],"wind",["1405","Zheng","He"]),
seg("Some of his ships, or ships sent alongside his voyages, reached the Swahili coast, including Malindi and Mogadishu, in the early fourteen hundreds.",[JUNK,MALINDI],"wind",["Malindi","Mogadishu","fourteen"]),
seg("One famous result: a giraffe. In 1414, a giraffe arrived at the Ming court, sent through a chain of diplomatic gifts that began in East Africa.",[GIRAFFE,COURT],"fire",["giraffe","1414","Ming"]),
seg("The giraffe probably travelled first from East Africa to Bengal, in India, and was then sent on to China as a gift. Animals, like porcelain, moved through relays.",[GIRAFFE,MAP],"wind",["Bengal","gift","relays"]),
seg("Chinese officials compared it to a mythical creature, the qilin, a sign of good fortune. Court painters recorded it. An African animal became a symbol in Beijing.",[COURT,GIRAFFE],"fire",["qilin","fortune","Beijing"]),
seg("But Zheng He's voyages came after Great Zimbabwe's porcelain was already arriving, and they never went inland. The porcelain story is about trade networks, not admirals.",[JUNK,SHERD],"fire",["after","inland","networks"]),
seg("After 1433, Ming China stopped the great voyages. The reasons are debated: cost, politics at court, and threats on China's northern borders.",[COURT,JUNK],"fire",["1433","stopped","debated"],"ACT FOUR • THE CONNECTED WORLD"),
seg("Imagine what might have happened if they had continued. Chinese fleets on the Swahili coast, decades before the Portuguese arrived. History could have looked very different.",[JUNK,DHOW],"wind",["continued","decades","different"]),
seg("Instead, it was Portuguese ships that arrived at the end of the fourteen hundreds, and they came looking for the same gold that had paid for that porcelain.",[DHOW,MAP],"wind",["Portuguese","same","gold"]),
seg("Portuguese records describe Swahili ports full of goods from India and China when they arrived. They had stumbled into a trading system that was centuries old.",[DHOW,MAP],"wind",["Portuguese","goods","centuries"]),
seg("The Portuguese did not build that system. They tried to take it over, with cannons instead of trade.",[DHOW,SCHOL],"fire",["build","take","cannons"]),
seg("Here is the bigger point. The finds at Great Zimbabwe show that southern Africa was not isolated. It was part of a trading world that linked three continents.",[HILL,MAP],"fire",["isolated","trading","continents"]),
seg("Colonial writers liked to imagine Africa as cut off from history until Europeans arrived. A green bowl from China, on a hill in Zimbabwe, says otherwise.",[SHERD,SCHOL],"fire",["colonial","cut","otherwise"]),
seg("Next episode, the great city begins to empty. Around the fourteen hundreds, Great Zimbabwe was gradually abandoned. Why would anyone leave a city like that?",[ENCL,HILL],"wind",["empty","abandoned","leave"],"NEXT • WHY GREAT ZIMBABWE WAS ABANDONED"),
seg("For now, one question. What objects in your home came from the other side of the world, and how many hands did they pass through to reach you?",[CELADON,MAP],"fire",["objects","world","hands"]),
]
EP=[sg if "a chain of diplomatic" not in sg["text"] else seg(sg["text"].replace("a chain of diplomatic gifts","a series of diplomatic gifts"),sg["shots"],sg["amb"],sg["highlight"]) for sg in EP]
adds=[(4,seg("Archaeologists sort these fragments by glaze, shape and decoration, then compare them with dated pieces from China. That is how we know roughly when they were made.",[ARCH,SHERD],"fire",["glaze","compare","dated"])),
(10,seg("And it worked in both directions. Gold from Zimbabwe ended up in jewellery, coins and treasuries across the Middle East and beyond.",[TRADERS,COINS],"wind",["directions","jewellery","treasuries"])),
(17,seg("The monsoon set the timetable. Ships left with one season's winds and returned with the next. A round trip across the ocean could take a year or more.",[DHOW,MAP],"wind",["monsoon","timetable","year"])),
(21,seg("Historians also point out that the voyages were mostly diplomatic, not commercial. They showed off Ming power and collected tribute and gifts.",[COURT,SCHOL],"fire",["diplomatic","power","tribute"])),
(25,seg("Every fragment in a museum drawer is a tiny piece of that story: of sailors, merchants, kings and craftspeople who never met but depended on each other.",[SHERD,ARCH],"fire",["fragment","never","depended"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(i,sg)
R1=[
seg("Chinese porcelain was found at Great Zimbabwe, more than ten thousand kilometres from China.",[SHERD,HILL],"wind",["Chinese","porcelain","ten"]),
seg("Green celadon and blue-and-white fragments date mostly to the thirteen and fourteen hundreds.",[CELADON,SHERD],"wind",["celadon","fourteen"]),
seg("Chinese traders almost certainly never came inland themselves.",[JUNK,HILL],"fire",["never","inland"]),
seg("The bowls travelled through a relay of Indian, Arab, Persian and Swahili merchants.",[DHOW,MAP],"wind",["relay","Swahili"]),
seg("At Great Zimbabwe, they were luxury goods for the elite.",[CELADON,KING],"fire",["luxury","elite"]),
seg("They prove southern Africa was part of a global trading world.",[MAP,HILL],"wind",["prove","global"]),
seg("Persian pottery and Middle Eastern glass were found there too.",[GLASS,ARCH],"wind",["Persian","glass"]),
seg("Full story in Season Two, Episode Seven. How many hands did that bowl pass through?",[CELADON,TRADERS],"fire",["hands","bowl"]),
]
R2=[
seg("In 1414, an African giraffe arrived at the court of the Ming emperor in China.",[GIRAFFE,COURT],"wind",["1414","giraffe","Ming"]),
seg("It came through diplomatic gifts linked to Admiral Zheng He's voyages across the Indian Ocean.",[JUNK,MAP],"wind",["Zheng","He","voyages"]),
seg("Chinese officials compared it to the qilin, a mythical creature of good fortune.",[COURT,GIRAFFE],"fire",["qilin","fortune"]),
seg("Court painters recorded the giraffe in detail.",[COURT,GIRAFFE],"wind",["painters","detail"]),
seg("Zheng He's fleets reached the Swahili coast in the early fourteen hundreds.",[JUNK,MALINDI],"fire",["Swahili","coast"]),
seg("Then, after 1433, China stopped the great voyages.",[COURT,JUNK],"wind",["1433","stopped"]),
seg("Decades later, Portuguese ships arrived on the same coast instead.",[DHOW,MAP],"wind",["Portuguese","coast"]),
seg("Full story in Season Two, Episode Seven. What if the voyages had continued?",[JUNK,DHOW],"fire",["voyages","continued"]),
]
R3=[
seg("A coin from the Swahili coast was found inside Great Zimbabwe.",[COINS,HILL],"wind",["coin","Swahili","Zimbabwe"]),
seg("It was minted at Kilwa for Sultan al-Hasan ibn Sulaiman in the thirteen hundreds.",[COINS,KILWA if False else DHOW],"fire",["Kilwa","al-Hasan"]),
seg("Kilwa grew rich by controlling the gold that came from Great Zimbabwe.",[TRADERS,COINS],"wind",["gold","controlled"]),
seg("So the coin travelled back inland, to the capital whose gold had paid for it.",[COINS,ENCL],"fire",["inland","paid"]),
seg("Alongside it were glass beads, Persian pottery and Chinese porcelain.",[BEADS,SHERD],"wind",["beads","porcelain"]),
seg("Southern Africa was never isolated from the world.",[MAP,HILL],"fire",["never","isolated"]),
seg("Archaeologists found it among other imports in elite areas of the site.",[ARCH,HILL],"fire",["imports","elite"]),
seg("Full story in Season Two, Episode Seven. What does one small coin tell you about a whole economy?",[COINS,ARCH],"fire",["coin","economy"]),
]
H=["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#IndianOceanTrade","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Chinese Porcelain at Great Zimbabwe: How Did It Get There? | S02 EP07",
 "Pieces of Chinese porcelain, Persian pottery, Middle Eastern glass and a Kilwa coin were all found at Great Zimbabwe. They reveal a trading world that linked southern Africa to Asia centuries before European ships arrived.\n\nThe Stone City • Season 2, Episode 7: The Chinese Porcelain Puzzle.\nDocumented: excavated imports at Great Zimbabwe; Zheng He's voyages (1405-1433); the giraffe at the Ming court (1414). Debated: why the Ming voyages ended.\n\nWhat objects in your home came from the other side of the world?",H,
 "The Kilwa coin found at Great Zimbabwe was minted for Sultan al-Hasan ibn Sulaiman. Episode 8: why Great Zimbabwe was abandoned."),
"R1":m(DATE,"R1","Chinese Porcelain Found at Great Zimbabwe, 10,000 km From China | S02 EP07",
 "How Chinese bowls reached southern Africa in the fourteenth century.\nDocumented: excavated porcelain at Great Zimbabwe."+"\n\nHow many hands did that bowl pass through?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#IndianOceanTrade"],
 "Most of the imported finds came from elite areas of the site. Full story: S02 EP07."),
"R2":m(DATE,"R2","The African Giraffe That Reached the Ming Emperor's Court in 1414 | S02 EP07",
 "Zheng He's voyages and the giraffe that amazed China.\nDocumented: Ming records and court paintings."+"\n\nWhat if the voyages had continued?",["#UntoldHistory","#AfricanHistory","#ZhengHe","#IndianOceanTrade"],
 "Zheng He's fleets reached Malindi and Mogadishu in the early 1400s. Full story: S02 EP07."),
"R3":m(DATE,"R3","A Kilwa Coin Found Inside Great Zimbabwe: Gold, Trade and the Coast | S02 EP07",
 "The Swahili copper coin excavated at Great Zimbabwe.\nDocumented: the coin's identification."+"\n\nWhat does one small coin tell you about a whole economy?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#Kilwa"],
 "Kilwa minted copper coins bearing its sultans' names in Arabic. Full story: S02 EP07."),
}
write(D,TAG,"S02E07",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
