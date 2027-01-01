import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-14"; D="days/"+DATE; TAG="S02 • EP. 08"
ENCL="aerial view of the Great Enclosure of Great Zimbabwe, elliptical stone walls among green trees"
HILL="Hill Complex of Great Zimbabwe, stone walls built among huge granite boulders on a hilltop, morning mist"
EMPTY="empty overgrown stone ruins with grass growing between the walls, Great Zimbabwe, evening, silence"
CROWD="busy medieval southern African town with round houses, smoke and people, valley below stone walls"
FOREST="cleared hillsides with tree stumps and smoke, medieval southern Africa, deforestation"
CATTLE="thin cattle grazing on overgrazed bare ground, dust, southern African plateau"
FIELDS="exhausted farmland with poor sorghum crops, dry soil, medieval southern Africa"
WELL="women carrying water pots from a stream, medieval southern Africa, morning"
GOLDMINE="medieval southern African miners digging a narrow shaft into a hillside for gold ore, firelight"
ZAMBEZI="the Zambezi River valley with green hills and a wide river, aerial view"
KING="medieval southern African king in leopard skin and gold ornaments on a hilltop, attendants around him"
COUNCIL="southern African elders in a council meeting under a tree, serious faces, medieval"
TRADERS="Swahili traders in white robes meeting southern African traders on a riverbank, cloth and gold"
MIGR="medieval southern African families walking north across the savanna with cattle and belongings, dusty sunset"
KHAMI="stone-walled terraced platforms of Khami ruins with decorative chequered patterns, Zimbabwe"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
DROUGHT="cracked dry earth on the plateau with a lone tree, harsh sun, drought"
MAP="old map of southern Africa with the Zambezi and Limpopo rivers, candlelight"
EP=[
seg("At its height, Great Zimbabwe may have been home to thousands of people. By around 1450, they were mostly gone. No invasion is recorded. No fire. They simply left.",[CROWD,EMPTY],"wind",["thousands","gone","left"]),
seg("Why would anyone abandon a city of stone that took centuries to build? Archaeologists have several answers, and none of them is about a single dramatic moment.",[EMPTY,ENCL],"fire",["abandon","centuries","single"]),
seg("Last episode, we saw the Chinese porcelain and Kilwa coin that prove Great Zimbabwe was connected to the world. Now we look at why that connection could not save it.",[TRADERS,HILL],"fire",["porcelain","connected","save"],"ACT ONE • THE EVIDENCE"),
seg("First, the honest caveat. Nobody wrote down why Great Zimbabwe was abandoned. Like Mapungubwe, we reconstruct the story from layers of soil, animal bones, pottery, and the landscape.",[SCHOL,MAP],"fire",["caveat","reconstruct","layers"]),
seg("What the archaeology shows is a gradual decline in the fifteenth century. Fewer new buildings, less evidence of luxury trade, and a shrinking population.",[EMPTY,HILL],"wind",["gradual","fewer","shrinking"]),
seg("Theory one: the land wore out. A large town needs firewood, building timber, grazing and farmland, all within walking distance.",[FOREST,FIELDS],"wind",["land","firewood","grazing"],"THEORY 1 • THE LAND WORE OUT"),
seg("Over generations, thousands of people and their cattle would have stripped the surrounding area. Trees cut for fuel. Grass eaten to the roots. Soils exhausted by repeated planting.",[FOREST,CATTLE],"wind",["stripped","fuel","exhausted"]),
seg("Each year, women would walk further for firewood and water. Herders would drive cattle further for grass. Eventually, the city's own success becomes its problem.",[WELL,CATTLE],"fire",["further","firewood","success"]),
seg("This environmental theory is popular, though some researchers argue the evidence for severe degradation is weaker than once thought. It is debated, but it remains a strong candidate.",[SCHOL,FIELDS],"fire",["environmental","weaker","debated"]),
seg("Theory two: the trade moved. Great Zimbabwe's wealth depended on controlling gold going to the coast.",[TRADERS,GOLDMINE],"wind",["trade","moved","gold"],"THEORY 2 • THE TRADE MOVED"),
seg("In the fourteen hundreds, trade routes seem to have shifted north, toward the Zambezi valley. Gold from northern sources could reach the coast without passing through Great Zimbabwe at all.",[ZAMBEZI,MAP],"wind",["shifted","Zambezi","without"]),
seg("If the trade bypassed you, so did the taxes, the luxury goods, and the prestige. A capital that lost its trade lost its reason to exist.",[TRADERS,KING],"fire",["bypassed","taxes","prestige"]),
seg("At the same time, Kilwa itself was struggling with its own politics. Changes on the coast rippled inland.",[TRADERS,MAP],"wind",["Kilwa","struggling","rippled"]),
seg("Theory three: politics. Royal successions in this region were often disputed, as they were in Mali. A split in the ruling family could send rival branches off to found new capitals.",[COUNCIL,KING],"fire",["politics","disputed","rival"],"THEORY 3 • POLITICS"),
seg("And that is what seems to have happened. Two new powers rose after Great Zimbabwe: one in the north, near the Zambezi, and one in the southwest, at a site called Khami.",[MIGR,KHAMI],"wind",["two","north","Khami"]),
seg("The northern state became the Mutapa kingdom. The southwestern became the Torwa state, centred on Khami, with its own impressive stone walls and terraces.",[ZAMBEZI,KHAMI],"wind",["Mutapa","Torwa","terraces"]),
seg("Both carried on traditions from Great Zimbabwe: stone-walled royal centres, cattle wealth, and gold trade. The civilisation did not end. It divided and moved.",[KHAMI,HILL],"fire",["traditions","divided","moved"]),
seg("Theory four: climate again. Some researchers point to shifting rainfall patterns in the fifteenth century. The evidence here is less clear than at Mapungubwe, and it is debated.",[DROUGHT,SCHOL],"fire",["climate","rainfall","debated"],"THEORY 4 • CLIMATE"),
seg("So which theory is right? Probably a combination. Exhausted land made life harder. Shifting trade made the city less rich. Political rivalry gave people somewhere else to go.",[EMPTY,COUNCIL],"fire",["combination","harder","rivalry"],"ACT TWO • THE VERDICT"),
seg("When all three happen together, a great city does not fall. It fades, one family at a time, until only the walls remain.",[EMPTY,MIGR],"fire",["fades","family","walls"]),
seg("Movement was normal in this world. Farming and herding communities shifted their homes when land was tired. A capital moving was the same instinct, on a royal scale.",[MIGR,FIELDS],"wind",["movement","tired","royal"]),
seg("Here is a striking detail. People never fully forgot Great Zimbabwe. It remained a sacred place, used for ceremonies and remembered in oral tradition, long after the court moved away.",[HILL,COUNCIL],"fire",["forgot","sacred","ceremonies"]),
seg("Some groups continued to live in parts of the site in later centuries. The city emptied as a capital, but it never became meaningless.",[EMPTY,CROWD],"wind",["continued","capital","meaningless"]),
seg("The stone walls stayed because stone lasts. The clay and thatch houses of ordinary people slowly melted back into the earth.",[EMPTY,CROWD],"wind",["stone","clay","earth"]),
seg("There is a lesson here for any society. Success concentrates people and resources. If you do not manage that, success itself can become the problem.",[CROWD,FOREST],"fire",["success","concentrates","problem"],"ACT THREE • THE LESSON"),
seg("It also tells us something about the colonial myths we met in Episode One. Europeans who arrived in the 1890s saw empty ruins and assumed the builders had vanished. In fact, their descendants were living all around them.",[EMPTY,SCHOL],"fire",["myths","descendants","around"]),
seg("Next episode, we follow the northern branch, as a prince named Nyatsimba Mutota leads his people toward the Zambezi and founds the Mutapa kingdom.",[ZAMBEZI,KING],"wind",["Nyatsimba","Mutota","Mutapa"],"NEXT • THE MUTAPA KINGDOM RISES"),
seg("For now, one question. If your city's success was slowly using up everything around it, would you notice in time?",[CROWD,EMPTY],"fire",["success","using","notice"]),
]
adds=[(5,seg("Imagine walking through the valley in 1350, among crowded homes and smoking hearths, and then again in 1500, among silent walls and grass.",[CROWD,EMPTY],"wind",["1350","1500","silent"])),
(9,seg("Studies of animal bones suggest people at the site ate a lot of beef, especially in elite areas. Feeding a city on cattle needs enormous amounts of grazing land.",[CATTLE,SCHOL],"fire",["bones","beef","grazing"])),
(14,seg("Mining may also have shifted. As easily reached gold near the surface was worked out, new sources further north became more important.",[GOLDMINE,ZAMBEZI],"wind",["mining","surface","north"])),
(19,seg("Khami's walls are decorated with chequered and herringbone patterns, and some archaeologists consider its stonework even more decorative than Great Zimbabwe's.",[KHAMI,KHAMI],"fire",["chequered","herringbone","decorative"])),
(23,seg("Each theory alone is not enough. Cities survive droughts, lose trade, and suffer rival claims. It is the combination that tips them over.",[SCHOL,EMPTY],"fire",["alone","combination","tips"])),
(27,seg("Many Shona people today consider Great Zimbabwe a sacred place connected to their ancestors. The site's story is not finished. It is still part of living culture.",[HILL,COUNCIL],"fire",["Shona","ancestors","living"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(i if i<len(EP)-2 else len(EP)-2,sg)
R1=[
seg("Around 1450, thousands of people walked away from Great Zimbabwe.",[EMPTY,MIGR],"wind",["1450","thousands","walked"]),
seg("No invasion or fire is recorded. The great city simply emptied over time.",[EMPTY,ENCL],"wind",["invasion","emptied"]),
seg("Archaeologists suggest the land around it wore out from firewood cutting, grazing and farming.",[FOREST,CATTLE],"fire",["firewood","grazing"]),
seg("Gold trade routes also shifted north toward the Zambezi, bypassing the city.",[ZAMBEZI,TRADERS],"wind",["shifted","bypassing"]),
seg("Rival branches of the royal family founded new capitals elsewhere.",[COUNCIL,KHAMI],"fire",["rival","capitals"]),
seg("The civilisation did not end. It divided and moved.",[MIGR,KHAMI],"wind",["divided","moved"]),
seg("Some researchers also point to changes in rainfall, though that is debated.",[DROUGHT,SCHOL],"fire",["rainfall","debated"]),
seg("Full story in Season Two, Episode Eight. Can a city's success destroy it?",[CROWD,EMPTY],"fire",["success","destroy"]),
]
R2=[
seg("After Great Zimbabwe, a new stone city rose in the southwest with even more decorative walls.",[KHAMI,HILL],"wind",["stone","southwest","decorative"]),
seg("Khami became the capital of the Torwa state in the fifteenth century.",[KHAMI,KHAMI],"wind",["Khami","Torwa"]),
seg("Its terraced platforms carry chequered and herringbone stone patterns.",[KHAMI,KHAMI],"fire",["terraced","chequered"]),
seg("It continued Great Zimbabwe's traditions of stone-walled royal centres and gold trade.",[KHAMI,TRADERS],"wind",["traditions","gold"]),
seg("Today Khami is also a UNESCO World Heritage Site.",[KHAMI,ENCL],"fire",["UNESCO","Heritage"]),
seg("Few visitors know it exists.",[KHAMI,EMPTY],"wind",["few","visitors"]),
seg("It lies near the modern city of Bulawayo in Zimbabwe.",[KHAMI,MAP],"wind",["Bulawayo","Zimbabwe"]),
seg("Its builders were heirs to Great Zimbabwe's skills.",[KHAMI,HILL],"fire",["heirs","skills"]),
seg("Full story in Season Two, Episode Eight. Why is Khami so much less famous?",[KHAMI,HILL],"fire",["less","famous"]),
]
R3=[
seg("When Europeans saw Great Zimbabwe's empty ruins, they assumed its builders had vanished.",[EMPTY,SCHOL],"wind",["empty","vanished"]),
seg("In fact, the builders' descendants were living all around the site.",[CROWD,HILL],"fire",["descendants","around"]),
seg("The capital emptied around 1450, but people never forgot it.",[EMPTY,COUNCIL],"wind",["1450","forgot"]),
seg("It remained a sacred place in oral tradition and ceremony.",[HILL,COUNCIL],"fire",["sacred","ceremony"]),
seg("Colonial writers ignored that living memory because it did not fit their story.",[SCHOL,EMPTY],"fire",["ignored","story"]),
seg("Many Shona people still connect the site to their ancestors.",[HILL,CROWD],"wind",["Shona","ancestors"]),
seg("Some families continued to live at parts of the site for centuries.",[CROWD,EMPTY],"wind",["families","centuries"]),
seg("Full story in Season Two, Episode Eight. Whose memory counts as history?",[COUNCIL,HILL],"fire",["memory","history"]),
]
H=["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#HistoricalMystery","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Why Was Great Zimbabwe Abandoned? The Slow Fade of a Stone City | S02 EP08",
 "By around 1450, Great Zimbabwe was mostly empty. No invasion, no fire. Worn-out land, shifting gold routes and royal rivalry pulled its people away, and new capitals rose at Khami and in the Mutapa kingdom.\n\nThe Stone City • Season 2, Episode 8: Why Great Zimbabwe Was Abandoned.\nDocumented: archaeological evidence of decline; the rise of Khami and Mutapa. Debated: how much environmental damage and climate contributed.\n\nIf your city's success was slowly using up everything around it, would you notice in time?",H,
 "Khami, capital of the Torwa state, is also a UNESCO World Heritage Site. Episode 9: Nyatsimba Mutota founds the Mutapa kingdom."),
"R1":m(DATE,"R1","Great Zimbabwe Emptied Around 1450 With No Invasion. What Happened? | S02 EP08",
 "The theories behind Great Zimbabwe's slow abandonment.\nDocumented: archaeology of decline. Debated: the weight of each cause."+"\n\nCan a city's success destroy it?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#HistoricalMystery"],
 "Archaeologists see a gradual decline through the fifteenth century rather than a sudden collapse. Full story: S02 EP08."),
"R2":m(DATE,"R2","Khami: The Stone City That Rose After Great Zimbabwe Faded | S02 EP08",
 "The Torwa capital of Khami and its decorated terraces.\nDocumented: UNESCO-listed archaeological site."+"\n\nWhy is Khami so much less famous?",["#UntoldHistory","#AfricanHistory","#Khami","#GreatZimbabwe"],
 "Khami lies near the modern city of Bulawayo. Full story: S02 EP08."),
"R3":m(DATE,"R3","Great Zimbabwe's Builders Never Vanished. Colonial Writers Just Ignored Them | S02 EP08",
 "How living memory of Great Zimbabwe was dismissed by colonial writers.\nDocumented: oral traditions and archaeology."+"\n\nWhose memory counts as history?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#MythBusting"],
 "Great Zimbabwe remained a sacred place long after the court moved away. Full story: S02 EP08."),
}
write(D,TAG,"S02E08",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
