import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-16"; D="days/"+DATE; TAG="S04 • EP. 13"
NIGER="the Niger River in flood season under dark rain clouds, aerial view"
FLEET="fleet of long wooden war canoes with paddlers on the Niger River, fifteenth century West Africa"
SORKO="Sorko boatmen paddling a long canoe on the Niger at dawn, West Africa"
SONNI="West African king in robes and turban on horseback by the Niger, fifteenth century, painterly"
GAO="medieval city of Gao on the Niger with mud-brick buildings, West Africa"
TIMBUKTU="Timbuktu by the Niger with mud mosques, Mali"
DJENNE="the Great Mosque of Djenné surrounded by floodwater, Mali"
CAVALRY="West African cavalry riders on horses crossing dry savanna, distant view"
RAIN="heavy rain falling on the Sahel savanna, flooded fields"
DRY="dry season Sahel landscape with low river and sandbanks"
CHRON="old Arabic manuscript chronicle open on a wooden desk, Timbuktu, lamplight"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
ASKIA="West African emperor in white robes seated in a mud-brick palace court, fifteenth century"
TONDIBI="Moroccan army with banners marching across the Sahel, 1591, distant view"
DENDI="small canoes hiding among reeds and islands on the Niger River"
MAP="old map of the Niger bend showing Gao, Timbuktu and Djenné, candlelight"
EP=[
seg("Some armies wait for good weather. One African empire waited for the floods. When the rains came and other armies were stuck in the mud, Songhai's war canoes moved.",[RAIN,FLEET],"wind",["rains","mud","war canoes"]),
seg("And it helped turn a small kingdom on the Niger into one of the largest empires in African history.",[GAO,MAP],"fire",["small kingdom","largest","empires"]),
seg("Last episode, we followed outsiders searching for the end of the Niger. This episode is about the people who controlled that river, and how they used its seasons as a strategy.",[NIGER,SORKO],"fire",["controlled","seasons","strategy"],"ACT ONE • THE RIVER KINGDOM"),
seg("Our main sources are two chronicles written in Timbuktu in the seventeenth century, the Tarikh al-Sudan and the Tarikh al-Fattash. Their authors had strong opinions, so we will label what is debated.",[CHRON,SCHOL],"wind",["Tarikh al-Sudan","Tarikh al-Fattash","debated"]),
seg("Songhai began around the city of Gao, on the great bend of the Niger. For a time in the fourteenth century, it paid tribute to the Mali Empire, the realm of Mansa Musa.",[GAO,MAP],"fire",["Gao","bend","Mali Empire"]),
seg("As Mali weakened in the fifteenth century, Songhai's rulers saw an opening. The man who seized it was Sonni Ali, who came to power around 1464.",[SONNI,GAO],"wind",["Mali weakened","Sonni Ali","1464"]),
seg("Sonni Ali had two weapons. One was a fast cavalry that could strike across the dry savanna. The other was a fleet of river canoes, crewed by expert boatmen.",[CAVALRY,FLEET],"fire",["cavalry","fleet","boatmen"]),
seg("Many of those boatmen were Sorko, a fishing people of the Niger who knew every channel, sandbank and current. In the dry season, they knew which passages stayed open.",[SORKO,DRY],"wind",["Sorko","channel","dry season"],"ACT TWO • THE SEASONS"),
seg("The Sorko were not just paddlers. They built the canoes, fished to feed the crews, and carried messages and goods along hundreds of kilometres of river.",[SORKO,FLEET],"fire",["built","fished","messages"]),
seg("Here is the key to the strategy. The Niger rises and falls with the seasons. During the rains and the months that follow, the river spreads across wide floodplains.",[NIGER,RAIN],"fire",["rises","falls","floodplains"]),
seg("For an army on foot or horseback, the flood is a problem. Paths disappear under water, fields turn to mud, and horses struggle. Campaigns often stopped.",[RAIN,CAVALRY],"wind",["army","mud","stopped"]),
seg("For a fleet, the flood is an advantage. Canoes can reach towns that are hard to approach on land, move soldiers and supplies quickly, and control the crossings.",[FLEET,NIGER],"fire",["advantage","supplies","crossings"]),
seg("In the dry season, the cavalry could ride. In the wet season, the fleet could sail. Used together, they gave Songhai a way to keep the initiative almost all year.",[CAVALRY,FLEET],"wind",["dry","wet","all year"]),
seg("The chronicles describe Sonni Ali as constantly on campaign, rarely staying in his capital. Speed and surprise became his reputation.",[SONNI,CAVALRY],"fire",["campaign","speed","surprise"]),
seg("In 1468, he took Timbuktu, which had been under Tuareg control. The city's scholars disliked him deeply, and the Timbuktu chronicles remember him as a harsh ruler who treated them with suspicion.",[TIMBUKTU,CHRON],"wind",["1468","Timbuktu","scholars"],"ACT THREE • THE SIEGE"),
seg("That is an important warning about sources. The men who wrote Sonni Ali's history were from the community he clashed with. Their portrait may be fair in places and unfair in others.",[CHRON,SCHOL],"fire",["warning","sources","portrait"]),
seg("Then came Djenné, a rich trading city surrounded by water for much of the year. In the flood season, it was almost an island.",[DJENNE,NIGER],"wind",["Djenné","water","island"]),
seg("Tradition says the siege of Djenné lasted seven years, seven months and seven days. Historians treat that number as a storyteller's formula, not a measured fact. But the siege was clearly long.",[DJENNE,CHRON],"fire",["seven years","formula","long"]),
seg("A city protected by floodwater could only be pressed by a power that controlled the river. That was the patience strategy: keep the pressure on through every season until the other side negotiates.",[FLEET,DJENNE],"wind",["floodwater","patience","negotiates"]),
seg("The chronicles say Djenné finally came to terms around 1473, and its ruler was treated with respect. The trading city joined the empire and kept its importance.",[DJENNE,GAO],"fire",["terms","respect","trading city"]),
seg("The Tarikh al-Sudan even claims Sonni Ali began digging a canal to carry his fleet toward Walata, far from the river. Whether that project was real or exaggerated is debated.",[CHRON,DRY],"wind",["canal","Walata","debated"]),
seg("For the people of these towns, the choice was hard: resist a power that could reach them by water in every season, or negotiate early and keep their trade.",[DJENNE,TIMBUKTU],"fire",["resist","negotiate","trade"]),
seg("Sonni Ali died in 1492, reportedly drowning while crossing a river on his way home from a campaign. A river king, ended by a river.",[NIGER,SONNI],"fire",["1492","drowning","river king"],"ACT FOUR • THE LIMITS"),
seg("His successor, Askia Muhammad, took power in 1493. He built on the empire's river and land power, made the pilgrimage to Mecca, and won the favour of the scholars.",[ASKIA,TIMBUKTU],"wind",["Askia Muhammad","1493","scholars"]),
seg("Under the Askias, Songhai stretched for well over a thousand kilometres along the Niger and into the Sahel. River transport carried grain, salt, gold and officials across the realm.",[FLEET,MAP],"fire",["Askias","thousand","grain"]),
seg("But a strategy built for one kind of enemy can fail against another. In 1591, a Moroccan army crossed the Sahara with firearms and met Songhai at Tondibi, near Gao.",[TONDIBI,CAVALRY],"wind",["Morocco","firearms","Tondibi"]),
seg("Songhai lost the battle, and the cities of the Niger bend fell. Yet the river still mattered. Songhai leaders withdrew downriver to the Dendi region and kept resisting for years, using islands, channels and canoes.",[DENDI,FLEET],"fire",["Dendi","resisting","canoes"]),
seg("The Moroccan occupiers held the big cities, but they never fully controlled the river or the countryside. The water that built Songhai also protected what remained of it.",[DENDI,NIGER],"wind",["occupiers","countryside","protected"]),
seg("The survival lesson of Songhai is about timing. Sometimes the strongest move is to wait for the season that favours you, and to know your ground better than your rival does.",[SORKO,NIGER],"fire",["timing","wait","know your ground"]),
seg("Next episode is our finale. We bring together every caravan, ship and river of this season and ask what all these survivors had in common.",[MAP,FLEET],"wind",["finale","caravan","survivors"],"NEXT • FINALE"),
seg("For now, one question. Is patience a weapon, or just a delay?",[FLEET,RAIN],"fire",["patience","weapon","delay"]),
]
R1=[
seg("When the rains came, most West African armies stopped.",[RAIN,CAVALRY],"wind",["rains","stopped"]),
seg("Paths flooded. Fields turned to mud. Horses struggled.",[RAIN,DRY],"fire",["flooded","mud"]),
seg("But the Songhai Empire had a fleet of war canoes on the Niger.",[FLEET,NIGER],"wind",["Songhai","fleet"]),
seg("Its boatmen knew every channel and sandbank.",[SORKO,NIGER],"fire",["boatmen","channel"]),
seg("In the dry season, the cavalry rode. In the wet season, the fleet sailed.",[CAVALRY,FLEET],"wind",["cavalry","fleet"]),
seg("Together, they kept the initiative almost all year.",[FLEET,MAP],"fire",["together","all year"]),
seg("It helped build one of the largest empires in African history.",[GAO,MAP],"wind",["largest","empires"]),
seg("Songhai turned the calendar into a weapon.",[RAIN,FLEET],"wind",["calendar","weapon"]),
seg("Full story in Season Four, Episode Thirteen. What would you do with an enemy who fights in every season?",[FLEET,RAIN],"fire",["every season"]),
]
R2=[
seg("Djenné was a rich trading city surrounded by floodwater for much of the year.",[DJENNE,NIGER],"wind",["Djenné","floodwater"]),
seg("Songhai's ruler Sonni Ali wanted it.",[SONNI,GAO],"fire",["Sonni Ali","wanted"]),
seg("Tradition says the siege lasted seven years, seven months and seven days.",[DJENNE,CHRON],"wind",["seven years"]),
seg("Historians treat that number as a storyteller's formula.",[SCHOL,CHRON],"fire",["formula"]),
seg("But it was clearly long, and the river fleet made it possible.",[FLEET,DJENNE],"wind",["long","fleet"]),
seg("Around 1473, the city came to terms and joined the empire.",[DJENNE,GAO],"fire",["1473","terms"]),
seg("Patience won where force could not.",[FLEET,NIGER],"wind",["patience","force"]),
seg("A city on water needed an enemy on water.",[DJENNE,FLEET],"fire",["water","enemy"]),
seg("Full story in Season Four, Episode Thirteen. Could you hold out for seven years?",[DJENNE,RAIN],"fire",["seven years"]),
]
R3=[
seg("In 1591, a Moroccan army with firearms defeated Songhai at Tondibi.",[TONDIBI,CAVALRY],"wind",["1591","Tondibi"]),
seg("The great cities of the Niger bend fell.",[TIMBUKTU,GAO],"fire",["cities","fell"]),
seg("But Songhai did not simply vanish.",[DENDI,NIGER],"wind",["vanish"]),
seg("Its leaders withdrew downriver to the Dendi region.",[DENDI,FLEET],"fire",["Dendi","downriver"]),
seg("They used islands, channels and canoes to keep resisting for years.",[DENDI,SORKO],"wind",["islands","resisting"]),
seg("The occupiers held the cities, but never fully held the river.",[NIGER,TONDIBI],"fire",["cities","river"]),
seg("The water that built the empire also protected what remained.",[NIGER,DENDI],"wind",["water","protected"]),
seg("Some resistance lasted for decades.",[DENDI,SORKO],"fire",["resistance","decades"]),
seg("Full story in Season Four, Episode Thirteen. Can a river protect a people better than walls?",[DENDI,NIGER],"fire",["river","walls"]),
]
H=["#UntoldHistory","#AfricanHistory","#SonghaiEmpire","#NigerRiver","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Songhai's River Fleets: How an Empire Used the Rainy Season as a Strategy | S04 EP13",
 "When floods stopped armies on land, Songhai's war canoes moved. Sonni Ali combined cavalry and a river fleet to build one of Africa's largest empires, besieged island-like Djenné, and his successors resisted Morocco from the river after 1591.\n\nAgainst the Odds • Season 4, Episode 13: Surviving the Rainy Season Wars.\nDocumented: Tarikh al-Sudan, Tarikh al-Fattash.\nDebated: the seven-year siege figure; the Walata canal.\n\nIs patience a weapon, or just a delay?",H,
 "Many of Songhai's boatmen were Sorko, a fishing people of the Niger. Next: the Season 4 finale, What Survival Teaches."),
"R1":m(DATE,"R1","Songhai's War Canoes: The African Empire That Fought Through the Rainy Season | S04 EP13",
 "Cavalry in the dry season, a river fleet in the wet season.\nDocumented: the Timbuktu chronicles."+"\n\nWhat would you do with an enemy who fights in every season?",["#UntoldHistory","#AfricanHistory","#SonghaiEmpire","#MilitaryHistory"],
 "Songhai began around Gao on the Niger bend. Full story: S04 EP13."),
"R2":m(DATE,"R2","The Siege of Djenné: Did It Really Last Seven Years and Seven Months? | S04 EP13",
 "A city protected by floodwater, and a ruler who controlled the river.\nDebated: the length of the siege."+"\n\nCould you hold out for seven years?",["#UntoldHistory","#AfricanHistory","#Djenne","#SonghaiEmpire"],
 "The chronicles say Djenné came to terms around 1473. Full story: S04 EP13."),
"R3":m(DATE,"R3","After Tondibi 1591: How Songhai Kept Resisting From the Niger River | S04 EP13",
 "An empire defeated in battle, but not on the water.\nDocumented: the Timbuktu chronicles."+"\n\nCan a river protect a people better than walls?",["#UntoldHistory","#AfricanHistory","#SonghaiEmpire","#NigerRiver"],
 "Songhai leaders withdrew to Dendi after 1591. Full story: S04 EP13."),
}
write(D,TAG,"S04E13",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
