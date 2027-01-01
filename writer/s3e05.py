import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-25"; D="days/"+DATE; TAG="S03 • EP. 05"
ISLAND="volcanic tropical island of São Tomé with dense rainforest and a tall rock spire, ocean around it, aerial view"
PICO="the volcanic rock spire Pico Cão Grande rising from rainforest, São Tomé, mist"
SUGAR="sugar cane fields on a volcanic tropical island with a mill and smoke, sixteenth century"
MILL="sixteenth century sugar mill with large wooden rollers turned by water, steam, workshop"
BOILING="copper boiling pans with steam in a sixteenth century sugar house, firelight, no people in focus"
LOAVES="cone-shaped sugar loaves lined up on wooden shelves, sixteenth century"
SHIPS="Portuguese ships anchored off a tropical island loading crates of sugar, sixteenth century"
ANTWERP="Antwerp harbour in the sixteenth century with merchants and warehouses, sugar crates"
LEDGER="sixteenth century account book with columns of numbers and Portuguese writing, candlelight"
SETTLERS="Portuguese settlers and officials landing on a tropical beach with supplies, 1490s"
FOREST="dense equatorial rainforest with giant trees and mist, São Tomé"
MADEIRA="terraced sugar cane fields on the steep slopes of Madeira, fifteenth century"
MAP="sixteenth century map of the Gulf of Guinea with São Tomé and the Kongo coast, candlelight"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MOUNTAINS="misty mountain interior of São Tomé with steep valleys and forest, hidden settlements"
BRAZIL="sixteenth century sugar plantation landscape in Brazil with a mill by a river, distant view"
KING="Portuguese King João II on a throne, sixteenth century"
CHURCH="old colonial church on São Tomé with white walls and palm trees"
EP=[
seg("On a small volcanic island off the coast of Central Africa, Portugal built something new around 1500: an economy that ran on sugar and on forced labour. It became the model for the plantations of the Americas.",[ISLAND,SUGAR],"wind",["volcanic","sugar","model"]),
seg("The island was São Tomé. Most people have never heard of it. Yet what happened there shaped the lives of millions.",[PICO,ISLAND],"fire",["São Tomé","never","millions"]),
seg("Last episode, we saw that Portugal's early trade was mostly about gold. We also saw one force about to change that. Sugar.",[LEDGER,SUGAR],"fire",["gold","force","sugar"],"ACT ONE • THE ISLAND"),
seg("São Tomé sits almost on the equator in the Gulf of Guinea. When Portuguese sailors found it around 1470, it was uninhabited, covered in rainforest, with rich volcanic soil and plenty of rain.",[ISLAND,FOREST],"wind",["equator","uninhabited","volcanic"]),
seg("Perfect conditions for sugar cane. But there was a problem. Nobody lived there to work it, and few Portuguese wanted to move to a hot, disease-ridden island far from home.",[SUGAR,FOREST],"fire",["perfect","nobody","disease"]),
seg("In 1493, the Portuguese crown gave the island to a captain named Álvaro de Caminha, and began sending settlers. Among them were people the crown considered undesirable, including convicts.",[SETTLERS,KING],"wind",["1493","Caminha","convicts"]),
seg("Also among them were around two thousand Jewish children, taken from their families after Jewish refugees from Spain entered Portugal. They were sent to São Tomé to be raised as Christians. Most did not survive the island's diseases.",[SETTLERS,CHURCH],"fire",["Jewish","children","survive"]),
seg("It is a forgotten tragedy, and it tells us how the crown viewed the island: as a place to send people it did not value.",[ISLAND,SCHOL],"wind",["forgotten","tragedy","value"]),
seg("Settlers were encouraged to have families with African women brought to the island, and their children formed a new Creole society. But the real labour force would come from the mainland.",[SETTLERS,MAP],"fire",["families","Creole","mainland"],"ACT TWO • THE MACHINE"),
seg("By the early fifteen hundreds, São Tomé had become the largest sugar producer in the Atlantic world. Dozens of mills crushed cane day and night.",[MILL,SUGAR],"wind",["largest","mills","night"]),
seg("Here is how the system worked. Land was cleared. Cane was planted. At harvest, it had to be cut and crushed quickly before it spoiled, then boiled in large copper pans, and set into cone-shaped loaves.",[MILL,BOILING],"fire",["cleared","crushed","boiled"]),
seg("That meant intense work, around the clock, in heat and danger. Planters wanted workers who could not leave. They found them in captives brought from the kingdoms of Kongo, Benin and the coast nearby.",[BOILING,MAP],"wind",["intense","leave","Kongo"]),
seg("This is the key innovation, and the reason São Tomé matters so much. It combined three things for the first time on a large scale: a cash crop, a plantation, and enslaved labour brought across water.",[SCHOL,SUGAR],"fire",["innovation","plantation","water"]),
seg("Madeira had sugar first, but used a mix of labour. São Tomé turned the plantation into a machine fed by the slave trade. It was the prototype.",[MADEIRA,MILL],"wind",["Madeira","machine","prototype"]),
seg("São Tomé also became a hub, a holding point where captives were gathered before being shipped to Elmina, to Europe, and soon across the Atlantic.",[SHIPS,MAP],"fire",["hub","Elmina","Atlantic"],"ACT THREE • THE HUB"),
seg("Kongo's rulers soon noticed what this hub was doing to their kingdom. São Tomé traders often ignored royal rules and bought captives directly, wherever they could. That tension will matter in our next episode.",[MAP,SHIPS],"wind",["Kongo","ignored","tension"]),
seg("The sugar went north, to Lisbon and to Antwerp, the great trading city of the Low Countries, where it was refined and sold across Europe. Sugar was becoming an everyday luxury.",[ANTWERP,LOAVES],"wind",["Lisbon","Antwerp","luxury"]),
seg("And here is something we must not forget. Enslaved people on São Tomé resisted. Many escaped into the mountains and forests of the interior, where they formed free communities.",[MOUNTAINS,FOREST],"fire",["resisted","escaped","free"]),
seg("In 1595, a leader named Amador led a major uprising. Thousands joined. They attacked plantations and nearly took the island's main town. The revolt was eventually defeated, but Amador is remembered in São Tomé today as a national hero.",[MOUNTAINS,ISLAND],"wind",["1595","Amador","hero"]),
seg("Escapes and revolts, combined with attacks by rival Europeans, damaged the plantations. And by then, sugar had found a much bigger home.",[SUGAR,BRAZIL],"fire",["revolts","rival","bigger"],"ACT FOUR • THE MODEL SPREADS"),
seg("In the fifteen hundreds, Portugal took the São Tomé model across the Atlantic to Brazil. Sugar planters there copied the system: the mills, the techniques, and the forced labour from Africa.",[BRAZIL,MILL],"wind",["Brazil","copied","forced"]),
seg("Brazil became the world's largest sugar producer. Later, the Caribbean followed. The plantation model born on a small island off Central Africa became one of the main drivers of the Atlantic slave trade.",[BRAZIL,MAP],"fire",["largest","Caribbean","drivers"]),
seg("Notice how the story works. Each step seemed like a business decision: settle the island, plant the cane, find the workers. Together, the steps built something monstrous.",[LEDGER,SCHOL],"fire",["business","steps","monstrous"]),
seg("Next episode, we meet a remarkable figure: King Afonso the First of Kongo, a Christian king and ally of Portugal, who wrote letters to Lisbon in 1526 protesting what the trade was doing to his kingdom.",[MAP,CHURCH],"wind",["Afonso","Kongo","1526"],"NEXT • THE KING WHO WROTE TO PORTUGAL"),
seg("For now, one question. If a single small island could invent a system that spread across an ocean, how much does one decision really matter?",[ISLAND,SCHOL],"fire",["island","system","decision"]),
]
adds=[(5,seg("Our sources include Portuguese royal documents, travellers' accounts, and modern research by historians of the island. Numbers are estimates.",[LEDGER,SCHOL],"fire",["royal","research","estimates"])),
(11,seg("Some free Africans and mixed-heritage families also became landowners and traders on the island. São Tomé society was more complex than a simple divide.",[SETTLERS,CHURCH],"wind",["landowners","complex","divide"])),
(17,seg("Records suggest that São Tomé's planters handled thousands of captives each year in the early fifteen hundreds, many of whom were shipped onwards.",[LEDGER,SHIPS],"fire",["records","thousands","onwards"])),
(22,seg("Their descendants, called the Angolares in one tradition, still live on the island. Historians debate their exact origins, but their story is part of São Tomé's identity.",[MOUNTAINS,CHURCH],"wind",["Angolares","debate","identity"])),
(27,seg("Today, São Tomé and Príncipe is an independent nation. Its people carry this history, and many of the old plantation buildings still stand in the forest.",[ISLAND,FOREST],"fire",["independent","history","forest"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("Around 1500, a small island off Central Africa invented the plantation model of the Americas.",[ISLAND,SUGAR],"wind",["1500","plantation"]),
seg("São Tomé was uninhabited when the Portuguese found it, with rich volcanic soil.",[ISLAND,FOREST],"fire",["uninhabited","volcanic"]),
seg("It became the largest sugar producer in the Atlantic world.",[MILL,SUGAR],"wind",["largest","sugar"]),
seg("It combined a cash crop, a plantation, and enslaved labour brought across water.",[BOILING,MAP],"fire",["crop","labour"]),
seg("Later, Portugal took the model to Brazil.",[BRAZIL,MILL],"wind",["Portugal","Brazil"]),
seg("Then the Caribbean followed.",[BRAZIL,MAP],"fire",["Caribbean","followed"]),
seg("Most people have never heard of the island where it began.",[PICO,ISLAND],"wind",["never","island"]),
seg("Full story in Season Three, Episode Five. How can one small place change the world?",[ISLAND,SCHOL],"fire",["small","world"]),
]
R2=[
seg("In 1595, an enslaved man named Amador led a revolt on São Tomé.",[MOUNTAINS,ISLAND],"wind",["1595","Amador"]),
seg("Thousands joined him.",[MOUNTAINS,FOREST],"fire",["thousands"]),
seg("They attacked plantations and nearly took the island's main town.",[SUGAR,ISLAND],"wind",["plantations","town"]),
seg("The revolt was eventually defeated.",[MOUNTAINS,SCHOL],"fire",["defeated"]),
seg("But many others had already escaped into the mountains and formed free communities.",[MOUNTAINS,FOREST],"wind",["escaped","free"]),
seg("Today, Amador is remembered as a national hero of São Tomé and Príncipe.",[ISLAND,CHURCH],"fire",["remembered","hero"]),
seg("His story is almost unknown outside the islands.",[ISLAND,SCHOL],"wind",["unknown","outside"]),
seg("Some accounts say he was proclaimed king by his followers.",[MOUNTAINS,ISLAND],"wind",["proclaimed","king"]),
seg("The island marks the date of his revolt each year.",[CHURCH,ISLAND],"fire",["marks","revolt"]),
seg("Full story in Season Three, Episode Five. Why do some heroes stay local?",[MOUNTAINS,ISLAND],"fire",["heroes","local"]),
]
R3=[
seg("In the 1490s, Portugal sent about two thousand children to a tropical island.",[SETTLERS,ISLAND],"wind",["1490s","children"]),
seg("They were Jewish children, taken from families who had fled Spain to Portugal.",[SETTLERS,CHURCH],"fire",["Jewish","Spain"]),
seg("They were sent to São Tomé to be raised as Christians.",[CHURCH,ISLAND],"wind",["São Tomé","Christians"]),
seg("Most did not survive the island's diseases.",[FOREST,ISLAND],"fire",["survive","diseases"]),
seg("The crown saw the island as a place to send people it did not value.",[KING,ISLAND],"wind",["crown","value"]),
seg("This tragedy is rarely told.",[SCHOL,ISLAND],"fire",["tragedy","rarely"]),
seg("It is part of the same story as the plantations that followed.",[SUGAR,MILL],"wind",["story","plantations"]),
seg("Full story in Season Three, Episode Five. How many tragedies has history forgotten?",[ISLAND,SCHOL],"fire",["tragedies","forgotten"]),
]
H=["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#SaoTome","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","São Tomé: The Small Island Where the Atlantic Plantation System Began | S03 EP05",
 "Around 1500, Portugal turned the uninhabited island of São Tomé into the Atlantic world's largest sugar producer, built on enslaved labour from the mainland. The model spread to Brazil and the Caribbean. In 1595, Amador led a revolt still honoured today.\n\nThe Contract • Season 3, Episode 5: São Tomé and the Sugar Machine.\nDocumented: Portuguese royal records; the 1595 revolt. Debated: numbers and the origins of the Angolares.\n\nIf one small island could invent a system that spread across an ocean, how much does one decision matter?",H,
 "Amador is a national hero of São Tomé and Príncipe. Episode 6: Afonso I of Kongo and his letters to Portugal."),
"R1":m(DATE,"R1","São Tomé: The Island Where the Plantation Model of the Americas Was Born | S03 EP05",
 "Sugar, forced labour, and a model that spread across the Atlantic.\nDocumented: Portuguese records."+"\n\nHow can one small place change the world?",["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#SaoTome"],
 "São Tomé was uninhabited when the Portuguese arrived around 1470. Full story: S03 EP05."),
"R2":m(DATE,"R2","Amador's Revolt, 1595: The Uprising That Nearly Took São Tomé | S03 EP05",
 "Resistance on the sugar island.\nDocumented: Portuguese records of the revolt."+"\n\nWhy do some heroes stay local?",["#UntoldHistory","#AfricanHistory","#Resistance","#SaoTome"],
 "Many people escaped into the island's mountains and formed free communities. Full story: S03 EP05."),
"R3":m(DATE,"R3","The Forgotten Jewish Children Sent to São Tomé in the 1490s | S03 EP05",
 "A rarely told tragedy from the island's early years.\nDocumented: Portuguese and Jewish historical sources."+"\n\nHow many tragedies has history forgotten?",["#UntoldHistory","#JewishHistory","#Portugal","#SaoTome"],
 "The children were taken after Jewish refugees from Spain entered Portugal. Full story: S03 EP05."),
}
write(D,TAG,"S03E05",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
