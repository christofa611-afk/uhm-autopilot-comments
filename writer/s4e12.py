import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-15"; D="days/"+DATE; TAG="S04 • EP. 12"
NIGER="the Niger River flowing wide through the Sahel at sunset, aerial view"
DELTA="Niger Delta mangrove creeks and channels reaching the Atlantic, aerial view"
INNERDELTA="Inner Niger Delta in Mali, flooded plains with villages on mounds, aerial view"
PARK="Scottish explorer Mungo Park in a top hat and travel coat by the Niger, 1796"
CANOE="explorer's boat on the Niger River with rapids ahead, 1806, distant view"
BUSSA="Bussa rapids on the Niger River with rocks and white water"
LANDER="two English brothers in travel clothes paddling a canoe down a wide African river, 1830"
MAP="eighteenth century European map of Africa with the Niger flowing east into an imagined lake, candlelight"
PTOLEMY="ancient map of Africa by Ptolemy, parchment, candlelight"
HERODOTUS="ancient Greek historian writing on a scroll, columns behind"
TIMBUKTU="Timbuktu by the Niger with mud mosques, Mali"
FISHERS="Bozo fishermen in pirogues casting nets on the Niger at dawn"
SEGOU="riverside town of Ségou on the Niger with mud-brick houses and boats"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
LONDON="the African Association meeting in a London room, gentlemen in wigs, 1788"
COAST="Atlantic coast of Nigeria with palm trees and the mouth of a river"
EP=[
seg("For more than two thousand years, the greatest scholars in the world could not answer a simple question: where does the Niger River go? Some said it flowed into the Nile. Some said it vanished into the desert. The answer cost dozens of explorers their lives.",[NIGER,MAP],"wind",["two thousand","Nile","explorers"]),
seg("And all along, the people who lived on the river knew exactly where it went.",[FISHERS,NIGER],"fire",["people","river","knew"]),
seg("Last episode, Idris Alooma crossed the Sahara to Mecca. This episode follows a river that crosses the Sahel, and the outsiders who risked everything to map it.",[NIGER,MAP],"fire",["Idris","river","map"],"ACT ONE • THE PUZZLE"),
seg("Our sources include ancient and medieval geographers, the journals of European explorers, and the oral and trading knowledge of the peoples of the river.",[SCHOL,FISHERS],"fire",["geographers","journals","oral"]),
seg("The Niger is Africa's third-longest river, over four thousand kilometres. It rises in the highlands of Guinea, close to the Atlantic, only about two hundred and fifty kilometres from the sea.",[NIGER,SCHOL],"wind",["third-longest","Guinea","Atlantic"]),
seg("Then it does something strange. Instead of flowing to the nearby coast, it flows northeast, away from the sea, toward the Sahara.",[NIGER,MAP],"fire",["strange","northeast","Sahara"]),
seg("In Mali, it spreads into the vast Inner Niger Delta, a seasonal wetland the size of Belgium. It passes Timbuktu at the edge of the desert. Then it bends in a great arc southeast.",[INNERDELTA,TIMBUKTU],"wind",["Inner Delta","Timbuktu","arc"]),
seg("Why such a strange route? Geologists think the upper Niger once flowed into an ancient inland lake in the Sahara, while a separate river drained to the sea. As the climate changed, the two systems joined into one.",[INNERDELTA,SCHOL],"wind",["geologists","inland lake","joined"]),
seg("Finally, it flows through Niger and Nigeria and enters the Atlantic through the enormous Niger Delta. A river that starts near the sea takes four thousand kilometres to reach it.",[DELTA,COAST],"fire",["Nigeria","Delta","four thousand"]),
seg("Outsiders found this hard to believe. Herodotus wrote of a river in Africa flowing east, and guessed it was the Nile. Ptolemy's maps showed confusing rivers in the interior.",[HERODOTUS,PTOLEMY],"wind",["Herodotus","Nile","Ptolemy"],"ACT TWO • THE GUESSES"),
seg("Medieval Arab geographers like al-Idrisi also thought the Niger flowed west, perhaps into the Senegal River. Others thought it ended in a great inland lake.",[MAP,SCHOL],"fire",["al-Idrisi","west","lake"]),
seg("Even Leo Africanus, who visited Timbuktu around 1510, wrote that the river flowed west. He was wrong.",[TIMBUKTU,SCHOL],"wind",["Leo Africanus","west","wrong"]),
seg("Some European writers even argued that the Niger and the Nile were the same river, connected somewhere in the unknown interior. It was a guess presented as geography.",[MAP,PTOLEMY],"fire",["Nile","same","guess"]),
seg("Meanwhile, the boatmen, fishers and traders of the Niger, like the Bozo and Somono peoples, knew the river intimately. Trade flowed along it for centuries, linking Djenné, Timbuktu and Gao. Local knowledge was simply not asked.",[FISHERS,SEGOU],"fire",["Bozo","Djenné","not asked"]),
seg("In 1788, a group of wealthy Britons in London formed the African Association to explore the interior, with the Niger as a top question. Commercial and imperial interest drove them.",[LONDON,MAP],"wind",["1788","Association","imperial"],"ACT THREE • THE EXPLORERS"),
seg("Several of their early explorers died before reaching it. Then, in 1796, a young Scottish surgeon named Mungo Park reached the Niger at Ségou and saw it flowing east. He confirmed the direction.",[PARK,SEGOU],"fire",["died","1796","east"]),
seg("Park's first journey was itself a survival epic. He was robbed, imprisoned for months by a local ruler, fell ill, and was nursed back to health by strangers. He wrote that a village woman fed and sheltered him and sang a song about the poor white man far from home.",[PARK,SEGOU],"wind",["robbed","imprisoned","song"]),
seg("Park returned in 1805 with a larger expedition to follow the river to its end. Disease destroyed most of his party. With a few survivors, he sailed hundreds of kilometres downriver.",[CANOE,NIGER],"wind",["1805","disease","downriver"]),
seg("In 1806, at the Bussa rapids in present-day Nigeria, his boat came under attack and he drowned. The river's end remained unknown to Europeans.",[BUSSA,CANOE],"fire",["1806","Bussa","drowned"]),
seg("Survivors later reported that Park had refused to stop or pay tolls to local rulers on the way, and fired on canoes that approached him. His haste and fear may have helped cause his end.",[CANOE,SCHOL],"fire",["tolls","fired","haste"]),
seg("Other expeditions failed. Theories multiplied: perhaps it joined the Congo, or vanished into the sand. The puzzle became a European obsession.",[MAP,SCHOL],"wind",["failed","Congo","obsession"]),
seg("Finally, in 1830, two brothers from Cornwall, Richard and John Lander, travelled to Bussa and paddled down the river. After being captured and released along the way, they reached the Atlantic through the Niger Delta.",[LANDER,DELTA],"fire",["1830","Lander","Atlantic"],"ACT FOUR • THE ANSWER"),
seg("The mystery was solved. The Niger flowed into the Gulf of Guinea, through a delta that European traders had visited for centuries, without realising it was the river's mouth.",[DELTA,COAST],"wind",["solved","Gulf of Guinea","mouth"]),
seg("And here is the bitter twist. The solution opened the interior to British trade and, later, colonisation. Within seventy years, the region would become the British colony of Nigeria.",[MAP,COAST],"fire",["twist","colonisation","Nigeria"]),
seg("The Niger Delta itself later became famous for palm oil in the nineteenth century, and for oil in the twentieth. The river's mouth would shape Nigeria's economy and politics for generations.",[DELTA,COAST],"wind",["palm oil","oil","generations"]),
seg("The survival lesson of the Niger is about curiosity and danger. Explorers paid with their lives for knowledge local people already had. And their success brought consequences they did not foresee.",[PARK,FISHERS],"wind",["curiosity","knowledge","consequences"]),
seg("Today, the Niger supports over a hundred million people across several countries, through fishing, farming and transport. The river outsiders could not find is one of the lifelines of West Africa.",[NIGER,FISHERS],"fire",["hundred million","fishing","lifelines"]),
seg("Next episode, we stay on the Niger, with a river empire that used the water itself as a weapon: the Songhai and their war fleets, and the strategy of waiting for the rains.",[NIGER,FISHERS],"wind",["Songhai","fleets","rains"],"NEXT • RIVER WAR"),
seg("For now, one question. Is a discovery still a discovery if the people living there already knew?",[FISHERS,MAP],"fire",["discovery","living","knew"]),
]
H=["#UntoldHistory","#AfricanHistory","#NigerRiver","#Exploration","#HistoryDocumentary"]
R1=[
seg("The Niger River starts just two hundred and fifty kilometres from the Atlantic.",[NIGER,COAST],"wind",["Niger","Atlantic"]),
seg("Then it flows away from the sea, toward the Sahara.",[NIGER,TIMBUKTU],"fire",["away","Sahara"]),
seg("It passes Timbuktu, bends in a great arc, and turns south.",[TIMBUKTU,NIGER],"wind",["Timbuktu","arc"]),
seg("It finally reaches the sea in Nigeria, over four thousand kilometres later.",[DELTA,COAST],"fire",["Nigeria","four thousand"]),
seg("For two thousand years, outside scholars could not work out its route.",[PTOLEMY,MAP],"wind",["scholars","route"]),
seg("The people living along it always knew.",[FISHERS,SEGOU],"fire",["people","knew"]),
seg("Geography's strangest river.",[NIGER,INNERDELTA],"wind",["strangest","river"]),
seg("Geologists think two ancient rivers joined into one.",[SCHOL,INNERDELTA],"wind",["geologists","joined"]),
seg("Full story in Season Four, Episode Twelve. Why does the Niger flow away from the sea?",[NIGER,MAP],"fire",["Niger","sea"]),
]
R2=[
seg("In 1796, Mungo Park became the first European known to see the Niger flowing east.",[PARK,SEGOU],"wind",["1796","Park"]),
seg("He returned in 1805 to follow it to its end.",[CANOE,NIGER],"fire",["1805","end"]),
seg("Disease destroyed most of his party.",[CANOE,SCHOL],"wind",["disease","party"]),
seg("In 1806, at the Bussa rapids, he drowned.",[BUSSA,CANOE],"fire",["1806","Bussa"]),
seg("In 1830, the Lander brothers finally followed the river to the Atlantic.",[LANDER,DELTA],"wind",["Lander","Atlantic"]),
seg("Its mouth was a delta Europeans had visited for centuries without knowing.",[DELTA,COAST],"fire",["mouth","centuries"]),
seg("Knowledge came at a heavy cost.",[PARK,MAP],"wind",["knowledge","cost"]),
seg("Within seventy years, the region became a British colony.",[MAP,COAST],"fire",["seventy","colony"]),
seg("Full story in Season Four, Episode Twelve. Was the answer worth the lives?",[PARK,BUSSA],"fire",["answer","lives"]),
]
R3=[
seg("In Mali, the Niger River spreads into a wetland about the size of Belgium.",[INNERDELTA,NIGER],"wind",["Mali","Belgium"]),
seg("The Inner Niger Delta floods each year, then slowly drains.",[INNERDELTA,FISHERS],"fire",["floods","drains"]),
seg("Fishers, farmers and herders time their lives to its rhythm.",[FISHERS,INNERDELTA],"wind",["fishers","rhythm"]),
seg("Villages sit on mounds above the floodwater.",[INNERDELTA,SEGOU],"fire",["villages","mounds"]),
seg("Millions of migratory birds winter there.",[INNERDELTA,NIGER],"wind",["birds","winter"]),
seg("Ancient Djenné grew rich at its edge.",[SEGOU,TIMBUKTU],"fire",["Djenné","edge"]),
seg("A delta in the middle of a continent.",[INNERDELTA,MAP],"wind",["delta","continent"]),
seg("Its flood can spread over tens of thousands of square kilometres.",[INNERDELTA,NIGER],"wind",["flood","thousands"]),
seg("Then it shrinks again in the dry season.",[INNERDELTA,FISHERS],"fire",["shrinks","dry"]),
seg("Full story in Season Four, Episode Twelve. How do people live with a river that moves?",[INNERDELTA,FISHERS],"fire",["live","moves"]),
]
meta={
"EP":m(DATE,"EP","Finding the Niger's End: The River Mystery That Took 2,000 Years to Solve | S04 EP12",
 "The Niger rises near the Atlantic, flows toward the Sahara, and reaches the sea in Nigeria 4,000 km later. Outsiders guessed wrong for two millennia. Mungo Park died trying; the Lander brothers found its mouth in 1830. Local people always knew.\n\nAgainst the Odds • Season 4, Episode 12: Finding the Niger's End.\nDocumented: Park's journals; the Lander expedition (1830).\n\nIs a discovery still a discovery if the people living there already knew?",H,
 "The Inner Niger Delta in Mali is roughly the size of Belgium. Episode 13: Surviving the Rainy Season Wars."),
"R1":m(DATE,"R1","Why the Niger River Flows Away From the Sea for 4,000 Kilometres | S04 EP12",
 "Geography's strangest river route.\nDocumented: hydrology and historical maps."+"\n\nWhy does the Niger flow away from the sea?",["#UntoldHistory","#AfricanHistory","#NigerRiver","#Geography"],
 "The Niger rises in Guinea's highlands. Full story: S04 EP12."),
"R2":m(DATE,"R2","Mungo Park and the Lander Brothers: The Deadly Race to Map the Niger | S04 EP12",
 "Exploration, disease and an answer found in 1830.\nDocumented: explorers' journals."+"\n\nWas the answer worth the lives?",["#UntoldHistory","#Exploration","#NigerRiver","#Nigeria"],
 "Park drowned at the Bussa rapids in 1806. Full story: S04 EP12."),
"R3":m(DATE,"R3","The Inner Niger Delta: A Wetland the Size of Belgium in the Sahel | S04 EP12",
 "Living with Mali's great seasonal flood.\nDocumented: geography and ecology."+"\n\nHow do people live with a river that moves?",["#UntoldHistory","#AfricanHistory","#Mali","#NigerRiver"],
 "Djenné grew at the edge of the Inner Delta. Full story: S04 EP12."),
}
write(D,TAG,"S04E12",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
