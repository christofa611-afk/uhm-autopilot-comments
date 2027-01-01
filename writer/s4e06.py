import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-09"; D="days/"+DATE; TAG="S04 • EP. 06"
CARRACK="large sixteenth century Portuguese carrack ship on stormy seas off the African coast, 1552, distant view"
STORM="huge storm waves battering a wooden ship near a rocky coast, dark sky, sixteenth century"
BEACH="wild coastline of KwaZulu-Natal with green hills meeting a sandy beach and rocks, waves"
WRECK="broken wooden ship timbers on a remote beach, sixteenth century, grey sky"
SURVIVORS="group of sixteenth century Portuguese survivors walking along a wild African coast, exhausted, distant view"
CAPTAIN="sixteenth century Portuguese nobleman captain with a beard, worried, on a beach"
LEONOR="sixteenth century Portuguese noblewoman in a travel cloak walking on a wild coast, determined"
RIVER="wide river mouth on the southern African coast with reeds and hills, crossing point"
HILLS="rolling green hills of the Pondoland coast, mist"
CHIEF="sixteenth century Nguni chief with attendants in a village of beehive huts, southern Africa"
VILLAGE="sixteenth century southern African village of beehive grass huts and cattle enclosures"
DELAGOA="Delagoa Bay, Maputo Bay, with calm water and mangroves, Mozambique, sixteenth century"
MOZAMBIQUE="Island of Mozambique with a Portuguese fortress, sixteenth century"
BOOK="sixteenth century Portuguese printed pamphlet of a shipwreck narrative, close up, candlelight"
CAMOES="sixteenth century Portuguese poet with one eye writing an epic poem by candlelight"
CARGO="chests of pepper and spices in the hold of a sixteenth century ship"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
CAMP="survivors' camp on a beach at night with a small fire, sixteenth century, distant view"
MAP="sixteenth century Portuguese map of the southern African coast, candlelight"
EP=[
seg("In June 1552, a Portuguese ship packed with pepper and riches broke apart in a storm off the coast of southern Africa. Around five hundred people reached the shore alive. The nearest Portuguese post was hundreds of kilometres away. They decided to walk.",[CARRACK,BEACH],"wind",["1552","five hundred","walk"]),
seg("Months later, only about two dozen of them arrived. What happened in between became one of the most famous survival stories of the sixteenth century, and a lesson in the decisions that kill, and the decisions that save.",[SURVIVORS,BOOK],"fire",["two dozen","survival","decisions"]),
seg("Last episode, Zheng He's fleet sailed the Indian Ocean in safety and grandeur. This is the other side of ocean travel: what happens when everything goes wrong.",[STORM,MAP],"fire",["Zheng He","ocean","wrong"],"ACT ONE • THE WRECK"),
seg("The ship was the São João, a great carrack returning from India to Lisbon. Its captain was Manuel de Sousa Sepúlveda, a nobleman travelling with his wife, Leonor de Sá, and their young children.",[CARRACK,CAPTAIN],"wind",["São João","Sepúlveda","Leonor"]),
seg("Our source is a Portuguese narrative published soon afterwards, based on survivors' accounts. Such shipwreck stories became hugely popular in Portugal and were later collected as the Tragic History of the Sea.",[BOOK,SCHOL],"fire",["narrative","survivors","Tragic History"]),
seg("The São João was overloaded with cargo and delayed in leaving India, which meant it reached the Cape late in the season, into the storms of the southern winter.",[CARGO,STORM],"wind",["overloaded","delayed","winter"]),
seg("Notice the first decision. Greed and delay. Overloading and sailing late were common, and they sank many Portuguese ships.",[CARGO,SCHOL],"fire",["greed","delay","common"]),
seg("Battered by storms, its masts and rudder broken, the ship was driven toward the coast and ran aground near what is now the border of the Eastern Cape and KwaZulu-Natal in South Africa.",[STORM,WRECK],"wind",["battered","aground","KwaZulu-Natal"]),
seg("The survivors camped on the beach for some days, salvaging what they could. Then came the big decision: wait for rescue, or walk north to the Portuguese trading post at Delagoa Bay, near present-day Maputo.",[CAMP,MAP],"fire",["camped","rescue","Delagoa"],"ACT TWO • THE DECISION"),
seg("No ship was likely to pass that wild coast. Waiting meant slowly running out of food. So they chose to walk, a journey of several hundred kilometres through unknown country.",[BEACH,HILLS],"wind",["no ship","food","unknown"]),
seg("Before leaving, they built a small defensive enclosure on the beach and tried to salvage food and weapons from the wreck. Some argued for building a small boat from the timbers. That idea was abandoned.",[CAMP,WRECK],"wind",["enclosure","boat","abandoned"]),
seg("They set out as one large group: nobles, sailors, soldiers, servants and enslaved people, with the captain's family carried in a litter at times.",[SURVIVORS,LEONOR],"fire",["large group","nobles","litter"]),
seg("The terrain was brutal: steep hills, thick bush, and many river mouths to cross. They had little food and could not carry much.",[HILLS,RIVER],"wind",["terrain","rivers","little"]),
seg("And here is a key factor. They were walking through land belonging to Nguni-speaking peoples, with their own chiefs, villages and cattle. The survivors depended on trading with them for food.",[VILLAGE,CHIEF],"fire",["Nguni","chiefs","food"]),
seg("Some encounters were peaceful, with food exchanged for metal and cloth. Others turned tense, especially when the Portuguese seemed threatening or tried to take food.",[CHIEF,SURVIVORS],"wind",["peaceful","tense","threatening"]),
seg("As the weeks passed, the group began to break apart. The narrative describes the weak and sick unable to keep pace, and the terrible choice of whether to wait for them or go on.",[SURVIVORS,HILLS],"fire",["weeks","break","choice"],"ACT THREE • STAY TOGETHER OR SPLIT"),
seg("This is the core dilemma of this story. Staying together offered protection and shared resources. But a large group moved slowly and needed more food. Splitting up could save the fastest, and doom the rest.",[SURVIVORS,CAMP],"wind",["dilemma","together","splitting"]),
seg("Eventually the group did split. Some went inland. Some stayed with the captain. Many were lost along the way, to hunger, exhaustion and conflict.",[HILLS,RIVER],"fire",["split","inland","lost"]),
seg("Near Delagoa Bay, the captain's party met a local ruler who persuaded them to give up their weapons in exchange for protection and food. It was a fateful decision. Without their weapons, they were robbed of everything they had.",[DELAGOA,CHIEF],"wind",["ruler","weapons","robbed"]),
seg("The narrative says Leonor de Sá refused to go on. Ashamed and exhausted, she stayed in the bush with her children. Sepúlveda, devastated, walked into the forest and was never seen again.",[LEONOR,HILLS],"fire",["Leonor","exhausted","never"]),
seg("In the end, around twenty-five survivors reached safety and were taken by ship to the island of Mozambique. Months of walking, from five hundred to about two dozen.",[MOZAMBIQUE,SURVIVORS],"wind",["twenty-five","Mozambique","months"],"ACT FOUR • WHAT IT TEACHES"),
seg("The tragedy of Leonor became the emotional centre of the story in Portugal, retold for centuries in books, poems and plays.",[LEONOR,BOOK],"wind",["Leonor","centuries","plays"]),
seg("Historians read the story critically. It was written from the Portuguese point of view, and the Africans in it are often portrayed through fear and prejudice. In reality, local communities were responding to armed strangers on their land.",[SCHOL,VILLAGE],"fire",["critically","prejudice","strangers"]),
seg("The survivors who lived were often those who adapted: learning to trade, accepting local help, and moving with people who knew the land. Some later shipwreck survivors lived among local communities for years.",[VILLAGE,SURVIVORS],"wind",["adapted","help","years"]),
seg("The story so moved Portugal that the great poet Luís de Camões wrote about it in his epic The Lusiads. Sepúlveda and Leonor became tragic legends.",[CAMOES,BOOK],"fire",["Camões","Lusiads","legends"]),
seg("The survival lesson is not simple. Their biggest mistakes may have been made before the wreck, in India, when the ship was overloaded and sent out late. On land, cooperation with local people mattered more than weapons.",[CARGO,VILLAGE],"fire",["mistakes","overloaded","cooperation"]),
seg("Next episode, we go back to the moment Europeans first rounded this dangerous coast. In 1488, Bartolomeu Dias faced a crew ready to mutiny at the edge of the known world. Turn back, or push on?",[STORM,MAP],"wind",["1488","Dias","mutiny"],"NEXT • THE CAPE OF STORMS"),
seg("For now, one question. If you were shipwrecked with five hundred people on an unknown coast, would you stay together, or split up?",[SURVIVORS,BEACH],"fire",["shipwrecked","together","split"]),
]
H=["#UntoldHistory","#AfricanHistory","#Shipwreck","#Survival","#HistoryDocumentary"]
R1=[
seg("In 1552, around five hundred shipwreck survivors began walking along the coast of southern Africa.",[SURVIVORS,BEACH],"wind",["1552","walking"]),
seg("Their ship, the São João, had broken apart in a storm.",[STORM,WRECK],"fire",["São João","storm"]),
seg("The nearest Portuguese post was hundreds of kilometres north.",[MAP,DELAGOA],"wind",["hundreds","north"]),
seg("They faced rivers, hills and hunger, and depended on local communities for food.",[RIVER,VILLAGE],"fire",["rivers","hunger"]),
seg("As weeks passed, the group split apart.",[SURVIVORS,HILLS],"wind",["weeks","split"]),
seg("Only around twenty-five reached safety.",[MOZAMBIQUE,SURVIVORS],"fire",["twenty-five","safety"]),
seg("Five hundred set out.",[SURVIVORS,BEACH],"wind",["five hundred"]),
seg("The captain and his family were among those lost.",[CAPTAIN,LEONOR],"fire",["captain","lost"]),
seg("Their story became a legend in Portugal.",[BOOK,LEONOR],"wind",["legend","Portugal"]),
seg("Full story in Season Four, Episode Six. Would you stay together or split up?",[SURVIVORS,CAMP],"fire",["together","split"]),
]
R2=[
seg("Why did so many Portuguese ships sink off southern Africa?",[STORM,CARRACK],"wind",["Portuguese","sink"]),
seg("One reason was greed.",[CARGO,SCHOL],"fire",["greed"]),
seg("Returning from India, ships were often overloaded with pepper and goods.",[CARGO,CARRACK],"wind",["overloaded","pepper"]),
seg("Delays meant they reached the Cape late, in the southern winter storms.",[STORM,MAP],"fire",["delays","winter"]),
seg("The São João, wrecked in 1552, was one of them.",[WRECK,BEACH],"wind",["São João","1552"]),
seg("Shipwreck narratives became bestsellers in Portugal.",[BOOK,SCHOL],"fire",["narratives","bestsellers"]),
seg("Yet ships kept sailing overloaded and late.",[CARRACK,CARGO],"wind",["overloaded","late"]),
seg("Many were collected in the Tragic History of the Sea.",[BOOK,SCHOL],"wind",["collected","Tragic"]),
seg("The lessons were written down, and ignored.",[BOOK,CARRACK],"fire",["written","ignored"]),
seg("Full story in Season Four, Episode Six. Why don't we learn from disasters?",[WRECK,SCHOL],"fire",["learn","disasters"]),
]
R3=[
seg("A famous Portuguese shipwreck story has another side.",[BOOK,VILLAGE],"wind",["shipwreck","side"]),
seg("In 1552, survivors of the São João walked through lands of Nguni-speaking peoples.",[SURVIVORS,VILLAGE],"fire",["Nguni","lands"]),
seg("Portuguese writers often described them with fear and prejudice.",[BOOK,SCHOL],"wind",["fear","prejudice"]),
seg("But local communities were facing armed strangers on their land.",[CHIEF,SURVIVORS],"fire",["armed","strangers"]),
seg("Many traded food with the survivors.",[VILLAGE,CHIEF],"wind",["traded","food"]),
seg("Survivors who adapted and accepted local help often lived.",[VILLAGE,SURVIVORS],"fire",["adapted","lived"]),
seg("Every survival story has more than one point of view.",[SCHOL,BOOK],"wind",["story","view"]),
seg("Some later survivors lived among local communities for years.",[VILLAGE,CHIEF],"fire",["survivors","years"]),
seg("Full story in Season Four, Episode Six. Who were the real strangers on that coast?",[BEACH,VILLAGE],"fire",["strangers","coast"]),
]
meta={
"EP":m(DATE,"EP","The São João Shipwreck of 1552: 500 Survivors and the Long Walk North | S04 EP06",
 "In 1552 the overloaded Portuguese carrack São João wrecked off southern Africa. About 500 survivors walked north toward Delagoa Bay through Nguni lands. Divided, hungry and lost, only around 25 reached safety.\n\nAgainst the Odds • Season 4, Episode 6: The São João Wreck.\nDocumented: the Portuguese narrative of the wreck, later in the Tragic History of the Sea. Read critically: it reflects Portuguese prejudice.\n\nShipwrecked with 500 people on an unknown coast, would you stay together or split up?",H,
 "Camões wrote about Sepúlveda and Leonor in The Lusiads. Episode 7: Bartolomeu Dias and the Cape of Storms."),
"R1":m(DATE,"R1","São João, 1552: 500 Shipwreck Survivors Walked North. About 25 Arrived | S04 EP06",
 "The long walk along South Africa's coast.\nDocumented: survivors' narrative."+"\n\nWould you stay together or split up?",["#UntoldHistory","#Shipwreck","#SouthAfrica","#Survival"],
 "The survivors aimed for Delagoa Bay, near present-day Maputo. Full story: S04 EP06."),
"R2":m(DATE,"R2","Why So Many Portuguese Ships Sank Off Southern Africa in the 1500s | S04 EP06",
 "Overloading, delay and winter storms.\nDocumented: the Tragic History of the Sea."+"\n\nWhy don't we learn from disasters?",["#UntoldHistory","#Shipwreck","#Portugal","#MaritimeHistory"],
 "Shipwreck narratives were bestsellers in Portugal. Full story: S04 EP06."),
"R3":m(DATE,"R3","The Other Side of the São João Shipwreck Story: Nguni Communities | S04 EP06",
 "Reading a colonial survival story critically.\nDocumented: narrative and historical scholarship."+"\n\nWho were the real strangers on that coast?",["#UntoldHistory","#AfricanHistory","#SouthAfrica","#WhatReallyHappened"],
 "Some later shipwreck survivors lived among local communities for years. Full story: S04 EP06."),
}
write(D,TAG,"S04E06",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
