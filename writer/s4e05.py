import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-08"; D="days/"+DATE; TAG="S04 • EP. 05"
TREASURE="giant Chinese treasure ship with nine masts and red sails, Ming dynasty, early fifteenth century, sea"
FLEET="vast Ming Chinese fleet of hundreds of junks crossing the Indian Ocean, distant view"
ZHENGHE="Ming dynasty admiral Zheng He in red official robes standing on the deck of a large ship"
GIRAFFE="giraffe being led onto a Chinese ship at an East African harbour, fifteenth century, curious crowd"
QILIN="Ming dynasty silk painting of a giraffe presented at the Chinese imperial court, attendants"
YONGLE="Ming dynasty Yongle Emperor seated on the dragon throne in the Forbidden City"
MALINDI="medieval Swahili town of Malindi on the Kenyan coast with coral stone houses and a pillar tomb"
BENGAL="fifteenth century Bengal port with ships and traders, river delta"
PORCELAIN="Ming blue and white porcelain bowls and plates, close up, warm light"
MOGADISHU="medieval Mogadishu on the Somali coast with white stone buildings and mosques"
COMPASS="early Chinese magnetic compass, a spoon-shaped lodestone on a bronze plate"
CHART="the Mao Kun map, a long Chinese navigation chart scroll showing coasts and routes"
BURNING="Chinese court officials burning documents in a courtyard, Ming dynasty, smoke"
LAMU="Pate Island near Lamu, Kenya, with mangroves and a small village, present day"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
COURT="Ming dynasty imperial court ceremony with officials in rows, Forbidden City"
DHOW="Swahili dhow with a triangular sail near the Kenyan coast, medieval"
WOMAN="young Kenyan woman in Pate island with a Chinese scholarship letter, present day, smiling"
EP=[
seg("In the early fourteen hundreds, the largest fleet the world had ever seen sailed from China across the Indian Ocean. Some of its ships may have been many times bigger than anything in Europe. It reached East Africa, and sailed home with a giraffe.",[TREASURE,GIRAFFE],"wind",["largest","East Africa","giraffe"]),
seg("Then, within a few decades, China stopped sailing. The ships rotted, the records were lost, and the greatest navy on earth disappeared. Why?",[BURNING,FLEET],"fire",["stopped","lost","why"]),
seg("Last episode, we saw how the monsoon linked East Africa to the whole Indian Ocean. Now that same wind brings a fleet from the other side of Asia.",[FLEET,DHOW],"fire",["monsoon","fleet","Asia"],"ACT ONE • THE ADMIRAL"),
seg("The fleet's commander was Zheng He. Born around 1371 into a Muslim family in Yunnan, in southwest China, he was captured as a boy during the Ming conquest and served in the household of a prince.",[ZHENGHE,YONGLE],"wind",["Zheng He","Yunnan","prince"]),
seg("As a eunuch in imperial service, Zheng He was an outsider in some ways, yet he rose to command the largest navy of his age. His Muslim background also helped in diplomacy across the Islamic ports of the Indian Ocean.",[ZHENGHE,COURT],"wind",["outsider","Muslim","diplomacy"]),
seg("That prince seized the throne in 1402 and became the Yongle Emperor. Zheng He rose to become one of his most trusted commanders.",[YONGLE,ZHENGHE],"fire",["1402","Yongle","trusted"]),
seg("Our sources are Ming court records, inscriptions Zheng He set up, and accounts by men who sailed with him, especially the translator Ma Huan, who wrote a book describing the lands they visited.",[SCHOL,CHART],"fire",["inscriptions","Ma Huan","lands"]),
seg("Between 1405 and 1433, Zheng He led seven great voyages across the Indian Ocean, reaching Southeast Asia, India, Arabia, and East Africa.",[FLEET,CHART],"wind",["1405","seven","East Africa"]),
seg("The scale was enormous. Ming records describe fleets of over two hundred ships and around twenty-seven thousand men. The largest treasure ships are described as about one hundred and twenty metres long.",[TREASURE,FLEET],"fire",["two hundred","twenty-seven thousand","metres"],"ACT TWO • THE FLEET"),
seg("That size is debated. Many historians and engineers think ships that large would be very hard to build in wood, and suggest the real treasure ships were smaller, though still huge for the time.",[SCHOL,TREASURE],"wind",["debated","engineers","smaller"]),
seg("The fleet was a floating city: warships, horse transports, water tankers, supply ships, and treasure ships carrying silk, porcelain and gifts. Doctors, translators, astrologers and soldiers sailed with it.",[FLEET,PORCELAIN],"wind",["floating","water tankers","translators"]),
seg("Why sail at all? Not for conquest in the usual sense. The voyages displayed Ming power, collected tribute, brought foreign envoys to the emperor, and traded luxury goods.",[COURT,PORCELAIN],"fire",["power","tribute","envoys"]),
seg("Navigators used the magnetic compass, star observations, and detailed sailing charts. A later chart, known as the Mao Kun map, preserves routes from these voyages, including the East African coast.",[COMPASS,CHART],"wind",["compass","stars","Mao Kun"]),
seg("Survival on such long voyages depended on careful planning. The fleet carried fresh water in dedicated ships and planned stops to restock. Timing with the monsoon, as in our last episode, decided when the fleet could move.",[FLEET,COMPASS],"fire",["planning","water","monsoon"]),
seg("Now, the giraffe. In 1414, the fleet visited Bengal, where envoys from the East African city of Malindi were present. They had brought a giraffe as a gift. It was sent on to China.",[BENGAL,GIRAFFE],"fire",["1414","Bengal","Malindi"],"ACT THREE • THE GIRAFFE"),
seg("At the Ming court, the giraffe caused a sensation. Officials identified it with the qilin, a mythical creature in Chinese tradition whose appearance was a sign of a wise and virtuous ruler.",[QILIN,COURT],"wind",["sensation","qilin","virtuous"]),
seg("A court painting of the giraffe survives, with a poem praising the emperor. A gift from Africa became political propaganda in Beijing.",[QILIN,YONGLE],"fire",["painting","poem","propaganda"]),
seg("Then, on later voyages, around 1417 to 1419 and again in the early 1420s, the fleet sailed to East Africa itself, visiting Mogadishu, Barawa and Malindi, carrying envoys home and returning with more animals, including giraffes, zebras and ostriches.",[MALINDI,MOGADISHU],"wind",["Mogadishu","Malindi","zebras"]),
seg("Chinese porcelain had reached East Africa through trade long before Zheng He, as we saw at Great Zimbabwe. But these voyages were direct contact, at the highest level.",[PORCELAIN,MALINDI],"fire",["porcelain","Great Zimbabwe","direct"]),
seg("For East African rulers, contact with China brought prestige and trade goods. Malindi's envoys travelled all the way to Beijing and back. Imagine the stories they told at home.",[MALINDI,COURT],"wind",["prestige","Beijing","stories"]),
seg("Here is the dilemma. Exploration was costly. After the Yongle Emperor died in 1424, officials at court argued the voyages wasted money needed for defending China's northern borders.",[COURT,YONGLE],"wind",["costly","1424","borders"],"ACT FOUR • THE RETURN"),
seg("Zheng He made one final voyage from 1431 to 1433, and probably died during or soon after it. Then the voyages stopped.",[ZHENGHE,FLEET],"fire",["final","1433","stopped"]),
seg("Later, there are stories that court officials destroyed records of the voyages to stop anyone reviving them. Historians debate how much was deliberately destroyed and how much simply lost.",[BURNING,SCHOL],"wind",["destroyed","debate","lost"]),
seg("Some popular books have claimed Zheng He's fleet reached America or circled the globe. Historians reject those claims, as there is no reliable evidence. The real voyages are impressive enough.",[SCHOL,CHART],"fire",["claimed","reject","impressive"]),
seg("China turned inward. Within decades, Portuguese ships arrived in the same waters, and the balance of power in the Indian Ocean shifted toward Europe.",[DHOW,MALINDI],"fire",["inward","Portuguese","shifted"]),
seg("There is a modern epilogue. On Pate Island near Lamu, in Kenya, some families have a tradition of descent from Chinese sailors shipwrecked centuries ago. In 2005, a young woman from Pate received a scholarship to study in China after DNA tests suggested Chinese ancestry. Historians still debate the connection to Zheng He.",[LAMU,WOMAN],"wind",["Pate","2005","debate"]),
seg("Next episode, we stay at sea, but the story turns to survival. In 1552, a Portuguese ship wrecks off the coast of southern Africa, and hundreds of survivors must decide how to reach safety.",[DHOW,SCHOL],"wind",["1552","wrecks","survivors"],"NEXT • THE SÃO JOÃO WRECK"),
seg("For now, one question. If you held the greatest fleet in the world, would you keep exploring, or come home and guard what you had?",[TREASURE,COURT],"fire",["fleet","exploring","home"]),
]
H=["#UntoldHistory","#AfricanHistory","#ZhengHe","#Kenya","#HistoryDocumentary"]
R1=[
seg("In 1414, a giraffe from East Africa caused a sensation at China's imperial court.",[GIRAFFE,QILIN],"wind",["1414","giraffe"]),
seg("It had been brought by envoys from Malindi, in present-day Kenya.",[MALINDI,GIRAFFE],"fire",["Malindi","Kenya"]),
seg("Officials linked it to the qilin, a mythical creature of good omen.",[QILIN,COURT],"wind",["qilin","omen"]),
seg("It was taken as a sign that the emperor ruled wisely.",[YONGLE,QILIN],"fire",["sign","emperor"]),
seg("A court painting of it still survives.",[QILIN,SCHOL],"wind",["painting","survives"]),
seg("Admiral Zheng He's fleet later sailed to East Africa itself.",[FLEET,MALINDI],"fire",["Zheng He","East Africa"]),
seg("One animal linked two continents.",[GIRAFFE,CHART],"wind",["animal","continents"]),
seg("Full story in Season Four, Episode Five. What would you have thought seeing a giraffe for the first time?",[GIRAFFE,COURT],"fire",["giraffe","first"]),
]
R2=[
seg("Ming records describe treasure ships about one hundred and twenty metres long.",[TREASURE,CHART],"wind",["treasure","metres"]),
seg("That is much longer than Columbus's Santa Maria, at around eighteen to twenty-five metres.",[TREASURE,SCHOL],"fire",["Columbus","Santa Maria"]),
seg("Zheng He's fleets reportedly carried over twenty-seven thousand men.",[FLEET,ZHENGHE],"wind",["twenty-seven thousand"]),
seg("But many historians doubt ships that large could be built in wood.",[SCHOL,TREASURE],"fire",["doubt","wood"]),
seg("They may have been smaller, though still huge for their time.",[TREASURE,FLEET],"wind",["smaller","huge"]),
seg("Either way, it was the largest navy of its age.",[FLEET,COURT],"fire",["largest","navy"]),
seg("And it reached East Africa.",[MALINDI,FLEET],"wind",["reached","Africa"]),
seg("Full story in Season Four, Episode Five. How big were the treasure ships really?",[TREASURE,SCHOL],"fire",["big","really"]),
]
R3=[
seg("On a small island in Kenya, some families say their ancestors were Chinese sailors.",[LAMU,DHOW],"wind",["island","Chinese"]),
seg("Pate Island, near Lamu, has a tradition of shipwrecked sailors from long ago.",[LAMU,LAMU],"fire",["Pate","shipwrecked"]),
seg("In 2005, a young woman from Pate received a scholarship to study in China.",[WOMAN,LAMU],"wind",["2005","scholarship"]),
seg("DNA tests had suggested Chinese ancestry.",[WOMAN,SCHOL],"fire",["DNA","ancestry"]),
seg("Some link the story to Zheng He's fleets, which visited this coast in the 1400s.",[FLEET,MALINDI],"wind",["Zheng He","1400s"]),
seg("Historians say the connection is possible, but unproven.",[SCHOL,LAMU],"fire",["possible","unproven"]),
seg("Legends can carry real history, or grow from it.",[LAMU,SCHOL],"wind",["legends","history"]),
seg("Full story in Season Four, Episode Five. Can a family tradition be proof?",[WOMAN,LAMU],"fire",["tradition","proof"]),
]
meta={
"EP":m(DATE,"EP","Zheng He's Treasure Fleet in Africa: The Chinese Voyages and the Giraffe | S04 EP05",
 "Between 1405 and 1433, Admiral Zheng He led seven Ming voyages across the Indian Ocean, reaching Malindi and Mogadishu. A giraffe from Malindi was hailed in China as a qilin. Then the voyages stopped, and China turned inward.\n\nAgainst the Odds • Season 4, Episode 5: Zheng He at Malindi.\nDocumented: Ming records, the giraffe painting, the Mao Kun map. Debated: ship sizes and the Pate Island ancestry story.\n\nIf you held the greatest fleet in the world, would you keep exploring or come home?",H,
 "The giraffe reached China via Bengal in 1414. Episode 6: the São João wreck of 1552."),
"R1":m(DATE,"R1","The 1414 Giraffe From Malindi That China's Court Called a Qilin | S04 EP05",
 "An African gift that became Ming propaganda.\nDocumented: Ming court painting and records."+"\n\nWhat would you have thought seeing a giraffe for the first time?",["#UntoldHistory","#AfricanHistory","#ZhengHe","#China"],
 "A painting of the giraffe with a poem survives. Full story: S04 EP05."),
"R2":m(DATE,"R2","How Big Were Zheng He's Treasure Ships? The Debate Over Their Size | S04 EP05",
 "Ming records versus engineering doubts.\nDebated: ship dimensions."+"\n\nHow big were the treasure ships really?",["#UntoldHistory","#ZhengHe","#China","#MaritimeHistory"],
 "Ming sources describe fleets of over 200 ships. Full story: S04 EP05."),
"R3":m(DATE,"R3","Pate Island, Kenya: The Families Who Trace Their Roots to Chinese Sailors | S04 EP05",
 "A tradition, a DNA test and an unproven link to Zheng He.\nDebated: historical connection."+"\n\nCan a family tradition be proof?",["#UntoldHistory","#AfricanHistory","#Kenya","#ZhengHe"],
 "A young woman from Pate went to study in China in 2005. Full story: S04 EP05."),
}
write(D,TAG,"S04E05",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
