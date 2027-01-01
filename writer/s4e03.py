import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-06"; D="days/"+DATE; TAG="S04 • EP. 03"
ARMY="ancient Persian army of 50,000 soldiers marching across the Egyptian desert, 525 BCE, banners and spears, distant view"
CAMBYSES="ancient Persian king Cambyses II in royal robes and a tall crown, throne in Memphis, Egypt"
STORM="huge sandstorm wall approaching across the Egyptian desert, dark sky, ancient soldiers in the distance"
SIWA="Siwa Oasis in the Egyptian Western Desert with palm groves and salt lakes, aerial view"
ORACLE="ruins of the Temple of the Oracle of Amun on a rocky hill at Siwa, Egypt"
HERODOTUS="ancient Greek historian Herodotus writing on a scroll, columns behind him"
THEBES="ancient Thebes in Egypt with temples by the Nile, 525 BCE"
DUNES="Great Sand Sea of the Egyptian Western Desert, huge dunes, empty"
KHARGA="Kharga Oasis in the Western Desert with ancient mud-brick ruins and palms"
EXPLORERS="1930s explorers with vehicles and camels in the Egyptian desert, black and white style"
BONES="scattered ancient metal fragments and arrowheads half-buried in desert sand, close up"
ARCHAEOLOGIST="modern archaeologist in the Egyptian desert examining a find with a brush"
SCROLL="ancient Greek manuscript of Herodotus's Histories, close up, candlelight"
EGYPT="ancient Egyptian temple of Hibis at Kharga with columns, sunlight"
PETUBASTIS="ancient Egyptian rebel pharaoh in a crown standing before a temple, dramatic light"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="ancient map of Egypt and the Western Desert oases, candlelight"
CAMP="ancient army camp in the desert at night with tents and fires"
EP=[
seg("Around 525 BCE, an army of fifty thousand Persian soldiers marched into the Egyptian desert. According to the Greek historian Herodotus, they never arrived anywhere. A sandstorm swallowed them whole.",[ARMY,STORM],"wind",["525","fifty thousand","swallowed"]),
seg("For two and a half thousand years, people have searched for the lost army of Cambyses. Some claim to have found it. Others say it never existed.",[DUNES,ARCHAEOLOGIST],"fire",["searched","found","existed"]),
seg("Last episode, we saw how Saharan guides navigated by stars and sand. This story is about what happens when navigation fails, or when a story is too good to check.",[STORM,SCHOL],"fire",["guides","fails","story"],"ACT ONE • THE STORY"),
seg("In 525 BCE, the Persian king Cambyses the Second conquered Egypt. Persia was the largest empire the world had yet seen, and Egypt became one of its provinces.",[CAMBYSES,THEBES],"wind",["Cambyses","Persia","provinces"]),
seg("Our only ancient source for the lost army is Herodotus. No Persian or Egyptian record of the time mentions it. Keep that in mind, because it matters later.",[SCROLL,SCHOL],"wind",["only","no record","matters"]),
seg("Herodotus, writing about seventy-five years later, tells us that Cambyses sent an army from Thebes to attack the Ammonians, the people of the Siwa Oasis, home of the famous Oracle of Amun.",[HERODOTUS,ORACLE],"fire",["Herodotus","Ammonians","Oracle"]),
seg("Why? Herodotus says the oracle had refused to support him. Others suggest Cambyses wanted control of the desert oases and their trade routes.",[ORACLE,CAMBYSES],"wind",["refused","oases","routes"]),
seg("Herodotus also tells us that Cambyses sent a second army south against the Kingdom of Kush, in present-day Sudan, at the same time. That army, he says, ran so short of food that it turned back in disaster. Cambyses, in his account, kept making reckless choices in the desert.",[ARMY,DUNES],"fire",["Kush","food","reckless"]),
seg("The army reached an oasis seven days from Thebes, probably Kharga. Then it set out across the open desert toward Siwa.",[KHARGA,ARMY],"fire",["seven days","Kharga","Siwa"]),
seg("Herodotus writes that while the soldiers were eating their midday meal, a strong south wind rose, carrying great masses of sand, and buried them. Nothing more was heard of them.",[STORM,CAMP],"wind",["south wind","buried","nothing"]),
seg("Fifty thousand men, their weapons, their animals. Gone without a trace.",[DUNES,STORM],"fire",["fifty thousand","trace"]),
seg("It is one of the most famous disappearances in history. But is it true?",[DUNES,SCROLL],"fire",["famous","disappearances","true"],"ACT TWO • THE DOUBTS"),
seg("Herodotus was a great storyteller, sometimes called the father of history, and sometimes the father of lies. He often repeated what Egyptian priests and guides told him, without checking.",[HERODOTUS,SCROLL],"wind",["storyteller","lies","priests"]),
seg("And Egyptian sources might have had reasons to tell this story. Cambyses was remembered badly in Egypt. A story of his army destroyed by the gods would have pleased his enemies.",[EGYPT,CAMBYSES],"fire",["reasons","badly","gods"]),
seg("Herodotus also claimed Cambyses went mad, and committed outrages against Egyptian religion. Modern historians point out that Egyptian records from the time show Cambyses respecting Egyptian customs in some ways. His bad reputation may be partly propaganda.",[CAMBYSES,EGYPT],"wind",["mad","records","propaganda"]),
seg("Could a sandstorm really bury fifty thousand people? Sandstorms in the Western Desert are severe. They can blind, disorient and kill. But burying an entire army in an afternoon is far harder to believe.",[STORM,DUNES],"wind",["severe","disorient","afternoon"]),
seg("More likely, if an army was lost, it got lost: guides failed, water ran out, and soldiers died of thirst and exhaustion, scattered across the sand. That is grim, but realistic.",[DUNES,ARMY],"fire",["lost","water","realistic"]),
seg("In 2014, the Dutch Egyptologist Olaf Kaper proposed a different explanation. He studied inscriptions linked to an Egyptian rebel leader named Petubastis the Third.",[SCHOL,PETUBASTIS],"wind",["2014","Kaper","Petubastis"],"ACT THREE • A NEW THEORY"),
seg("Kaper argued that Petubastis led a revolt against Persia from the oases, and that the army did not vanish in a storm. It was defeated by Egyptian rebels, and the Persians later covered up the embarrassment with the sandstorm story.",[PETUBASTIS,ARMY],"fire",["revolt","defeated","covered"]),
seg("It is an attractive theory, and it has evidence behind it, but it is still debated. We do not know for certain.",[SCHOL,MAP],"wind",["attractive","debated","certain"]),
seg("The temple of Hibis at Kharga Oasis was built and decorated under Persian rule, showing that Persia did hold the oases at some point. The desert story is tied to real places.",[EGYPT,KHARGA],"wind",["Hibis","Persian","real"]),
seg("Meanwhile, explorers have searched for the army for over a century. In 1933, the Hungarian explorer László Almásy searched the Western Desert, partly for the lost army. He found rock art, but no army.",[EXPLORERS,DUNES],"fire",["explorers","Almásy","rock art"],"ACT FOUR • THE SEARCH"),
seg("In 2009, two Italian researchers, the twins Angelo and Alfredo Castiglioni, announced they had found bronze weapons, arrowheads and human remains near Siwa that might belong to the army.",[BONES,ARCHAEOLOGIST],"wind",["2009","Castiglioni","Siwa"]),
seg("Their claim received huge media attention. But Egyptian authorities and many archaeologists rejected it, saying the finds were not proven to be from the army, and that the research had not been properly published.",[ARCHAEOLOGIST,SCHOL],"fire",["media","rejected","published"]),
seg("Remember, the Great Sand Sea covers about seventy thousand square kilometres. Dunes move. If an army is out there, it could be anywhere, or nowhere.",[DUNES,MAP],"fire",["Great Sand Sea","move","nowhere"]),
seg("So today, the lost army of Cambyses remains a mystery. Maybe it was a sandstorm. Maybe thirst. Maybe rebels. Maybe a story that grew in the telling.",[DUNES,STORM],"wind",["mystery","thirst","telling"]),
seg("The survival lesson is clear, though. In the desert, even the most powerful army in the world depends on water, guides and timing. Power does not protect you from the sand.",[ARMY,DUNES],"fire",["water","guides","sand"]),
seg("Siwa itself still thrives today, with its date palms, salt lakes, and the ruins of the oracle temple that Alexander the Great famously visited two centuries after Cambyses.",[SIWA,ORACLE],"wind",["Siwa","Alexander","visited"]),
seg("Next episode, we leave the desert for the sea. On the Indian Ocean, Swahili sailors survived by mastering a natural rhythm that rules the whole region: the monsoon.",[DUNES,MAP],"wind",["sea","Swahili","monsoon"],"NEXT • RIDING THE MONSOON"),
seg("For now, one question. When a story is too dramatic to be true, but too famous to forget, how do we decide what really happened?",[SCROLL,DUNES],"fire",["dramatic","famous","happened"]),
]
H=["#UntoldHistory","#HistoricalMystery","#AncientEgypt","#Sahara","#HistoryDocumentary"]
R1=[
seg("Around 525 BCE, a Persian army of fifty thousand is said to have vanished in the Egyptian desert.",[ARMY,DUNES],"wind",["525","vanished"]),
seg("Herodotus wrote that a sandstorm buried them during their midday meal.",[STORM,CAMP],"fire",["Herodotus","buried"]),
seg("They had been sent by King Cambyses to attack the Siwa Oasis.",[CAMBYSES,SIWA],"wind",["Cambyses","Siwa"]),
seg("Nothing more was heard of them.",[DUNES,STORM],"fire",["nothing","heard"]),
seg("Explorers have searched for them for over a century.",[EXPLORERS,DUNES],"wind",["explorers","century"]),
seg("No confirmed trace has ever been found.",[ARCHAEOLOGIST,DUNES],"fire",["confirmed","trace"]),
seg("Some historians doubt it happened at all.",[SCHOL,SCROLL],"wind",["doubt"]),
seg("Herodotus is our only ancient source.",[HERODOTUS,SCROLL],"wind",["Herodotus","only"]),
seg("Full story in Season Four, Episode Three. Where did fifty thousand soldiers go?",[ARMY,DUNES],"fire",["fifty thousand","go"]),
]
R2=[
seg("What if Cambyses's lost army was not lost at all?",[ARMY,PETUBASTIS],"wind",["lost","army"]),
seg("In 2014, Egyptologist Olaf Kaper proposed a new theory.",[SCHOL,PETUBASTIS],"fire",["2014","Kaper"]),
seg("He linked it to an Egyptian rebel leader, Petubastis the Third.",[PETUBASTIS,EGYPT],"wind",["rebel","Petubastis"]),
seg("Kaper argued the army was defeated by rebels from the desert oases.",[PETUBASTIS,KHARGA],"fire",["defeated","oases"]),
seg("The Persians may have covered it up with the sandstorm story.",[STORM,CAMBYSES],"wind",["covered","sandstorm"]),
seg("It is an attractive idea, but still debated.",[SCHOL,MAP],"fire",["attractive","debated"]),
seg("History is often written by those with something to hide.",[SCROLL,SCHOL],"wind",["written","hide"]),
seg("No source from the time mentions the sandstorm.",[SCROLL,DUNES],"wind",["no source","sandstorm"]),
seg("That silence is a clue.",[SCHOL,DUNES],"fire",["silence","clue"]),
seg("Full story in Season Four, Episode Three. Sandstorm or cover-up?",[STORM,PETUBASTIS],"fire",["sandstorm","cover-up"]),
]
R3=[
seg("In 2009, two Italian twins said they had found the lost army of Cambyses.",[ARCHAEOLOGIST,BONES],"wind",["2009","twins"]),
seg("Angelo and Alfredo Castiglioni reported bronze weapons, arrowheads and human remains near Siwa.",[BONES,SIWA],"fire",["Castiglioni","Siwa"]),
seg("The world's media went wild.",[EXPLORERS,DUNES],"wind",["media","wild"]),
seg("But Egyptian authorities and many archaeologists rejected the claim.",[ARCHAEOLOGIST,SCHOL],"fire",["rejected","claim"]),
seg("The finds were never proven to be from the army.",[BONES,SCHOL],"wind",["proven","army"]),
seg("The research was not properly published.",[SCHOL,SCROLL],"fire",["published"]),
seg("The mystery remains open.",[DUNES,STORM],"wind",["mystery","open"]),
seg("Other searchers continue to look.",[EXPLORERS,DUNES],"fire",["searchers","look"]),
seg("The desert keeps its secrets.",[DUNES,STORM],"wind",["desert","secrets"]),
seg("Full story in Season Four, Episode Three. Why do we want this mystery solved so badly?",[DUNES,ARCHAEOLOGIST],"fire",["mystery","solved"]),
]
meta={
"EP":m(DATE,"EP","The Lost Army of Cambyses: 50,000 Soldiers Swallowed by the Sahara? | S04 EP03",
 "Herodotus wrote that around 525 BCE a Persian army sent by Cambyses II toward the Siwa Oasis was buried by a sandstorm. Was it a storm, thirst, an Egyptian revolt, or a story that grew in the telling? The search continues.\n\nAgainst the Odds • Season 4, Episode 3: The Caravan Swallowed by the Sand.\nDocumented: Herodotus's account. Debated: whether it happened, Olaf Kaper's rebellion theory (2014), and the Castiglioni claims (2009).\n\nWhen a story is too dramatic to be true but too famous to forget, how do we decide what happened?",H,
 "László Almásy searched for the army in 1933. Episode 4: Riding the Monsoon."),
"R1":m(DATE,"R1","Cambyses's Lost Army: The Persian Soldiers Who Vanished in the Desert | S04 EP03",
 "Herodotus's account of an army buried by sand.\nDocumented: Herodotus. Debated: whether it happened."+"\n\nWhere did fifty thousand soldiers go?",["#UntoldHistory","#HistoricalMystery","#AncientEgypt","#Persia"],
 "The army was heading for the Oracle of Amun at Siwa. Full story: S04 EP03."),
"R2":m(DATE,"R2","Was Cambyses's Lost Army Actually Defeated by Egyptian Rebels? | S04 EP03",
 "Olaf Kaper's 2014 theory about Petubastis III.\nDebated: academic interpretation."+"\n\nSandstorm or cover-up?",["#UntoldHistory","#HistoricalMystery","#AncientEgypt","#WhatReallyHappened"],
 "Kaper is an Egyptologist at Leiden University. Full story: S04 EP03."),
"R3":m(DATE,"R3","The 2009 Claim That Cambyses's Lost Army Had Been Found Near Siwa | S04 EP03",
 "The Castiglioni twins' discovery and why experts rejected it.\nDebated: unverified claim."+"\n\nWhy do we want this mystery solved so badly?",["#UntoldHistory","#HistoricalMystery","#AncientEgypt","#Archaeology"],
 "The finds were never proven to belong to the army. Full story: S04 EP03."),
}
write(D,TAG,"S04E03",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
