import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-17"; D="days/"+DATE; TAG="S04 • EP. 14"
CARAVAN="camel caravan crossing Sahara dunes at sunset, wide shot"
STARS="night sky full of stars over Sahara dunes with a camel caravan silhouette"
DHOW="Swahili dhow with a triangular sail on the Indian Ocean at sunrise"
JUNK="huge Chinese treasure ship with red sails off the East African coast, fifteenth century"
CAPE="stormy seas off the Cape of Good Hope with a Portuguese caravel, 1488"
SHORE="survivors walking along a wild South African coastline, distant figures, 1552"
ISLAND="remote volcanic island of St Helena rising from the Atlantic"
WELL="desert well with travellers drawing water by rope, Sahara"
AGADEZ="mud-brick minaret of Agadez rising over the town, Niger"
PILGRIM="pilgrim caravan with banners crossing the desert toward Mecca, sixteenth century"
NIGER="the Niger River flowing wide through the Sahel at sunset, aerial view"
FLEET="fleet of long wooden war canoes with paddlers on the Niger River, fifteenth century West Africa"
GUIDE="Tuareg guide in indigo veil reading the desert horizon"
MAP="old map of Africa with sea routes and caravan routes drawn, candlelight"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
KUSH="pyramids of Meroë in Sudan at sunrise"
AKSUM="ancient stone stelae of Aksum in Ethiopia"
BENIN="walls and earthworks of the old Benin kingdom at dawn, painterly"
KILWA="ruins of the Great Mosque of Kilwa Kisiwani by the sea"
EP=[
seg("Fourteen journeys. Deserts, oceans and rivers. Some travellers came home, and some never did. And in almost every story, survival came down to one decision made before the danger arrived.",[CARAVAN,DHOW],"wind",["fourteen","survival","one decision"]),
seg("Today, we find out what those decisions had in common.",[MAP,STARS],"fire",["decisions","common"]),
seg("This is the finale of Against the Odds. We will go back through the season and pull out the lessons that repeat, because they repeat for a reason.",[MAP,SCHOL],"fire",["finale","lessons","repeat"],"ACT ONE • TRUST THE PEOPLE WHO KNOW"),
seg("A quick note on sources. Across this season we used travellers' accounts, ships' records, royal chronicles and modern research. Where a story was legend or debated, like Cambyses' lost army, we said so.",[SCHOL,MAP],"wind",["sources","chronicles","debated"]),
seg("Lesson one: trust local knowledge. Ibn Battuta crossed the Sahara with a hired guide, and travellers depended on scouts sent ahead to the wells. Without them, the desert was a trap.",[GUIDE,CARAVAN],"wind",["local knowledge","guide","wells"]),
seg("The star navigators of the Sahara, and the pilots of the Indian Ocean, held knowledge built over generations. They read the sky, the wind and the sand the way we read a map.",[STARS,DHOW],"fire",["star navigators","pilots","generations"]),
seg("And when outsiders searched for the end of the Niger, they paid with their lives for a route that the river's own people already knew.",[NIGER,SCHOL],"wind",["outsiders","Niger","already knew"]),
seg("Even the great legend of the season, the Persian army said to have vanished in the sand, is a warning about the desert more than a documented event. People who did not know the land were the ones who disappeared from the record.",[CARAVAN,SCHOL],"wind",["legend","warning","record"]),
seg("The pattern is clear. The people who survived were usually the ones who listened to those who lived there.",[GUIDE,WELL],"fire",["pattern","survived","listened"]),
seg("Local knowledge was also shared knowledge. Guides taught apprentices, pilots taught younger sailors, and families passed down the location of wells. It was a library without books.",[GUIDE,STARS],"fire",["shared","apprentices","library"]),
seg("Lesson two: timing beats strength. Swahili and Arab sailors did not fight the monsoon. They waited for it, and let the season carry them across the ocean and home again.",[DHOW,MAP],"wind",["timing","monsoon","waited"],"ACT TWO • TIMING"),
seg("Songhai used the same idea on the Niger. When floods stopped armies on land, its canoe fleets moved. When the dry season came, its cavalry rode.",[FLEET,NIGER],"fire",["Songhai","floods","cavalry"]),
seg("Caravans did the same, crossing in the cooler months and moving between wells on careful schedules. The calendar was as important as the camel.",[CARAVAN,WELL],"wind",["cooler months","schedules","calendar"]),
seg("The lesson for anyone, in any age, is the same. Strength helps, but knowing when to move and when to wait often matters more.",[STARS,FLEET],"fire",["strength","move","wait"]),
seg("Lesson three: know when to turn back. In 1488, Bartolomeu Dias rounded the southern tip of Africa, but his exhausted crew pushed him to return. He listened, and the ships survived.",[CAPE,MAP],"fire",["turn back","Dias","survived"],"ACT THREE • HARD CHOICES"),
seg("Zheng He's great fleets reached East Africa and then went home. Within a few decades, the Ming court stopped the voyages. Exploration always carried a cost someone had to accept.",[JUNK,DHOW],"wind",["Zheng He","home","cost"]),
seg("The survivors of the São João in 1552 faced the hardest choice of the season: stay together and move slowly, or split up and risk the coast alone. The accounts show both choices carried terrible risks.",[SHORE,MAP],"fire",["São João","together","split"]),
seg("And Fernão Lopes, alone on St Helena, chose to stay on the island rather than return to a life he could not face. Survival is not always about going home.",[ISLAND,SCHOL],"wind",["Fernão Lopes","St Helena","going home"]),
seg("Each of these choices was made with incomplete information. That is what makes them so human. Nobody in these stories knew how their journey would end when they made their decision.",[SHORE,CAPE],"fire",["incomplete","human","decision"]),
seg("Lesson four: rules that share resources keep people alive. The water laws of the desert gave travellers a right to drink, even at wells that belonged to others.",[WELL,CARAVAN],"fire",["water laws","right","wells"],"ACT FOUR • SHARED RULES"),
seg("Agadez grew as a crossroads because traders could trust the protection and the customs there. Mai Idris Alooma's pilgrimage from Bornu linked his kingdom to the wider Islamic world.",[AGADEZ,PILGRIM],"wind",["Agadez","protection","Bornu"]),
seg("In the harshest places on Earth, hospitality was not a luxury. It was a survival system. A traveller you helped today might be the one who helped you next year.",[WELL,GUIDE],"fire",["hospitality","survival system","helped"]),
seg("Those rules were enforced by reputation. A clan that refused water to a stranger would be remembered for it, and might be refused in turn.",[GUIDE,WELL],"wind",["reputation","refused","remembered"]),
seg("So what did all fourteen stories have in common? Preparation, patience, humility and cooperation. None of them depended on luck alone, even when luck played its part.",[MAP,STARS],"wind",["preparation","patience","cooperation"]),
seg("And one more thing. Almost every survivor in this season depended on someone else: a guide, a pilot, a host at a well, or a crew who said enough.",[GUIDE,DHOW],"fire",["survivor","depended","someone else"]),
seg("That is why these stories are worth remembering. They are not just about heroes. They are about systems of knowledge that ordinary people built and passed on.",[SCHOL,CARAVAN],"wind",["remembering","knowledge","ordinary people"]),
seg("If this season taught us anything, it is that history is full of practical genius that never made it into the textbooks.",[MAP,STARS],"fire",["practical genius","textbooks"]),
seg("Next season, we go back to the heart of the series: the great kingdoms of Africa. Kush and its pyramids at Meroë. Aksum and its towering stelae. The walls of Benin. The coral city of Kilwa.",[KUSH,AKSUM],"fire",["Kush","Aksum","Kilwa"],"NEXT • SEASON 5"),
seg("Some of these kingdoms traded with Rome, India and China. Some built structures that still stand. And almost all of them are missing from the history most people were taught.",[BENIN,KILWA],"wind",["Rome","still stand","missing"]),
seg("We start with the kingdom that once ruled Egypt itself.",[KUSH,MAP],"fire",["ruled Egypt"]),
seg("Thank you for travelling with us through this season. Before you go, one question. Which decision from this season would you have made differently?",[CARAVAN,DHOW],"fire",["thank you","decision","differently"]),
]
R1=[
seg("Fourteen survival stories from African deserts, oceans and rivers.",[CARAVAN,DHOW],"wind",["fourteen","survival"]),
seg("Lesson one: trust the people who know the land.",[GUIDE,WELL],"fire",["trust","land"]),
seg("Desert guides, star navigators and ocean pilots kept travellers alive.",[STARS,DHOW],"wind",["guides","pilots"]),
seg("Outsiders who ignored them often paid the price.",[NIGER,SCHOL],"fire",["outsiders","price"]),
seg("The Niger's route was a mystery to Europe for centuries.",[NIGER,MAP],"wind",["Niger","mystery"]),
seg("The people living on it always knew.",[GUIDE,NIGER],"fire",["always knew"]),
seg("Knowledge built over generations was the real survival kit.",[SCHOL,STARS],"wind",["knowledge","survival kit"]),
seg("They read the stars, the wind and the sand.",[STARS,GUIDE],"wind",["stars","sand"]),
seg("Their knowledge was passed down by word of mouth.",[GUIDE,SCHOL],"fire",["passed down"]),
seg("Full story in the Season Four finale. Who would you trust with your life in the desert?",[GUIDE,CARAVAN],"fire",["trust","desert"]),
]
R2=[
seg("Monsoon sailors never fought the wind.",[DHOW,MAP],"wind",["monsoon","wind"]),
seg("They waited for it, then let it carry them across the Indian Ocean.",[DHOW,JUNK],"fire",["waited","Indian Ocean"]),
seg("Songhai's war canoes moved when floods stopped armies on land.",[FLEET,NIGER],"wind",["Songhai","floods"]),
seg("Caravans crossed the Sahara in the cooler months.",[CARAVAN,WELL],"fire",["caravans","cooler"]),
seg("Again and again, timing beat strength.",[STARS,DHOW],"wind",["timing","strength"]),
seg("The calendar mattered as much as the ship or the camel.",[CARAVAN,MAP],"fire",["calendar"]),
seg("Patience was a survival skill.",[DHOW,FLEET],"wind",["patience","skill"]),
seg("Strength helps, but timing often decides.",[FLEET,NIGER],"fire",["timing","decides"]),
seg("The wise traveller knew when to wait.",[CARAVAN,STARS],"wind",["wise","wait"]),
seg("Full story in the Season Four finale. Are you better at waiting, or acting?",[DHOW,STARS],"fire",["waiting","acting"]),
]
R3=[
seg("Next season: the great kingdoms of Africa.",[KUSH,MAP],"wind",["kingdoms"]),
seg("Kush, whose pharaohs once ruled Egypt.",[KUSH,SCHOL],"fire",["Kush","Egypt"]),
seg("Aksum, with stone stelae taller than most buildings of its age.",[AKSUM,MAP],"wind",["Aksum","stelae"]),
seg("Benin, with earthworks that by some estimates stretched for thousands of kilometres.",[BENIN,MAP],"fire",["Benin","earthworks"]),
seg("Kilwa, the coral city of the Swahili coast.",[KILWA,DHOW],"wind",["Kilwa","coral"]),
seg("Kingdoms that traded with Rome, India and China.",[AKSUM,KILWA],"fire",["Rome","China"]),
seg("Missing from the history most of us were taught.",[SCHOL,KUSH],"wind",["missing","taught"]),
seg("Their stories are written in stone, metal and coral.",[KILWA,AKSUM],"fire",["stone","coral"]),
seg("And some of their mysteries are still unsolved.",[KUSH,BENIN],"wind",["mysteries","unsolved"]),
seg("Season Five is coming. Which kingdom do you want us to explore first?",[KUSH,BENIN],"fire",["Season Five","first"]),
]
H=["#UntoldHistory","#AfricanHistory","#Survival","#HistoryDocumentary","#HistoricalMystery"]
meta={
"EP":m(DATE,"EP","What Survival Teaches: 14 African Journeys Through Desert, Ocean and River | S04 EP14",
 "The Season 4 finale. From Sahara caravans and monsoon sailors to the São João survivors, Dias at the Cape and Songhai's river fleets: four lessons that repeat across every journey.\n\nAgainst the Odds • Season 4, Episode 14 (finale).\nNext: Season 5, the great kingdoms of Africa.\n\nWhich decision from this season would you have made differently?",H,
 "Season 5 begins with Kush, the kingdom whose pharaohs ruled Egypt as the 25th Dynasty."),
"R1":m(DATE,"R1","The Desert Guides and Ocean Pilots Who Kept African Travellers Alive | S04 EP14",
 "Lesson one from Against the Odds: trust local knowledge.\nDocumented: travellers' accounts."+"\n\nWho would you trust with your life in the desert?",["#UntoldHistory","#AfricanHistory","#Sahara","#Survival"],
 "Ibn Battuta crossed the Sahara with a hired guide. Full story: S04 EP14."),
"R2":m(DATE,"R2","Monsoon Sailors and River Fleets: Why Timing Beat Strength in African History | S04 EP14",
 "Lesson two from Against the Odds: wait for the season that favours you.\nDocumented: trade and chronicle sources."+"\n\nAre you better at waiting, or acting?",["#UntoldHistory","#AfricanHistory","#IndianOcean","#Survival"],
 "Dhows sailed with the monsoon both ways. Full story: S04 EP14."),
"R3":m(DATE,"R3","Kush, Aksum, Benin and Kilwa: The African Kingdoms Coming in Season 5 | S04 EP14",
 "A first look at the next season of Untold History.\nDocumented: archaeology and written sources."+"\n\nWhich kingdom do you want us to explore first?",["#UntoldHistory","#AfricanHistory","#AncientAfrica","#Kush"],
 "Kush's pharaohs ruled Egypt as the 25th Dynasty. Season 5 starts next."),
}
write(D,TAG,"S04E14",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
