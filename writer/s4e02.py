import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-05"; D="days/"+DATE; TAG="S04 • EP. 02"
STARS="night sky full of stars over Sahara dunes, Milky Way, a lone camel silhouette"
POLARIS="night sky over the desert with the Pole Star low above the horizon and a guide pointing at it"
GUIDE="Tuareg guide in an indigo veil sitting by a fire at night looking up at the stars"
TUAREG="Tuareg men in indigo robes riding camels across the Sahara at dawn"
CARAVAN="camel caravan crossing Sahara dunes at night under stars, quiet"
DUNES="Sahara sand dunes shaped by the wind with long ripples, low sun"
WIND="wind blowing sand across ripples on a dune, close up"
SUNRISE="sunrise over the Sahara with long shadows of camels across the sand"
ASTROLABE="medieval brass astrolabe on a table with Arabic inscriptions, candlelight"
BOOKS="medieval Arabic manuscript of star names and constellations, candlelight"
TIMBUKTU="Timbuktu manuscript library with ancient manuscripts on shelves"
STONES="small cairn of stones marking a desert route in the Sahara, distant mountains"
PLANTS="sparse desert shrub and acacia tree in the Sahara, harsh sun"
SANDSAMPLE="hand letting sand run through fingers, close up, Sahara light"
CAMP="caravan camp in the Sahara at dusk, traders around a small fire, camels resting"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
SCIENTIST="modern researcher with GPS device interviewing a Tuareg elder in the desert, present day"
GPS="modern handheld GPS device on sand, desert background, present day"
EP=[
seg("In the Sahara at night, there are no roads, no signs and no lights. Yet for centuries, caravans crossed it in the dark and arrived exactly where they meant to. Their map was the sky.",[STARS,CARAVAN],"wind",["no roads","centuries","sky"]),
seg("How did desert guides navigate across a sea of sand, without compass or chart? And why do some of them still trust their knowledge over a GPS?",[GUIDE,GPS],"fire",["navigate","compass","GPS"]),
seg("Last episode, Ibn Battuta crossed the Sahara behind a half-blind guide who knew the way better than anyone. Today we try to understand what was in that guide's head.",[GUIDE,CARAVAN],"fire",["Ibn Battuta","guide","head"],"ACT ONE • WHY TRAVEL AT NIGHT"),
seg("First, why travel by night at all? Because the Sahara's daytime heat drains water from people and animals fast. Many caravans moved in the cool of night and early morning, and rested through the hottest hours.",[CARAVAN,CAMP],"wind",["night","heat","rested"]),
seg("But travelling at night removes the landmarks you can see by day. So the stars became the main guide.",[STARS,DUNES],"fire",["landmarks","stars","guide"]),
seg("A note on sources. Much of this knowledge was passed down orally, not written. We rely on traveller accounts, Arabic star texts, and modern studies with Tuareg and other Saharan guides.",[SCHOL,SCIENTIST],"wind",["orally","Arabic","Tuareg"]),
seg("The most important star in the northern sky is the Pole Star, Polaris. It sits almost exactly above the North Pole, so it stays fixed while other stars wheel around it. Face it, and you face north.",[POLARIS,STARS],"fire",["Pole Star","fixed","north"],"ACT TWO • THE SKY MAP"),
seg("In the Sahara, south of the Mediterranean, Polaris sits lower in the sky the further south you go. A skilled guide could judge roughly how far north or south he was by its height.",[POLARIS,GUIDE],"wind",["lower","further","height"]),
seg("There is a complication. Stars rise about four minutes earlier each night, so the sky shifts through the year. A guide had to know which stars to use in which season, a calendar written in light.",[STARS,GUIDE],"wind",["four minutes","season","calendar"]),
seg("Other stars rise and set at known points on the horizon. A guide would choose a star rising in the direction he wanted to travel, follow it, and then switch to the next star rising in the same place as the night went on.",[STARS,CARAVAN],"fire",["rise","follow","switch"]),
seg("This method, following a sequence of rising and setting stars, is sometimes called a star compass. It was used by navigators around the world, from the Sahara to the Pacific.",[STARS,ASTROLABE],"wind",["sequence","star compass","Pacific"]),
seg("In the southern Sahara, guides also watched southern stars, like Canopus, the second brightest star in the night sky, which rises low in the south and was famous among Arab travellers as Suhail.",[STARS,CARAVAN],"fire",["Canopus","Suhail","south"]),
seg("Saharan peoples had their own names for stars and constellations, often linked to camels, journeys and seasons. The Tuareg, for example, have names for groups of stars that guide travellers.",[TUAREG,STARS],"fire",["names","camels","Tuareg"]),
seg("Arab and Islamic astronomers also produced detailed star catalogues. Many star names used today, such as Aldebaran, Altair and Betelgeuse, come from Arabic.",[BOOKS,ASTROLABE],"wind",["catalogues","Aldebaran","Arabic"]),
seg("In libraries like those of Timbuktu, manuscripts on astronomy were copied and studied. Knowledge of the sky was both practical and scholarly.",[TIMBUKTU,BOOKS],"fire",["Timbuktu","astronomy","scholarly"]),
seg("But the stars were only half the system. By day, and when clouds or sandstorms hid the sky, guides read the land itself.",[SUNRISE,DUNES],"wind",["half","day","land"],"ACT THREE • READING THE LAND"),
seg("Guides also used fixed landmarks wherever they existed: a distinctive rock, a mountain on the horizon, an old well, or small piles of stones left by earlier travellers to mark the route.",[STONES,DUNES],"wind",["landmarks","rock","stones"]),
seg("Dunes are shaped by prevailing winds. Their slopes and ripples point in consistent directions over large areas. An experienced guide could use them like a compass.",[DUNES,WIND],"fire",["prevailing","ripples","compass"]),
seg("Sand colour, texture and the type of stones underfoot changed between regions. Guides were said to taste or smell sand to know where they were. Some accounts may be exaggerated, but the idea of reading the ground closely is real.",[SANDSAMPLE,STONES],"wind",["colour","taste","ground"]),
seg("Plants and animal tracks gave clues too. Certain shrubs grow only near underground water. Birds flying at dusk may head toward water.",[PLANTS,STARS],"fire",["shrubs","water","birds"]),
seg("And the sun itself, rising in the east and setting in the west, gave direction by day. Shadows at noon point north in the northern Sahara.",[SUNRISE,DUNES],"wind",["sun","shadows","noon"]),
seg("Modern researchers who have travelled with Saharan guides describe extraordinary accuracy. Guides can find small wells and camps across featureless terrain after days of travel.",[SCIENTIST,GUIDE],"fire",["researchers","accuracy","wells"],"ACT FOUR • KNOWLEDGE VERSUS INSTINCT"),
seg("Mistakes still happened. Even great guides could be confused by a sandstorm that erased tracks and reshaped small dunes overnight. Then they waited, rather than guess, until the sky cleared.",[DUNES,CAMP],"fire",["mistakes","erased","waited"]),
seg("Is it instinct? No. It is knowledge, built over a lifetime and passed down through generations. A guide began learning as a child, travelling with elders, memorising routes, stars, wells and landmarks.",[GUIDE,TUAREG],"wind",["instinct","knowledge","child"]),
seg("Today, many travellers use GPS. Yet some guides warn that GPS can fail, batteries can die, and devices cannot tell you which well is dry this season. Human knowledge still matters.",[GPS,GUIDE],"fire",["GPS","fail","dry"]),
seg("And there is a loss. As fewer young people take up caravan life, this knowledge is disappearing. Some researchers are working with elders to record it before it is gone.",[SCIENTIST,TUAREG],"wind",["fewer","disappearing","record"]),
seg("The Sahara's night sky remains one of the darkest and clearest on earth, far from city lights. Standing under it, you can still see exactly what the old guides saw.",[STARS,TUAREG],"wind",["darkest","clearest","saw"]),
seg("Next episode, a legend. Around 525 BCE, an entire Persian army is said to have marched into the Egyptian desert and vanished in a sandstorm. Did it happen?",[DUNES,STARS],"wind",["525","Persian","vanished"],"NEXT • THE LOST ARMY"),
seg("For now, one question. If your GPS died in the middle of the desert tonight, would you know which way to walk?",[STARS,GPS],"fire",["GPS","desert","walk"]),
]
H=["#UntoldHistory","#AfricanHistory","#Sahara","#Survival","#HistoryDocumentary"]
R1=[
seg("Saharan guides crossed hundreds of kilometres at night and arrived exactly on target.",[CARAVAN,STARS],"wind",["night","target"]),
seg("Their map was the sky.",[STARS,GUIDE],"fire",["map","sky"]),
seg("They followed a star rising in their direction, then switched to the next.",[STARS,CARAVAN],"wind",["rising","switched"]),
seg("The Pole Star showed north, and its height hinted at latitude.",[POLARIS,GUIDE],"fire",["Pole Star","latitude"]),
seg("By day, they read dune shapes, sand and sun.",[DUNES,SUNRISE],"wind",["dune","sun"]),
seg("This knowledge was learned from childhood and passed down for generations.",[GUIDE,TUAREG],"fire",["childhood","generations"]),
seg("No compass needed.",[STARS,DUNES],"wind",["compass"]),
seg("It took a lifetime to master.",[GUIDE,STARS],"wind",["lifetime","master"]),
seg("And whole caravans depended on it.",[CARAVAN,STARS],"fire",["caravans","depended"]),
seg("Full story in Season Four, Episode Two. Could you find north tonight without your phone?",[POLARIS,STARS],"fire",["north","phone"]),
]
R2=[
seg("Aldebaran, Altair and Betelgeuse are star names that come from Arabic.",[BOOKS,STARS],"wind",["Aldebaran","Arabic"]),
seg("Medieval Islamic astronomers built detailed star catalogues.",[ASTROLABE,BOOKS],"fire",["astronomers","catalogues"]),
seg("Their work spread into European astronomy.",[BOOKS,SCHOL],"wind",["spread","European"]),
seg("In Timbuktu, astronomy manuscripts were copied and studied.",[TIMBUKTU,BOOKS],"fire",["Timbuktu","manuscripts"]),
seg("Saharan travellers also had their own names for stars and constellations.",[TUAREG,STARS],"wind",["names","constellations"]),
seg("Many were linked to camels, seasons and journeys.",[CARAVAN,STARS],"fire",["camels","journeys"]),
seg("The night sky is full of African and Arabic history.",[STARS,TIMBUKTU],"wind",["night","history"]),
seg("Canopus, called Suhail in Arabic, guided travellers in the south.",[STARS,CARAVAN],"fire",["Canopus","Suhail"]),
seg("Its rising marked the end of summer heat.",[STARS,SUNRISE],"wind",["rising","summer"]),
seg("Full story in Season Four, Episode Two. Which star do you know by name?",[STARS,BOOKS],"fire",["star","name"]),
]
R3=[
seg("Some Saharan guides still trust their knowledge over a GPS.",[GUIDE,GPS],"wind",["trust","GPS"]),
seg("A GPS can point to a well, but cannot tell you if it is dry this season.",[GPS,PLANTS],"fire",["well","dry"]),
seg("Batteries die. Devices fail. Sandstorms come.",[GPS,DUNES],"wind",["batteries","sandstorms"]),
seg("Guides learn routes, stars and wells from childhood.",[GUIDE,TUAREG],"fire",["routes","childhood"]),
seg("Researchers describe them finding small wells after days across featureless land.",[SCIENTIST,PLANTS],"wind",["wells","featureless"]),
seg("But fewer young people now take up caravan life.",[TUAREG,CAMP],"fire",["fewer","caravan"]),
seg("This knowledge is disappearing.",[GUIDE,STARS],"wind",["disappearing"]),
seg("Some researchers are recording it with elders before it is gone.",[SCIENTIST,TUAREG],"fire",["recording","elders"]),
seg("Full story in Season Four, Episode Two. What knowledge are we losing to technology?",[GPS,GUIDE],"fire",["knowledge","technology"]),
]
meta={
"EP":m(DATE,"EP","How Sahara Caravan Guides Navigated by the Stars Without a Compass | S04 EP02",
 "Saharan guides crossed the desert at night using the Pole Star and sequences of rising stars, and by day read dunes, sand, plants and the sun. Their knowledge, learned from childhood, is now disappearing.\n\nAgainst the Odds • Season 4, Episode 2: Navigating by Stars in the Sahara.\nDocumented: traveller accounts, Arabic star texts, modern field studies. Debated: some stories of guides tasting sand.\n\nIf your GPS died in the desert tonight, would you know which way to walk?",H,
 "Many star names used today, like Aldebaran and Altair, come from Arabic. Episode 3: the lost army of Cambyses."),
"R1":m(DATE,"R1","How Sahara Guides Crossed the Desert at Night Using Only the Stars | S04 EP02",
 "The star compass of the Sahara.\nDocumented: traveller accounts and field studies."+"\n\nCould you find north tonight without your phone?",["#UntoldHistory","#Sahara","#Navigation","#Survival"],
 "Guides switched between rising stars through the night. Full story: S04 EP02."),
"R2":m(DATE,"R2","Aldebaran, Altair, Betelgeuse: The Arabic Origins of Famous Star Names | S04 EP02",
 "Islamic astronomy and the night sky.\nDocumented: medieval star catalogues."+"\n\nWhich star do you know by name?",["#UntoldHistory","#Astronomy","#IslamicGoldenAge","#Timbuktu"],
 "Astronomy manuscripts survive in Timbuktu's libraries. Full story: S04 EP02."),
"R3":m(DATE,"R3","Why Some Sahara Guides Still Trust Their Knowledge Over a GPS | S04 EP02",
 "Traditional navigation in the age of satellites.\nDocumented: modern field research."+"\n\nWhat knowledge are we losing to technology?",["#UntoldHistory","#Sahara","#Tuareg","#Survival"],
 "Researchers are recording this knowledge with elders. Full story: S04 EP02."),
}
write(D,TAG,"S04E02",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
