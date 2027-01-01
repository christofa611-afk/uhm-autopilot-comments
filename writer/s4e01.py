import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-04"; D="days/"+DATE; TAG="S04 • EP. 01"
CARAVAN="long camel caravan crossing golden Sahara dunes at sunrise, medieval traders in robes and turbans"
GUIDE="medieval Saharan caravan guide in an indigo veil studying the horizon, camel behind him"
DUNES="endless Sahara sand dunes with wind blowing sand off the crests, harsh light"
WELL="ancient stone-lined desert well in the Sahara with leather buckets and camels waiting"
SALTSLAB="large slabs of rock salt loaded on camels, close up, Sahara"
TAGHAZA="ruins of salt-block houses at Taghaza in the Sahara, bleak flat landscape"
TIMBUKTU="medieval Timbuktu with mud mosques and flat-roofed houses at the edge of the Sahara"
STARS="night sky full of stars over Sahara dunes with a sleeping caravan camp"
SANDSTORM="sandstorm sweeping across the Sahara, darkening the sky, camels kneeling, distant view"
SCOUT="lone rider on a camel racing ahead across the desert toward a distant oasis"
OASIS="palm oasis with a small pool in the Sahara, green against sand"
SKIN="goatskin water bags hanging from a camel saddle, close up"
CAMP="caravan camp in the Sahara at dusk, traders around a small fire, camels resting"
GRAVEL="flat gravel plain of the Sahara with no landmarks under a white sky"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="medieval Arabic map of North Africa and the Sahara routes, candlelight"
BATTUTA="fourteenth century Moroccan traveller in robes and turban riding with a caravan"
EP=[
seg("In the fourteenth century, a caravan of hundreds of camels could cross the Sahara for weeks without seeing a single tree. Its survival depended on one man. If he made one wrong turn, everyone could die of thirst.",[CARAVAN,GUIDE],"wind",["hundreds","one man","thirst"]),
seg("That man was the guide, the khabir. This season is about survival against impossible odds, and it begins with the decision to trust him.",[GUIDE,DUNES],"fire",["khabir","survival","trust"]),
seg("Welcome to Season Four, Against the Odds. Instead of empires and treaties, we follow people in the most dangerous places on earth, and the choices that kept them alive.",[DUNES,STARS],"fire",["Season Four","dangerous","choices"],"SEASON 4 • AGAINST THE ODDS"),
seg("Our story starts on the great salt road between Taghaza, in the middle of the Sahara, and Timbuktu, on the Niger River. We met this road in Season One. Now we ride it.",[TAGHAZA,TIMBUKTU],"wind",["Taghaza","Timbuktu","ride"],"ACT ONE • THE ROAD"),
seg("Our best witness is Ibn Battuta, the Moroccan traveller who crossed this route in 1352. He left a detailed account of the journey, its dangers and its rules.",[BATTUTA,MAP],"fire",["Ibn Battuta","1352","rules"]),
seg("Taghaza itself was a strange, harsh place. Ibn Battuta wrote that its houses and mosque were built of salt blocks, roofed with camel skins, and that nothing grew there. Food had to be brought in from far away.",[TAGHAZA,SALTSLAB],"fire",["salt blocks","camel skins","nothing"]),
seg("Salt was the reason for the journey. In the Sahel and the forests to the south, salt was scarce and essential. Slabs of salt from Taghaza could be worth their weight in gold further south, or close to it.",[SALTSLAB,TIMBUKTU],"wind",["salt","scarce","gold"]),
seg("The crossing from Sijilmasa in Morocco to the Sahel took around two months. Between Taghaza and the Sahel lay hundreds of kilometres with only a few wells.",[CARAVAN,WELL],"fire",["Sijilmasa","two months","wells"]),
seg("A caravan could include hundreds or even thousands of camels, carrying salt, cloth, copper, books and travellers. It was a moving town, with merchants, scholars, servants and pilgrims.",[CARAVAN,CAMP],"wind",["thousands","moving","scholars"]),
seg("Camels can go many days without drinking. People cannot. Each traveller carried water in goatskin bags, which leaked and evaporated in the heat.",[SKIN,CARAVAN],"wind",["camels","goatskin","evaporated"]),
seg("So everything depended on reaching the next well on time. And the wells could be hard to find, covered by sand, or dry.",[WELL,DUNES],"fire",["next well","covered","dry"],"ACT TWO • THE GUIDE"),
seg("The guide was usually a man of the desert, often from the Massufa, a Berber group who knew these routes intimately. Ibn Battuta says his caravan's guide was blind in one eye and sick in the other, and yet he knew the way better than anyone.",[GUIDE,SCHOL],"wind",["Massufa","blind","knew"]),
seg("Imagine following him across a plain of gravel with no landmarks, under a white sky, for days. To you, every direction looks the same. To him, the land is full of signs.",[GRAVEL,GUIDE],"wind",["gravel","landmarks","signs"]),
seg("How? The guide read the land: the shape of dunes, the colour of sand, stones, plants, even the smell of the soil. He watched the stars at night and the sun by day.",[GUIDE,STARS],"fire",["dunes","stars","sun"]),
seg("Ibn Battuta describes something else. Before the last dry stretch, the caravan hired a messenger called a takshif. He rode ahead alone to the next town to arrange for water to be sent out to meet the caravan.",[SCOUT,OASIS],"wind",["takshif","alone","water"]),
seg("Think about that decision. The whole caravan's lives depended on one man, riding alone across the desert, arriving in time. If he got lost or died, no water would come.",[SCOUT,DUNES],"fire",["decision","alone","time"]),
seg("Ibn Battuta writes that sometimes the takshif did die in the desert, and the people of the town knew nothing of the caravan, so many of its travellers perished.",[DUNES,CAMP],"wind",["died","knew","perished"]),
seg("The caravan also had to deal with people. Some desert groups demanded payment for safe passage, and caravans relied on agreements with them for protection. Knowing who to pay, and how much, was its own survival skill.",[CAMP,GUIDE],"fire",["payment","protection","skill"]),
seg("And there were other dangers. Sandstorms could blind travellers and bury tracks. Stragglers who wandered from the caravan could vanish.",[SANDSTORM,DUNES],"fire",["sandstorms","bury","vanish"],"ACT THREE • THE DANGERS"),
seg("Ibn Battuta tells of a man in his caravan who fell behind and was never seen again. He wrote it plainly, as a fact of life on the route.",[CARAVAN,GRAVEL],"wind",["fell","never","plainly"]),
seg("Mirages were another threat. Shimmering heat could look like water on the horizon, drawing thirsty people off course.",[GRAVEL,DUNES],"fire",["mirages","water","course"]),
seg("Water was rationed carefully. Travellers drank little, covered their faces against the wind, and rode through the cool hours so that sweat would not drain their bodies of the water they carried.",[SKIN,CAMP],"wind",["rationed","cool hours","sweat"]),
seg("The caravan's rules were strict. Stay together. Travel in the cool of morning and evening. Rest in the heat of the day. Obey the guide.",[CAMP,CARAVAN],"wind",["rules","together","obey"]),
seg("So what was the wrong turn? It was not one famous disaster. It was every choice that broke those rules: walking alone, ignoring the guide, rushing ahead, running out of water. The desert punished small mistakes.",[GRAVEL,GUIDE],"fire",["wrong turn","rules","mistakes"],"ACT FOUR • THE LESSON"),
seg("Ibn Battuta survived. He reached Walata, then travelled on to the Mali Empire, as we saw in Season One. His account is one of our best windows into how ordinary caravans lived and died on this road.",[BATTUTA,TIMBUKTU],"fire",["Walata","Mali","window"]),
seg("And it rewarded trust and knowledge. For a thousand years, caravans crossed the Sahara successfully, because guides carried a map that was never written down: a lifetime of memory.",[CARAVAN,STARS],"wind",["trust","thousand","memory"]),
seg("Some of those routes are still travelled by salt caravans today, guided by the same kind of knowledge.",[CARAVAN,SALTSLAB],"fire",["routes","today","knowledge"]),
seg("Next episode, we look at that unwritten map: how Saharan guides navigated by the stars, and what modern science has learned about their methods.",[STARS,GUIDE],"wind",["unwritten","stars","science"],"NEXT • NAVIGATING BY STARS"),
seg("For now, one question. If your life depended on a stranger who could barely see, would you trust him, or trust yourself?",[GUIDE,DUNES],"fire",["life","stranger","trust"]),
]
H=["#UntoldHistory","#AfricanHistory","#Sahara","#Survival","#HistoryDocumentary"]
R1=[
seg("In 1352, a Sahara caravan put its life in the hands of a guide who was blind in one eye.",[GUIDE,CARAVAN],"wind",["1352","blind"]),
seg("Ibn Battuta wrote that the guide knew the desert better than anyone.",[BATTUTA,GUIDE],"fire",["Ibn Battuta","knew"]),
seg("He read the shape of dunes, the colour of sand and the stars.",[DUNES,STARS],"wind",["dunes","stars"]),
seg("Missing one well could mean death for the whole caravan.",[WELL,DUNES],"fire",["well","caravan"]),
seg("Desert guides carried a map that was never written down.",[GUIDE,MAP],"wind",["map","written"]),
seg("It was a lifetime of memory.",[GUIDE,STARS],"fire",["lifetime","memory"]),
seg("And whole caravans trusted it with their lives.",[CARAVAN,GUIDE],"wind",["trusted","lives"]),
seg("Full story in Season Four, Episode One. Would you trust him?",[GUIDE,DUNES],"fire",["trust"]),
]
R2=[
seg("Before the last dry stretch of the Sahara, one man rode ahead alone.",[SCOUT,DUNES],"wind",["dry","alone"]),
seg("He was called the takshif, a messenger sent to the next town.",[SCOUT,OASIS],"fire",["takshif","messenger"]),
seg("His job was to arrange water to be sent out to meet the caravan.",[OASIS,SKIN],"wind",["water","caravan"]),
seg("If he got lost or died, no water would come.",[DUNES,SCOUT],"fire",["lost","water"]),
seg("Ibn Battuta wrote that sometimes that is exactly what happened.",[BATTUTA,SCHOL],"wind",["Ibn Battuta","happened"]),
seg("And then many of the caravan perished.",[CAMP,DUNES],"fire",["perished"]),
seg("One rider carried hundreds of lives.",[SCOUT,CARAVAN],"wind",["rider","hundreds"]),
seg("Full story in Season Four, Episode One. Would you volunteer for that ride?",[SCOUT,DUNES],"fire",["volunteer","ride"]),
]
R3=[
seg("Salt from the middle of the Sahara could be worth close to its weight in gold.",[SALTSLAB,TIMBUKTU],"wind",["salt","gold"]),
seg("At Taghaza, people even built houses from blocks of salt.",[TAGHAZA,SALTSLAB],"fire",["Taghaza","houses"]),
seg("Caravans carried the slabs south to Timbuktu.",[CARAVAN,TIMBUKTU],"wind",["slabs","Timbuktu"]),
seg("In the Sahel and the forests further south, salt was scarce and essential.",[TIMBUKTU,SALTSLAB],"fire",["scarce","essential"]),
seg("Without it, people and animals cannot survive.",[CAMP,SCHOL],"wind",["survive"]),
seg("Salt slabs are still carried across parts of the Sahara today.",[SALTSLAB,CARAVAN],"fire",["still","today"]),
seg("One mineral built an entire trade network.",[MAP,CARAVAN],"wind",["mineral","network"]),
seg("Full story in Season Four, Episode One. What would you cross a desert for?",[DUNES,SALTSLAB],"fire",["cross","desert"]),
]
meta={
"EP":m(DATE,"EP","Ibn Battuta's Sahara Crossing: The Caravan That Trusted a Half-Blind Guide | S04 EP01",
 "In 1352 Ibn Battuta crossed the Sahara on the salt road to the Sahel. A guide who was blind in one eye led the caravan, a lone messenger rode ahead to arrange water, and one wrong choice could mean death for hundreds.\n\nAgainst the Odds • Season 4, Episode 1: The Salt Caravan's Wrong Turn.\nDocumented: Ibn Battuta's travel account (Rihla).\n\nIf your life depended on a stranger who could barely see, would you trust him, or yourself?",H,
 "Ibn Battuta's guide came from the Massufa, desert specialists of the salt road. Episode 2: navigating by the stars."),
"R1":m(DATE,"R1","The Half-Blind Guide Who Led Ibn Battuta Across the Sahara in 1352 | S04 EP01",
 "Desert knowledge that was never written down.\nDocumented: Ibn Battuta's Rihla."+"\n\nWould you trust him?",["#UntoldHistory","#Sahara","#IbnBattuta","#Survival"],
 "Guides read dunes, sand colour, plants and stars. Full story: S04 EP01."),
"R2":m(DATE,"R2","The Takshif: The Lone Rider Whose Journey Decided a Sahara Caravan's Fate | S04 EP01",
 "The messenger who rode ahead to bring water.\nDocumented: Ibn Battuta's Rihla."+"\n\nWould you volunteer for that ride?",["#UntoldHistory","#Sahara","#IbnBattuta","#Survival"],
 "Ibn Battuta records that some messengers never arrived. Full story: S04 EP01."),
"R3":m(DATE,"R3","Taghaza Salt: Why Sahara Salt Was Worth Nearly Its Weight in Gold | S04 EP01",
 "The salt road between Taghaza and Timbuktu.\nDocumented: medieval Arabic accounts."+"\n\nWhat would you cross a desert for?",["#UntoldHistory","#AfricanHistory","#Sahara","#Timbuktu"],
 "At Taghaza even houses were built from salt. Full story: S04 EP01."),
}
write(D,TAG,"S04E01",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
