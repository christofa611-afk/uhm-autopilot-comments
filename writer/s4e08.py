import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-11"; D="days/"+DATE; TAG="S04 • EP. 08"
HELENA="the remote volcanic island of Saint Helena rising steeply from the South Atlantic, cliffs, clouds"
VALLEY="green valley on Saint Helena with a stream and wild fruit trees, sixteenth century"
LOPES="sixteenth century Portuguese man living alone on an island, simple clothes, standing by a cave entrance, calm"
CAVE="small cave shelter on a volcanic island with a fire and simple tools"
GOA="sixteenth century Portuguese Goa with churches and a harbour, India"
SHIP="Portuguese carrack anchored off Saint Helena with a small boat rowing ashore, sixteenth century"
ROOSTER="a rooster on a rocky shore of a remote island, morning light"
GARDEN="small vegetable garden and fruit trees planted on a remote island, sixteenth century"
GOATS="wild goats on steep green slopes of a remote volcanic island"
LISBON="Lisbon harbour in the sixteenth century, ships arriving"
POPE="sixteenth century Pope receiving a humble visitor in a Vatican hall"
KING="sixteenth century Portuguese King João III on a throne"
CHAPEL="tiny chapel built beside a stream on Saint Helena, sixteenth century"
ALBUQUERQUE="sixteenth century Portuguese governor Afonso de Albuquerque with a long white beard, stern"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
SELKIRK="eighteenth century castaway on Juan Fernández island in goatskin clothes, looking out to sea"
OCEAN="empty South Atlantic ocean with no land in sight, horizon"
EP=[
seg("In 1516, a Portuguese ship stopped at a tiny island in the middle of the South Atlantic. One passenger hid in the forest as the ship sailed away. He chose to stay alone on that island, and he lived there for most of thirty years.",[HELENA,LOPES],"wind",["1516","alone","thirty"]),
seg("His name was Fernão Lopes. When rescue came, he refused it. Why would a man choose loneliness over going home?",[LOPES,SHIP],"fire",["Fernão Lopes","refused","loneliness"]),
seg("Last episode, Bartolomeu Dias faced the choice to push on or turn back. This episode is about people who were left behind, and one who chose to stay.",[OCEAN,HELENA],"fire",["Dias","left","stay"],"ACT ONE • THE MAN"),
seg("Our sources include Portuguese chronicles, especially the historian Gaspar Correia, and later accounts. Some details vary, but the core story is accepted by historians.",[SCHOL,LOPES],"wind",["chronicles","Correia","accepted"]),
seg("Fernão Lopes was a Portuguese soldier in India. In 1510, Portugal captured Goa under the governor Afonso de Albuquerque. Lopes stayed there.",[GOA,ALBUQUERQUE],"fire",["soldier","Goa","Albuquerque"]),
seg("During the fighting, Lopes and other Portuguese renegades went over to the side of the local Muslim ruler. When Albuquerque retook Goa, he punished the renegades severely. Lopes was punished harshly and publicly, as an example to others.",[ALBUQUERQUE,GOA],"wind",["renegades","retook","example"]),
seg("He could not face returning to Portugal and his family. In 1516, aboard a ship heading home, he slipped ashore at Saint Helena, a remote uninhabited island in the South Atlantic, and hid.",[SHIP,HELENA],"fire",["family","Saint Helena","hid"]),
seg("Saint Helena had been discovered by the Portuguese only in 1502. It lies nearly two thousand kilometres from Africa. It had fresh water, forests and no people.",[HELENA,VALLEY],"wind",["1502","two thousand","no people"],"ACT TWO • ALONE"),
seg("Imagine the first night. A man alone on a dark island in the middle of an ocean, watching the lights of the ship disappear, knowing there might never be another.",[HELENA,OCEAN],"wind",["first night","alone","never"]),
seg("At first, Lopes hid whenever ships arrived. The crew left him food and supplies. Over time, sailors learned he was harmless, and they began to leave him seeds, tools and animals.",[SHIP,CAVE],"fire",["hid","harmless","seeds"]),
seg("Sailors were surprisingly kind to him. They seem to have seen him as a hermit, a man of sorrow, rather than a traitor. Some left letters and gifts. A few tried to persuade him to leave.",[SHIP,LOPES],"fire",["kind","hermit","persuade"]),
seg("He planted gardens and fruit trees. He raised goats, chickens and other animals. The island's valleys became a small farm, supplying passing ships with fresh food and water.",[GARDEN,GOATS],"wind",["gardens","goats","farm"]),
seg("One story says a rooster was left with him, and became his companion, following him around. It may be a legend, but it is a striking image of how lonely he must have been.",[ROOSTER,LOPES],"fire",["rooster","companion","lonely"]),
seg("Saint Helena's weather is mild, with rain and green valleys inland, even though its coasts are steep and barren. Lopes chose his spot well, near water and shelter.",[VALLEY,CAVE],"wind",["mild","valleys","shelter"]),
seg("He lived in a cave or simple shelter, wore what clothing sailors gave him, and spent long months entirely alone between ships.",[CAVE,LOPES],"wind",["cave","clothing","alone"]),
seg("Think about the decision he made, again and again. Every passing ship was a chance to leave. Every time, he stayed.",[SHIP,LOPES],"fire",["decision","chance","stayed"],"ACT THREE • THE RETURN"),
seg("Around 1530, he did leave. He sailed to Portugal and met King João the Third. Then he travelled to Rome and confessed to the Pope, who granted him forgiveness.",[KING,POPE],"wind",["1530","João","Pope"]),
seg("The king and the Pope offered him a new life. He asked for one thing: permission to return to Saint Helena. It was granted.",[POPE,HELENA],"fire",["new life","return","granted"]),
seg("Portuguese ships returning from India now had a reliable stop where they could find fresh fruit, vegetables and water. For crews suffering from scurvy after months at sea, that was life-saving.",[GARDEN,SHIP],"fire",["reliable","scurvy","life-saving"]),
seg("He went back to the island and lived there for many more years, until his death around 1545. His farm and the animals he had raised helped supply ships for decades.",[HELENA,GARDEN],"wind",["back","1545","supply"]),
seg("Historians note that his choice also says something about honour in his world. Disgrace was almost worse than death. On the island, nobody looked at him with pity or contempt.",[SCHOL,LOPES],"fire",["honour","disgrace","contempt"]),
seg("Why did he stay? Shame is part of the answer. In a world that judged him, the island offered peace. Hope of a normal life was replaced by acceptance of a different one.",[LOPES,VALLEY],"fire",["shame","peace","acceptance"],"ACT FOUR • HOPE VERSUS ACCEPTANCE"),
seg("His story is unusual, because most castaways desperately wanted rescue. Two centuries later, the Scottish sailor Alexander Selkirk was marooned on an island off Chile for four years. His story inspired Daniel Defoe's Robinson Crusoe.",[SELKIRK,OCEAN],"wind",["castaways","Selkirk","Crusoe"]),
seg("Selkirk had chosen to be left ashore after arguing with his captain about the ship's condition. He soon regretted it. Like Lopes, he survived by farming his days: hunting goats, building huts, and keeping routines.",[SELKIRK,GOATS],"wind",["chosen","regretted","routines"]),
seg("Survival psychologists say that castaways who survive often do two things: accept their situation quickly, and build routines that give life meaning. Lopes did both.",[SCHOL,GARDEN],"fire",["psychologists","accept","routines"]),
seg("The plants and animals he introduced also changed the island forever. Goats, in particular, later damaged its native forests. Even a lone castaway can reshape an ecosystem.",[GOATS,VALLEY],"wind",["introduced","forests","ecosystem"]),
seg("Saint Helena later became famous for another exile, Napoleon Bonaparte, who was sent there in 1815 and died there in 1821. But its first long-term resident was a broken soldier who chose it.",[HELENA,OCEAN],"wind",["Napoleon","1821","chose"]),
seg("Next episode, we go back to the desert, and to the unwritten laws that kept people alive there: who has the right to water, and the duty of hospitality to strangers.",[VALLEY,SCHOL],"wind",["desert","water","hospitality"],"NEXT • WATER LAW OF THE DESERT"),
seg("For now, one question. If you could start a new life alone on a peaceful island, far from the people who judged you, would you go home or stay?",[HELENA,LOPES],"fire",["alone","judged","stay"]),
]
H=["#UntoldHistory","#Survival","#SaintHelena","#Castaway","#HistoryDocumentary"]
R1=[
seg("In 1516, a man hid on a remote island and let his ship sail away.",[HELENA,SHIP],"wind",["1516","hid"]),
seg("Fernão Lopes, a Portuguese soldier, chose to stay alone on Saint Helena.",[LOPES,HELENA],"fire",["Fernão Lopes","Saint Helena"]),
seg("Ashamed after being punished in India, he could not face going home.",[GOA,LOPES],"wind",["ashamed","home"]),
seg("Passing sailors left him seeds, tools and animals.",[SHIP,GARDEN],"fire",["seeds","animals"]),
seg("He built gardens and supplied ships with fresh food.",[GARDEN,GOATS],"wind",["gardens","food"]),
seg("Years later, he met the king and the Pope, and asked to go back.",[POPE,KING],"fire",["king","Pope"]),
seg("He lived on the island until about 1545.",[HELENA,CAVE],"wind",["1545"]),
seg("Full story in Season Four, Episode Eight. Would you go home or stay?",[HELENA,LOPES],"fire",["home","stay"]),
]
R2=[
seg("Napoleon is the famous exile of Saint Helena. He was not the first.",[HELENA,OCEAN],"wind",["Napoleon","first"]),
seg("Three centuries earlier, Fernão Lopes lived there alone by choice.",[LOPES,HELENA],"fire",["Lopes","choice"]),
seg("He arrived in 1516, when the island had no inhabitants.",[SHIP,HELENA],"wind",["1516","no inhabitants"]),
seg("He farmed, raised animals and helped supply passing ships.",[GARDEN,GOATS],"fire",["farmed","ships"]),
seg("Napoleon arrived in 1815 and died there in 1821.",[HELENA,OCEAN],"wind",["1815","1821"]),
seg("Two exiles, three hundred years apart.",[HELENA,LOPES],"fire",["exiles","apart"]),
seg("One forced, one chosen.",[HELENA,OCEAN],"wind",["forced","chosen"]),
seg("Lopes asked the Pope for permission to return.",[POPE,LOPES],"fire",["Pope","return"]),
seg("He went back gladly.",[HELENA,GARDEN],"wind",["back","gladly"]),
seg("Full story in Season Four, Episode Eight. Which exile would you rather have been?",[HELENA,LOPES],"fire",["exile","rather"]),
]
R3=[
seg("Robinson Crusoe was partly inspired by a real castaway.",[SELKIRK,OCEAN],"wind",["Crusoe","real"]),
seg("Alexander Selkirk was marooned on an island off Chile in 1704.",[SELKIRK,OCEAN],"fire",["Selkirk","1704"]),
seg("He survived for over four years before being rescued.",[SELKIRK,GOATS],"wind",["four years","rescued"]),
seg("He hunted goats and read his Bible to keep his mind steady.",[GOATS,SELKIRK],"fire",["goats","Bible"]),
seg("Psychologists say survivors accept their situation and build routines.",[SCHOL,SELKIRK],"wind",["accept","routines"]),
seg("Fiction made him famous, but the real man survived first.",[SELKIRK,SCHOL],"fire",["fiction","survived"]),
seg("The island is now named Robinson Crusoe Island.",[OCEAN,SELKIRK],"wind",["named","Crusoe"]),
seg("He later returned to Scotland, but never settled happily.",[SCHOL,SELKIRK],"fire",["Scotland","settled"]),
seg("Full story in Season Four, Episode Eight. Could you survive four years alone?",[SELKIRK,OCEAN],"fire",["four years","alone"]),
]
meta={
"EP":m(DATE,"EP","Fernão Lopes: The Man Who Chose to Live Alone on Saint Helena | S04 EP08",
 "In 1516 the Portuguese soldier Fernão Lopes hid on the uninhabited island of Saint Helena and let his ship leave. He farmed, raised animals and supplied passing ships, met the king and the Pope, and asked to go back. He lived there until about 1545.\n\nAgainst the Odds • Season 4, Episode 8: The Man Left on an Island.\nDocumented: Portuguese chronicles (Gaspar Correia). Debated: some details, including the rooster.\n\nIf you could start a new life alone on a peaceful island, would you go home or stay?",H,
 "Saint Helena lies nearly 2,000 km from Africa. Episode 9: Water Law of the Desert."),
"R1":m(DATE,"R1","Fernão Lopes, 1516: The Soldier Who Let His Ship Leave Him on an Island | S04 EP08",
 "A castaway by choice in the South Atlantic.\nDocumented: Portuguese chronicles."+"\n\nWould you go home or stay?",["#UntoldHistory","#Survival","#SaintHelena","#Castaway"],
 "Lopes met King João III and the Pope before returning. Full story: S04 EP08."),
"R2":m(DATE,"R2","Before Napoleon: Saint Helena's First Exile Arrived 300 Years Earlier | S04 EP08",
 "Two exiles of one remote island.\nDocumented: Portuguese chronicles; Napoleon's exile 1815-1821."+"\n\nWhich exile would you rather have been?",["#UntoldHistory","#SaintHelena","#Napoleon","#Castaway"],
 "Saint Helena was discovered by the Portuguese in 1502. Full story: S04 EP08."),
"R3":m(DATE,"R3","Alexander Selkirk: The Real Castaway Behind Robinson Crusoe | S04 EP08",
 "Four years alone on an island off Chile.\nDocumented: accounts of his 1709 rescue."+"\n\nCould you survive four years alone?",["#UntoldHistory","#Survival","#Castaway","#RobinsonCrusoe"],
 "Selkirk's island was renamed Robinson Crusoe Island in 1966. Full story: S04 EP08."),
}
write(D,TAG,"S04E08",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
