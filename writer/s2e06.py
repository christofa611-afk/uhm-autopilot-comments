import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-12"; D="days/"+DATE; TAG="S02 • EP. 06"
KILWA="medieval Swahili city of white coral stone buildings on an island, dhows in a turquoise harbour, golden hour"
MOSQUE="Great Mosque of Kilwa with many coral stone domes and arches, sunlight through columns"
HUSUNI="ruins of a vast coral stone palace on a cliff above the Indian Ocean, Husuni Kubwa, Kilwa"
COINS="small medieval copper coins with Arabic inscriptions on sand, close up"
DHOW="Swahili dhow ship with a triangular sail on the Indian Ocean, medieval era, turquoise sea"
SULTAN="medieval Swahili sultan in white robes and a turban on a carved chair, attendants, coral palace"
GOLD="small gold beads and gold wire ornaments on a cloth, close up, warm light"
SOFALA="medieval East African trading port with thatched warehouses and dhows on a beach"
IBN="medieval Moroccan traveller in a turban and travelling robes arriving at an island city by boat"
MARKET="busy medieval Swahili market with cloth, beads, ivory and porcelain, coral stone buildings"
PORC="Chinese blue and white porcelain bowls set into a coral stone wall, decoration, close up"
CHRON="old Arabic manuscript chronicle on a wooden stand, candlelight"
PORT="Portuguese warships with cannons approaching an East African island city, 1505, dramatic sky"
AUS="remote sandy beach on a northern Australian island with turquoise water, empty"
MONSOON="monsoon storm clouds over the Indian Ocean with a dhow sailing, dramatic"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="old map of the Indian Ocean showing Africa, Arabia, India and China, candlelight"
RUINS="overgrown coral stone ruins with arches and baobab trees on an island, Tanzania"
EP=[
seg("A copper coin minted in an East African city around eight hundred years ago was found on a beach in northern Australia. How did it get there?",[COINS,AUS],"wind",["copper","coin","Australia"]),
seg("The coin came from Kilwa, an island city of coral stone whose sultans grew rich by controlling the gold of Great Zimbabwe.",[KILWA,GOLD],"wind",["Kilwa","sultans","Zimbabwe"]),
seg("Last episode, we followed the soapstone birds of Great Zimbabwe on their long road home. Today, we follow its gold to the sea.",[GOLD,DHOW],"fire",["birds","gold","sea"],"ACT ONE • THE ISLAND"),
seg("Kilwa Kisiwani is a small island off the coast of today's Tanzania. In the twelve and thirteen hundreds, it became one of the richest cities on the Swahili coast.",[KILWA,MAP],"wind",["Kilwa","Tanzania","richest"]),
seg("The Swahili coast was a string of trading towns stretching more than two thousand kilometres, from Somalia to Mozambique. Their people were African, their language Bantu, their faith largely Islam, and their outlook global.",[MAP,DHOW],"fire",["Swahili","African","global"]),
seg("Swahili merchants connected the African interior to Arabia, Persia, India and China. Their ships rode the monsoon winds, which blow one way for half the year and the other way for the rest.",[MONSOON,DHOW],"wind",["merchants","monsoon","winds"]),
seg("Kilwa's secret was location. It controlled Sofala, a port far to the south, where gold from the Zimbabwe plateau reached the coast.",[SOFALA,GOLD],"wind",["location","Sofala","gold"],"ACT TWO • THE GOLD"),
seg("Ships sailing south from Arabia could not easily reach Sofala in one monsoon season. Kilwa sat at the furthest point they could reach and return. So the gold came to Kilwa, and Kilwa took its share.",[DHOW,KILWA],"fire",["monsoon","furthest","share"]),
seg("Gold flowed in. Taxes flowed in. And Kilwa's sultans built on a scale the coast had never seen.",[GOLD,SULTAN],"wind",["gold","taxes","scale"]),
seg("The Great Mosque of Kilwa, built and expanded over centuries, had rows of coral stone columns supporting a roof of domes and vaults. It was the largest mosque on the coast.",[MOSQUE,KILWA],"wind",["Great","Mosque","largest"]),
seg("And on a cliff above the sea, Sultan al-Hasan ibn Sulaiman built Husuni Kubwa in the thirteen hundreds, a palace with courtyards, a pool, and more than a hundred rooms.",[HUSUNI,SULTAN],"wind",["Husuni","Kubwa","rooms"]),
seg("Chinese porcelain bowls were set into walls and ceilings as decoration. Imagine having enough imported porcelain to build it into your house.",[PORC,HUSUNI],"fire",["porcelain","walls","imported"]),
seg("Kilwa also minted its own copper coins, inscribed in Arabic with the names of its sultans. Few African states minted coins at this time. Kilwa did.",[COINS,SULTAN],"fire",["minted","Arabic","sultans"]),
seg("In 1331, Ibn Battuta visited Kilwa, years before his journey to Mali. He called it one of the most beautiful and well-built cities in the world.",[IBN,KILWA],"fire",["1331","Ibn","beautiful"],"DOCUMENTED SOURCE: IBN BATTUTA"),
seg("He described its sultan as famous for generosity, and told how the sultan gave away even the clothes he was wearing to a poor man who asked.",[SULTAN,MARKET],"fire",["generosity","clothes","poor"]),
seg("Coming from Ibn Battuta, who later complained about Mali's welcome gift, that is high praise indeed.",[IBN,SULTAN],"wind",["praise","Mali","gift"]),
seg("Now, the mystery of Kilwa's origins. A text called the Kilwa Chronicle says the city was founded by a prince from Shiraz in Persia, named Ali ibn al-Hasan.",[CHRON,MAP],"fire",["Chronicle","Shiraz","Ali"],"ACT THREE • THE ORIGIN STORY"),
seg("For a long time, colonial scholars used stories like this to argue that the Swahili cities were foreign colonies, built by Arabs and Persians rather than Africans.",[SCHOL,CHRON],"fire",["colonial","foreign","Persians"]),
seg("Sound familiar? It is the same pattern we saw at Great Zimbabwe. African achievement credited to outsiders.",[SCHOL,RUINS],"fire",["pattern","Zimbabwe","outsiders"]),
seg("Modern archaeology tells a different story. Kilwa grew from a local African fishing and farming settlement long before any Shirazi dynasty. The language, the pottery, and the building traditions are African.",[RUINS,KILWA],"fire",["archaeology","local","African"]),
seg("The Shirazi origin story may reflect real connections with the Persian Gulf, and perhaps a ruling family that claimed prestigious foreign roots. Many dynasties around the world have done exactly that.",[CHRON,SULTAN],"fire",["connections","prestigious","dynasties"]),
seg("Historians today see the Swahili as an African civilisation that welcomed traders, ideas and faith from across the ocean, and made them its own. That is debated in its details, but the African core is clear.",[MARKET,DHOW],"fire",["African","welcomed","debated"]),
seg("And then, the coin in Australia. In 1944, a soldier stationed on the Wessel Islands off northern Australia found several old coins in the sand. Some were identified as copper coins from Kilwa.",[AUS,COINS],"wind",["1944","Wessel","Kilwa"],"ACT FOUR • THE COIN"),
seg("How they got there is unknown. Theories include shipwrecks, trade passing through Southeast Asia, or later voyages. A research expedition has looked for answers, without a final solution.",[AUS,SCHOL],"fire",["unknown","shipwrecks","expedition"]),
seg("Some researchers have even wondered whether Swahili ships themselves sailed further east than we think. There is no proof, but the question is open.",[DHOW,MAP],"fire",["further","proof","open"]),
seg("Whatever the route, the coin is a reminder of how far Indian Ocean trade reached.",[COINS,MAP],"wind",["route","reminder","reached"]),
seg("Kilwa's wealth did not last forever. In 1505, a Portuguese fleet under Francisco de Almeida attacked and occupied the city, seeking control of the gold trade.",[PORT,KILWA],"wind",["1505","Portuguese","Almeida"]),
seg("The Portuguese never managed to control the gold the way Kilwa had. But the attack broke the city's power, and Kilwa slowly declined.",[RUINS,PORT],"fire",["never","broke","declined"]),
seg("Today, the ruins of Kilwa Kisiwani are a UNESCO World Heritage Site. You can still walk under the domes of the Great Mosque.",[MOSQUE,RUINS],"wind",["UNESCO","walk","domes"]),
seg("Next episode, another mystery from the trade: Chinese porcelain found deep inland, at Great Zimbabwe itself. How far did these connections really reach?",[PORC,MAP],"wind",["Chinese","porcelain","inland"],"NEXT • THE CHINESE PORCELAIN PUZZLE"),
seg("For now, one question. When a family claims its founder came from far away, is it remembering history, or building prestige?",[CHRON,SULTAN],"fire",["family","founder","prestige"]),
]
adds=[(9,seg("Gold was not the only cargo. Ivory, tortoiseshell, and other goods from the African interior also passed through, while cloth, beads, porcelain and glass came in.",[MARKET,DHOW],"wind",["ivory","cloth","porcelain"])),
(17,seg("He also noted the people's piety and the city's busy trade, and the fact that the sultan led campaigns into the mainland, bringing back wealth.",[MARKET,SULTAN],"wind",["piety","trade","mainland"])),
(26,seg("Several of the coins were identified as Kilwa issues, alongside Dutch coins from later centuries. The mix makes the mystery even harder to solve.",[COINS,SCHOL],"fire",["identified","Dutch","harder"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(i,sg)
R1=[
seg("An East African coin from the Middle Ages was found on a beach in Australia.",[COINS,AUS],"wind",["coin","beach","Australia"]),
seg("In 1944, a soldier on the Wessel Islands found several old coins in the sand.",[AUS,COINS],"wind",["1944","Wessel"]),
seg("Some were copper coins from Kilwa, a Swahili city in today's Tanzania.",[KILWA,COINS],"fire",["Kilwa","Tanzania"]),
seg("Kilwa minted its own coins with Arabic inscriptions naming its sultans.",[COINS,SULTAN],"wind",["minted","sultans"]),
seg("Nobody knows for sure how they reached Australia.",[AUS,MAP],"fire",["nobody","knows"]),
seg("Shipwrecks and trade through Southeast Asia are among the theories.",[DHOW,MAP],"wind",["shipwrecks","theories"]),
seg("Dutch coins from later centuries were found in the same place, deepening the puzzle.",[COINS,SCHOL],"fire",["Dutch","puzzle"]),
seg("Full story in Season Two, Episode Six. How do you think they got there?",[COINS,AUS],"fire",["how","there"]),
]
R2=[
seg("Ibn Battuta called this African city one of the most beautiful in the world.",[KILWA,IBN],"wind",["beautiful","world"]),
seg("Kilwa, on an island off Tanzania, grew rich controlling the gold of Great Zimbabwe.",[KILWA,GOLD],"wind",["Kilwa","gold"]),
seg("Its sultans built a great mosque of coral stone and a cliffside palace with over a hundred rooms.",[MOSQUE,HUSUNI],"fire",["mosque","palace"]),
seg("Chinese porcelain was set into the walls as decoration.",[PORC,HUSUNI],"wind",["porcelain","decoration"]),
seg("Ibn Battuta visited in 1331 and praised the sultan's generosity.",[IBN,SULTAN],"fire",["1331","generosity"]),
seg("In 1505, a Portuguese fleet attacked and broke its power.",[PORT,KILWA],"wind",["1505","Portuguese"]),
seg("Its ruins are now a UNESCO World Heritage Site that you can still walk through.",[RUINS,MOSQUE],"wind",["UNESCO","walk"]),
seg("Full story in Season Two, Episode Six. Why do we hear so little about Kilwa?",[RUINS,MOSQUE],"fire",["hear","little"]),
]
R3=[
seg("A city's own chronicle said its founder came from Persia. Archaeology says otherwise.",[CHRON,RUINS],"wind",["founder","Persia","otherwise"]),
seg("The Kilwa Chronicle names a Shirazi prince, Ali ibn al-Hasan, as Kilwa's founder.",[CHRON,SULTAN],"fire",["Shirazi","Ali"]),
seg("Colonial scholars used such stories to claim Swahili cities were foreign colonies.",[SCHOL,CHRON],"fire",["colonial","foreign"]),
seg("But excavations show Kilwa grew from a local African settlement long before that dynasty.",[RUINS,KILWA],"wind",["local","African"]),
seg("Claiming prestigious foreign roots was common among ruling families worldwide.",[SULTAN,MAP],"fire",["prestigious","common"]),
seg("The Swahili were an African civilisation that welcomed the world.",[MARKET,DHOW],"wind",["African","welcomed"]),
seg("It is the same pattern colonial writers used at Great Zimbabwe.",[SCHOL,RUINS],"fire",["pattern","Zimbabwe"]),
seg("Full story in Season Two, Episode Six. Why do origin myths point to faraway lands?",[CHRON,MAP],"fire",["origin","faraway"]),
]
H=["#UntoldHistory","#AfricanHistory","#Kilwa","#SwahiliCoast","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Kilwa Kisiwani: The Swahili City Whose Coins Turned Up in Australia | S02 EP06",
 "Kilwa's sultans grew rich controlling the gold of Great Zimbabwe, built a great mosque and a hundred-room palace, minted their own coins, and impressed Ibn Battuta in 1331. One of those coins was found in Australia.\n\nThe Stone City • Season 2, Episode 6: Kilwa, City of Coins.\nDocumented: Ibn Battuta's 1331 visit, Husuni Kubwa, Kilwa coinage, the 1944 Wessel Islands find, the Portuguese attack of 1505. Debated: the Shirazi origin story and how the coins reached Australia.\n\nWhen a family claims its founder came from far away, is it history or prestige?",H,
 "The ruins of Kilwa Kisiwani are a UNESCO World Heritage Site. Episode 7: the Chinese porcelain found at Great Zimbabwe."),
"R1":m(DATE,"R1","Kilwa Coins in Australia: The Mystery of the Wessel Islands Find | S02 EP06",
 "Medieval East African copper coins found on a northern Australian beach in 1944.\nDocumented: the find and coin identification. Unknown: how they got there."+"\n\nHow do you think they got there?",["#UntoldHistory","#AfricanHistory","#Kilwa","#HistoricalMystery"],
 "Dutch coins from later centuries were found alongside them, which complicates the story. Full story: S02 EP06."),
"R2":m(DATE,"R2","Kilwa: The African City Ibn Battuta Called One of the World's Most Beautiful | S02 EP06",
 "The Swahili city that controlled Great Zimbabwe's gold trade.\nDocumented: Ibn Battuta (1331) and archaeology of Kilwa Kisiwani."+"\n\nWhy do we hear so little about Kilwa?",["#UntoldHistory","#AfricanHistory","#Kilwa","#SwahiliCoast"],
 "Husuni Kubwa was one of the largest buildings in sub-Saharan Africa before modern times. Full story: S02 EP06."),
"R3":m(DATE,"R3","Was Kilwa Founded by a Persian Prince? What Archaeology Really Shows | S02 EP06",
 "The Kilwa Chronicle's Shirazi story versus the archaeological evidence.\nDocumented: excavations at Kilwa. Debated: the meaning of the Shirazi tradition."+"\n\nWhy do origin myths point to faraway lands?",["#UntoldHistory","#AfricanHistory","#SwahiliCoast","#MythBusting"],
 "The Swahili language is a Bantu language with many loanwords from Arabic and other languages. Full story: S02 EP06."),
}
write(D,TAG,"S02E06",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
