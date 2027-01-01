import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-20"; D="days/"+DATE; TAG="S02 • EP. 14"
ENCL="aerial view of the Great Enclosure of Great Zimbabwe, elliptical stone walls among green trees"
TOWER="conical stone tower inside the Great Enclosure at Great Zimbabwe, morning light"
HILL="Hill Complex of Great Zimbabwe, stone walls built among huge granite boulders on a hilltop, morning mist"
BIRD="carved soapstone bird sculpture on a stone pillar, Great Zimbabwe, museum light"
MAUCH="nineteenth century German explorer with a beard and pith helmet sketching stone ruins in Africa, 1871"
BENT="Victorian English archaeologist in a tweed suit digging in stone ruins, 1891"
HALL="Victorian era man directing workers to dig away deep soil layers inside stone ruins, 1902"
CATON="1920s British woman archaeologist in a sun hat examining pottery in a trench, 1929"
RANDALL="1950s archaeologist kneeling in a trench with measuring tape at stone ruins"
OFFICE="1970s government office with a censor stamping documents, dim light, Rhodesia era"
SHEBA="romantic Victorian painting style of the Queen of Sheba with gold and jewels, imagined"
POTTERY="fragments of southern African pottery and iron tools laid out on a cloth, archaeological finds"
SHONA="Shona elders sitting together near the stone walls of Great Zimbabwe, respectful, present day"
FLAG="the flag of Zimbabwe flying with the Zimbabwe bird emblem, blue sky"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
CROWD="busy medieval southern African town with round houses, smoke and people, below stone walls"
MASONS="medieval southern African masons fitting granite blocks into a curved wall, no mortar"
TOURISTS="visitors walking through the narrow passage of the Great Enclosure, present day"
EP=[
seg("For nearly a century, people were told that Africans could not have built Great Zimbabwe. Explorers said so. Archaeologists said so. A government made it official policy to say so.",[ENCL,OFFICE],"wind",["century","could not","policy"]),
seg("Every one of them was wrong. And the evidence was there from the start.",[ENCL,POTTERY],"fire",["wrong","evidence","start"]),
seg("This is our Season Two finale. We began with a city without mortar. Now we answer the question at its heart: who built Great Zimbabwe, and why did so many people insist it was someone else?",[MASONS,HILL],"fire",["finale","built","insist"],"ACT ONE • THE MYTH IS BORN"),
seg("In 1871, a German geologist named Karl Mauch reached the ruins. He had heard rumours of a lost city of gold, and he arrived expecting to find something biblical.",[MAUCH,ENCL],"wind",["1871","Mauch","biblical"]),
seg("He found a beam of wood in a doorway and decided it smelled like cedar. From that, he concluded it came from Lebanon, and that the site was a copy of the Queen of Sheba's palace.",[MAUCH,SHEBA],"fire",["cedar","Lebanon","Sheba"]),
seg("It was not cedar. It was local wood. But the story spread, because it fit what many Europeans of the time wanted to believe.",[MAUCH,SCHOL],"wind",["local","spread","believe"]),
seg("In 1890, Cecil Rhodes's British South Africa Company colonised the region. The new colony was named Rhodesia. And Great Zimbabwe became politically useful.",[ENCL,OFFICE],"fire",["1890","Rhodes","useful"]),
seg("If the great stone city had been built by ancient foreigners, then the colonisers could present themselves as the heirs of a lost civilisation, not as invaders.",[SHEBA,ENCL],"wind",["foreigners","heirs","invaders"]),
seg("In 1891, the Englishman Theodore Bent excavated at the site. He found African pottery and iron tools, but still argued the builders were foreign, perhaps Phoenicians or Arabs.",[BENT,POTTERY],"fire",["1891","Bent","Phoenicians"],"ACT TWO • THE DAMAGE"),
seg("Then came Richard Hall, appointed curator in 1902. He dug away enormous amounts of soil and deposits inside the enclosures, looking for evidence of ancient foreigners.",[HALL,ENCL],"wind",["Hall","1902","dug"]),
seg("Those layers were exactly the evidence of African daily life: pottery, hearths, and remains. Hall threw much of it away. It was one of the most destructive excavations in African archaeology.",[HALL,POTTERY],"fire",["layers","threw","destructive"]),
seg("Treasure hunters had already looted gold objects from the site and from other ruins. Much of what could have told the story was gone before trained archaeologists arrived.",[HALL,HILL],"wind",["treasure","looted","gone"]),
seg("In 1905, the archaeologist David Randall-MacIver studied the site with proper methods. He concluded that it was medieval and African. Many settlers refused to accept it.",[RANDALL,POTTERY],"fire",["1905","Randall-MacIver","refused"],"ACT THREE • THE TRUTH"),
seg("In 1929, Gertrude Caton-Thompson led a careful excavation. She found that every artefact pointed to African builders, from the Bantu-speaking ancestors of today's Shona people.",[CATON,POTTERY],"wind",["1929","Caton-Thompson","Shona"]),
seg("Her conclusion was clear and well supported. And the colonial establishment still pushed back. Some critics accused her of bias.",[CATON,OFFICE],"fire",["clear","pushed","bias"]),
seg("After 1965, when Rhodesia's white-minority government declared independence from Britain, the pressure grew stronger. Official guidebooks were told to be vague about who built the site.",[OFFICE,TOURISTS],"wind",["1965","minority","vague"]),
seg("Some archaeologists who said plainly that Africans built Great Zimbabwe faced pressure, and some left the country. Paul Sinclair, a Swedish archaeologist working there in the 1970s, later described being warned about what he could say.",[RANDALL,OFFICE],"fire",["pressure","Sinclair","warned"]),
seg("Sinclair said he was told to be extremely careful about what he said to the press about the builders. That was in the 1970s, not the 1870s.",[OFFICE,RANDALL],"wind",["careful","press","1970s"]),
seg("Think about that. Not lack of evidence. Censorship of evidence, because the truth was politically inconvenient.",[OFFICE,SCHOL],"fire",["censorship","truth","inconvenient"]),
seg("Today, the evidence is overwhelming. Radiocarbon dating, pottery styles, building techniques, and oral traditions all point the same way. Great Zimbabwe was built between roughly the eleventh and fifteenth centuries by ancestors of the Shona.",[POTTERY,SHONA],"wind",["radiocarbon","overwhelming","Shona"],"ACT FOUR • THE NAME"),
seg("Everything we have seen this season connects. The Mapungubwe kingdom before it. The gold trade through Kilwa. The tower and the soapstone birds. Mutapa, Khami and the Rozvi after it.",[BIRD,TOWER],"fire",["Mapungubwe","Kilwa","Rozvi"]),
seg("In 1980, when the country won independence, it took its name from the ruins. Zimbabwe, from the Shona for houses of stone. The soapstone bird became the national emblem, on the flag.",[FLAG,BIRD],"wind",["1980","houses","emblem"]),
seg("The site that colonisers tried to take became the symbol of the nation that replaced them.",[FLAG,ENCL],"fire",["colonisers","symbol","nation"]),
seg("Visitors who walk the narrow passage beside the Great Enclosure today are walking where masons, kings and traders walked eight centuries ago. Their story finally belongs to them again.",[TOURISTS,MASONS],"wind",["passage","centuries","belongs"]),
seg("And that is the deepest lesson of this season. History is not only what happened. It is also who is allowed to tell it.",[SHONA,SCHOL],"fire",["lesson","happened","allowed"]),
seg("Next season, we turn to one of history's most important and hardest questions: how did the Atlantic slave trade begin? Not through its brutality, but through the treaties, the money and the decisions that built it, and the people who resisted.",[SCHOL,ENCL],"wind",["Atlantic","treaties","resisted"],"NEXT SEASON • THE CONTRACT"),
seg("For now, one last question. If evidence can be hidden for a century, what other parts of history are still waiting to be returned to the people who made them?",[ENCL,SHONA],"fire",["hidden","century","returned"]),
]
adds=[(6,seg("Mauch even wrote that the builders could not have been local people. He never asked the people living around the site, whose ancestors had built it.",[MAUCH,SHONA],"wind",["builders","asked","ancestors"])),
(13,seg("Hall also claimed that later African occupants had been squatters who had nothing to do with the original builders. The archaeology says the opposite.",[HALL,CROWD],"fire",["squatters","opposite","archaeology"])),
(19,seg("Some guidebooks of the period suggested the builders might have been from anywhere: Arabia, India, Egypt. Anywhere except the people who lived there.",[TOURISTS,SHEBA],"wind",["guidebooks","anywhere","except"])),
(24,seg("Shona oral traditions had kept the memory all along. The descendants of the builders never needed a European to tell them who built it.",[SHONA,HILL],"fire",["oral","descendants","never"])),
(28,seg("Today, Great Zimbabwe is a UNESCO World Heritage Site, managed by Zimbabwean archaeologists, and still a sacred place for many.",[TOURISTS,ENCL],"wind",["UNESCO","Zimbabwean","sacred"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("In 1871, an explorer smelled a wooden beam at Great Zimbabwe and invented a myth.",[MAUCH,ENCL],"wind",["1871","beam","myth"]),
seg("Karl Mauch decided the wood was cedar from Lebanon.",[MAUCH,SHEBA],"fire",["Mauch","cedar"]),
seg("So, he concluded, the site must copy the Queen of Sheba's palace.",[SHEBA,ENCL],"wind",["Sheba","palace"]),
seg("The wood was local. The idea was false.",[POTTERY,SCHOL],"fire",["local","false"]),
seg("But the story spread, because colonisers found it useful.",[OFFICE,ENCL],"wind",["spread","useful"]),
seg("It let them claim to be heirs of a lost civilisation, not invaders.",[SHEBA,OFFICE],"fire",["heirs","invaders"]),
seg("Great Zimbabwe was built by ancestors of the Shona.",[MASONS,SHONA],"wind",["ancestors","Shona"]),
seg("Full story in the Season Two finale. How many myths start with one bad guess?",[MAUCH,SCHOL],"fire",["myths","guess"]),
]
R2=[
seg("Under white-minority rule, Rhodesia's government pressured people to be vague about who built Great Zimbabwe.",[OFFICE,ENCL],"wind",["Rhodesia","vague"]),
seg("Official guidebooks avoided saying Africans built it.",[TOURISTS,OFFICE],"fire",["guidebooks","avoided"]),
seg("Archaeologists who said so plainly faced pressure, and some left.",[RANDALL,OFFICE],"wind",["pressure","left"]),
seg("Yet the evidence had been clear since at least 1929.",[CATON,POTTERY],"fire",["evidence","1929"]),
seg("Not missing evidence. Censored evidence.",[OFFICE,SCHOL],"wind",["missing","censored"]),
seg("In 1980, the new nation took its name from the ruins: Zimbabwe, houses of stone.",[FLAG,ENCL],"fire",["1980","stone"]),
seg("The truth outlasted the lie.",[ENCL,SHONA],"wind",["truth","outlasted"]),
seg("Gertrude Caton-Thompson's careful excavation found every artefact pointed to African builders.",[CATON,POTTERY],"wind",["Caton-Thompson","artefact"]),
seg("Full story in the Season Two finale. Can a government really hide history?",[OFFICE,ENCL],"fire",["government","hide"]),
]
R3=[
seg("In 1902, a curator at Great Zimbabwe threw away the evidence he was looking for.",[HALL,ENCL],"wind",["1902","threw"]),
seg("Richard Hall dug away deep layers inside the enclosures, searching for ancient foreigners.",[HALL,POTTERY],"fire",["Hall","layers"]),
seg("Those layers held pottery, hearths and traces of African daily life.",[POTTERY,CROWD],"wind",["pottery","daily"]),
seg("Much of it was discarded.",[HALL,HILL],"fire",["discarded"]),
seg("Archaeologists now call it one of the most destructive excavations in Africa.",[SCHOL,ENCL],"wind",["destructive","excavations"]),
seg("Even so, later studies proved the builders were African.",[CATON,SHONA],"fire",["proved","African"]),
seg("The ancestors of the Shona built it.",[MASONS,SHONA],"wind",["ancestors","Shona"]),
seg("Treasure hunters had already looted gold objects before him.",[HILL,HALL],"fire",["treasure","looted"]),
seg("Full story in the Season Two finale. What did we lose forever in those layers?",[HALL,POTTERY],"fire",["lose","layers"]),
]
H=["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#MythBusting","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Who Built Great Zimbabwe? The Colonial Lie That Lasted a Century | S02 EP14",
 "From Karl Mauch's 1871 'cedar beam' to Rhodesia's censored guidebooks, colonisers insisted Great Zimbabwe was built by foreigners. The evidence always said otherwise: it was built by ancestors of the Shona, and in 1980 it gave the nation its name.\n\nThe Stone City • Season 2, Episode 14 (Finale): Who Built Great Zimbabwe?\nDocumented: Randall-MacIver (1905) and Caton-Thompson (1929) excavations; political pressure under Rhodesian rule.\n\nIf evidence can be hidden for a century, what other history is still waiting to be returned?",H,
 "Zimbabwe means houses of stone in Shona. Season 3, The Contract, starts tomorrow: how the Atlantic slave trade began, told through treaties, money and resistance."),
"R1":m(DATE,"R1","Karl Mauch's Cedar Beam: The Guess That Created the Great Zimbabwe Myth | S02 EP14",
 "How one false guess in 1871 fed a colonial myth.\nDocumented: Mauch's own account."+"\n\nHow many myths start with one bad guess?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#MythBusting"],
 "The beam was local wood, not cedar from Lebanon. Full story: S02 EP14."),
"R2":m(DATE,"R2","How Rhodesia Pressured Archaeologists to Hide Who Built Great Zimbabwe | S02 EP14",
 "Censorship of archaeology under white-minority rule.\nDocumented: accounts by archaeologists of the period."+"\n\nCan a government really hide history?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#WhatReallyHappened"],
 "In 1980 the country took the name Zimbabwe from the ruins. Full story: S02 EP14."),
"R3":m(DATE,"R3","The 1902 Dig That Threw Away Great Zimbabwe's Best Evidence | S02 EP14",
 "Richard Hall's destructive excavation.\nDocumented: archaeological history of the site."+"\n\nWhat did we lose forever in those layers?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#Archaeology"],
 "Later excavations still proved the builders were African. Full story: S02 EP14."),
}
write(D,TAG,"S02E14",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
