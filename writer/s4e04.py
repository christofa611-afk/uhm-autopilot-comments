import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-07"; D="days/"+DATE; TAG="S04 • EP. 04"
DHOW="Swahili dhow with a large triangular lateen sail on the Indian Ocean, turquoise water, medieval era"
FLEET="many dhows sailing together across the Indian Ocean before the wind, golden light"
HARBOUR="medieval Swahili harbour town of coral stone houses with dhows on the beach at low tide"
KILWA="ruins of Kilwa Kisiwani's Great Mosque with coral domes, Tanzania coast"
MONSOON="dark monsoon clouds building over the Indian Ocean, strong wind driving the waves"
CALM="calm turquoise sea with a dhow waiting at anchor, still air, harbour"
SEWN="close up of dhow planks sewn together with coconut fibre rope, craftsmen at work"
CAPTAIN="medieval Swahili ship captain, the nahodha, studying the sky on deck"
STARS="night sky over the Indian Ocean with a dhow silhouette, stars reflected"
KAMAL="medieval navigator holding a kamal, a wooden card on a knotted string, to measure star height"
INDIA="medieval Indian port of Calicut with ships and warehouses, palm trees"
ARABIA="medieval port of Muscat in Oman with dhows and rocky mountains"
GOODS="ivory, gold, mangrove poles, Chinese porcelain and Indian cloth on a medieval dock"
STORM="dhow struggling in a storm on the Indian Ocean, huge waves, dark sky"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="medieval Arab map of the Indian Ocean with East Africa, Arabia and India, candlelight"
LAMU="Lamu town on the Kenyan coast with dhows in the harbour, present day"
MERCHANT="medieval Swahili merchant in white robes and turban in a coral stone house"
EP=[
seg("For about six months every year, the wind over the Indian Ocean blows from the northeast. Then it turns around and blows from the southwest. For two thousand years, sailors timed their entire lives to that turn.",[MONSOON,DHOW],"wind",["six months","northeast","southwest"]),
seg("Sail too early, and you face storms. Sail too late, and you are stranded for half a year. This is the story of how Swahili sailors read the monsoon, and survived by waiting.",[STORM,CALM],"fire",["early","late","waiting"]),
seg("Last episode, an army may have vanished in the desert because it misjudged nature. Now we go to sea, where the same lesson applies, and timing is everything.",[STORM,MAP],"fire",["army","nature","timing"],"ACT ONE • THE WIND"),
seg("The word monsoon comes from the Arabic mawsim, meaning season. In the Indian Ocean, it describes the seasonal reversal of winds caused by the different heating of land and sea.",[MONSOON,MAP],"wind",["mawsim","season","reversal"]),
seg("Roughly from November to March, the northeast monsoon blows from Arabia and India toward East Africa. Roughly from April to September, the southwest monsoon blows the other way.",[FLEET,MAP],"fire",["November","northeast","southwest"]),
seg("That pattern created a natural highway. A ship could sail from India or Arabia to East Africa with the northeast winds, trade, and then sail home with the southwest winds months later.",[DHOW,INDIA],"wind",["highway","trade","home"]),
seg("Greek sailors knew this by the first century CE. A Greek guidebook called the Periplus of the Erythraean Sea describes trade down the East African coast. But local sailors had known it far longer.",[SCHOL,MAP],"fire",["Periplus","first century","longer"]),
seg("Sources here include that Greek guidebook, medieval Arabic geographers like al-Masudi and Ibn Battuta, Swahili chronicles, and archaeology of the coastal towns.",[SCHOL,KILWA],"wind",["al-Masudi","chronicles","archaeology"]),
seg("The Swahili coast, stretching from Somalia to Mozambique, grew rich on this rhythm. Towns like Kilwa, Mombasa, Malindi, Lamu and Zanzibar became trading cities linking Africa to Arabia, Persia, India and China.",[HARBOUR,KILWA],"wind",["Swahili","Kilwa","China"],"ACT TWO • THE SHIPS"),
seg("Imagine a harbour at the start of the season: dozens of ships loading, merchants arguing over prices, families saying goodbye, and every captain watching the sky for the first steady wind.",[HARBOUR,FLEET],"fire",["harbour","goodbye","steady"]),
seg("Their ships were dhows, with large triangular lateen sails that could sail across the wind as well as before it.",[DHOW,FLEET],"fire",["dhows","lateen","across"]),
seg("Many traditional East African boats were built with planks sewn together with coconut fibre rope rather than nails. Sewn hulls were flexible, easy to repair, and suited to coral coasts.",[SEWN,DHOW],"wind",["sewn","coconut","flexible"]),
seg("Building and maintaining these ships was a skilled trade passed from father to son. Shipwrights worked mostly by eye and memory, without written plans, much like the desert guides we met in Episode Two.",[SEWN,CAPTAIN],"fire",["shipwrights","memory","guides"]),
seg("The captain, called the nahodha in Swahili, was the key decision maker. He read the sky, the clouds, the colour of the sea and the behaviour of birds and fish.",[CAPTAIN,STARS],"fire",["nahodha","sky","birds"]),
seg("At night, navigators used the stars. Some used a simple tool called a kamal, a wooden card on a knotted string, held at arm's length to measure the height of the Pole Star and estimate latitude.",[KAMAL,STARS],"wind",["stars","kamal","latitude"]),
seg("Arab navigators wrote manuals of sailing directions. The most famous author was Ahmad ibn Majid, a fifteenth century pilot from the Arabian Peninsula, who described routes along the East African coast.",[MAP,SCHOL],"fire",["manuals","ibn Majid","routes"]),
seg("Now the central decision: wait or sail. The monsoon was not perfectly regular. Transitions between seasons brought calms and storms. The start and end of each season could shift.",[CALM,STORM],"wind",["decision","transitions","shift"],"ACT THREE • WAIT OR SAIL"),
seg("Traditional Indian Ocean sailors often counted the sailing seasons using calendars based on days from the Persian New Year, Nairuz. Certain days were known as the opening and closing of the sea.",[MAP,CAPTAIN],"wind",["calendars","Nairuz","closing"]),
seg("The height of the southwest monsoon, from June to August, could bring very strong winds and rough seas in the Arabian Sea. Many sailors avoided sailing at its peak.",[MONSOON,STORM],"fire",["June","strong","peak"]),
seg("So captains chose their windows carefully: leaving with the steadier early or late winds, and avoiding the most violent weeks.",[CAPTAIN,FLEET],"wind",["windows","steadier","avoiding"]),
seg("Ibn Battuta himself sailed this coast in 1331, visiting Mogadishu, Mombasa and Kilwa. He called Kilwa one of the most beautiful and well-built towns in the world.",[KILWA,HARBOUR],"fire",["1331","Mogadishu","beautiful"]),
seg("Missing your window meant waiting months in a foreign port. That was not wasted time. Merchants traded, married, built partnerships, and spread religion and language.",[HARBOUR,MERCHANT],"fire",["months","partnerships","language"]),
seg("In fact, that forced waiting helped create Swahili culture itself: a blend of African Bantu roots with Arabic, Persian and Indian influences, shaped by centuries of visitors waiting for the wind.",[MERCHANT,LAMU],"wind",["culture","Bantu","waiting"]),
seg("What was traded? From Africa: gold, ivory, mangrove poles, iron, and sadly also enslaved people. Into Africa: cloth, beads, porcelain, and other goods.",[GOODS,HARBOUR],"fire",["gold","ivory","porcelain"],"ACT FOUR • THE LEGACY"),
seg("Shipwrecks did happen. Storms at the change of seasons, coral reefs and overloaded cargo all sank ships. The survivors' stories, and the cargoes found by archaeologists, remind us how real the risks were.",[STORM,GOODS],"wind",["shipwrecks","reefs","risks"]),
seg("The monsoon trade connected East Africa to a world economy long before Europeans arrived. When the Portuguese came in 1498, they needed local pilots who knew the winds.",[MAP,DHOW],"wind",["connected","1498","pilots"]),
seg("Vasco da Gama reached Malindi in 1498 and hired a local pilot to guide him across to India. Without monsoon knowledge from the Indian Ocean world, his voyage would have failed.",[DHOW,INDIA],"wind",["da Gama","Malindi","pilot"]),
seg("Today, dhows still sail on the monsoon in places like Lamu and Zanzibar, though engines have replaced many sails. Lamu Old Town is a UNESCO World Heritage Site.",[LAMU,DHOW],"fire",["Lamu","Zanzibar","UNESCO"]),
seg("Next episode, the monsoon brings a remarkable visitor. In 1418, a giant Chinese fleet commanded by Admiral Zheng He reaches East Africa, and goes home with a giraffe.",[FLEET,MAP],"wind",["1418","Zheng He","giraffe"],"NEXT • ZHENG HE AT MALINDI"),
seg("For now, one question. Would you have the patience to wait six months for the right wind, knowing that rushing could cost your life?",[CALM,CAPTAIN],"fire",["patience","wind","rushing"]),
]
H=["#UntoldHistory","#AfricanHistory","#Swahili","#IndianOcean","#HistoryDocumentary"]
R1=[
seg("Every year, the wind over the Indian Ocean turns around.",[MONSOON,DHOW],"wind",["wind","turns"]),
seg("From about November to March, it blows from the northeast. From April to September, from the southwest.",[FLEET,MAP],"fire",["northeast","southwest"]),
seg("Swahili sailors timed their voyages to that turn.",[DHOW,CAPTAIN],"wind",["Swahili","timed"]),
seg("Sail too early, storms. Too late, stranded for half a year.",[STORM,CALM],"fire",["storms","stranded"]),
seg("The word monsoon comes from the Arabic mawsim, meaning season.",[MAP,SCHOL],"wind",["monsoon","mawsim"]),
seg("This natural highway linked Africa to Arabia, India and China.",[MAP,HARBOUR],"fire",["highway","China"]),
seg("Patience was a survival skill.",[CALM,CAPTAIN],"wind",["patience","survival"]),
seg("Missing the wind meant months of waiting.",[CALM,HARBOUR],"wind",["missing","waiting"]),
seg("Storms came at the change of seasons.",[STORM,MONSOON],"fire",["storms","seasons"]),
seg("Full story in Season Four, Episode Four. Wait, or sail?",[CALM,STORM],"fire",["wait","sail"]),
]
R2=[
seg("Some East African ships were held together without a single nail.",[SEWN,DHOW],"wind",["held","nail"]),
seg("Their planks were sewn with rope made from coconut fibre.",[SEWN,SEWN],"fire",["sewn","coconut"]),
seg("Sewn hulls were flexible and easy to repair.",[SEWN,HARBOUR],"wind",["flexible","repair"]),
seg("They suited coral coasts and long voyages.",[DHOW,KILWA],"fire",["coral","voyages"]),
seg("A Greek guidebook from the first century describes sewn boats on this coast.",[SCHOL,MAP],"wind",["Greek","first century"]),
seg("Similar boats are still built in a few places today.",[LAMU,SEWN],"fire",["similar","today"]),
seg("An ancient technology, still afloat.",[DHOW,FLEET],"wind",["ancient","afloat"]),
seg("Shipwrights worked by eye and memory, without plans.",[SEWN,CAPTAIN],"fire",["shipwrights","memory"]),
seg("Skills passed from father to son.",[SEWN,LAMU],"wind",["skills","son"]),
seg("Full story in Season Four, Episode Four. Would you cross an ocean in a sewn boat?",[SEWN,DHOW],"fire",["ocean","sewn"]),
]
R3=[
seg("Swahili culture was partly created by people waiting for the wind.",[MERCHANT,HARBOUR],"wind",["Swahili","waiting"]),
seg("Merchants who missed the monsoon spent months in foreign ports.",[HARBOUR,DHOW],"fire",["missed","months"]),
seg("They traded, married and built partnerships.",[MERCHANT,LAMU],"wind",["traded","married"]),
seg("Bantu African roots blended with Arabic, Persian and Indian influences.",[LAMU,MERCHANT],"fire",["Bantu","influences"]),
seg("The Swahili language itself carries many Arabic loanwords.",[SCHOL,MAP],"wind",["language","Arabic"]),
seg("At its core, it remains an African Bantu language.",[LAMU,SCHOL],"fire",["African","Bantu"]),
seg("A culture shaped by the rhythm of the wind.",[DHOW,MONSOON],"wind",["culture","wind"]),
seg("Towns like Lamu, Mombasa and Zanzibar still show that blend.",[LAMU,HARBOUR],"wind",["Lamu","blend"]),
seg("Their architecture, food and music tell the story.",[LAMU,MERCHANT],"fire",["architecture","music"]),
seg("Full story in Season Four, Episode Four. What else has the weather shaped?",[MONSOON,HARBOUR],"fire",["weather","shaped"]),
]
meta={
"EP":m(DATE,"EP","Riding the Monsoon: How Swahili Sailors Survived by Timing the Wind | S04 EP04",
 "Twice a year the Indian Ocean winds reverse. Swahili captains read the monsoon to sail between East Africa, Arabia, India and China, and the months spent waiting for the wind helped shape Swahili culture itself.\n\nAgainst the Odds • Season 4, Episode 4: Riding the Monsoon.\nDocumented: the Periplus of the Erythraean Sea (1st century CE); Ahmad ibn Majid's sailing manuals (15th century).\n\nWould you wait six months for the right wind, knowing that rushing could cost your life?",H,
 "Lamu Old Town in Kenya is a UNESCO World Heritage Site. Episode 5: Zheng He's fleet at Malindi."),
"R1":m(DATE,"R1","The Indian Ocean Monsoon: The Wind That Ruled Swahili Sailing for Centuries | S04 EP04",
 "Timing voyages to the reversing winds.\nDocumented: ancient and medieval sailing texts."+"\n\nWait, or sail?",["#UntoldHistory","#Swahili","#IndianOcean","#Survival"],
 "Monsoon comes from the Arabic mawsim, season. Full story: S04 EP04."),
"R2":m(DATE,"R2","Sewn Boats: The East African Ships Built Without a Single Nail | S04 EP04",
 "Coconut fibre, flexible hulls and an ancient technology.\nDocumented: the Periplus and maritime archaeology."+"\n\nWould you cross an ocean in a sewn boat?",["#UntoldHistory","#AfricanHistory","#Swahili","#Maritime"],
 "The 1st-century Periplus mentions sewn boats on this coast. Full story: S04 EP04."),
"R3":m(DATE,"R3","How Waiting for the Monsoon Helped Create Swahili Culture | S04 EP04",
 "Ports, partnerships and a language shaped by the wind.\nDocumented: linguistic and historical research."+"\n\nWhat else has the weather shaped?",["#UntoldHistory","#Swahili","#AfricanHistory","#IndianOcean"],
 "Swahili is a Bantu language with many Arabic loanwords. Full story: S04 EP04."),
}
write(D,TAG,"S04E04",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
