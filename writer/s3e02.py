import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-22"; D="days/"+DATE; TAG="S03 • EP. 02"
POPE="fifteenth century Pope in white and red robes seated on a throne in a Renaissance hall, cardinals around him"
BULL="medieval papal bull document with a lead seal hanging from a cord, Latin script, close up"
SEAL="lead papal seal stamped with the faces of Saint Peter and Saint Paul, close up"
VATICAN="fifteenth century Rome with Saint Peter's old basilica, evening light"
KING="fifteenth century Portuguese king Afonso V in armour and royal robes, throne room"
ENVOY="Portuguese envoy kneeling before the Pope presenting a letter, Renaissance hall"
CONST="walls of Constantinople at dusk with Ottoman cannons in the distance, 1453"
CASTILE="fifteenth century Spanish royal court of Castile, nobles arguing over a map"
CANARY="volcanic coast of the Canary Islands with a fifteenth century ship offshore"
MAP="fifteenth century portolan chart of the African Atlantic coast, candlelight"
CARAVEL="fifteenth century Portuguese caravel with lateen sails at sea, distant view"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
LAWYER="medieval canon lawyers studying large books in a library, candlelight"
TORDESILLAS="Treaty of Tordesillas 1494, Spanish and Portuguese diplomats signing a document over a world map"
ARCHIVE="Vatican archive shelves with old bound volumes and documents, dim light"
INDIG="present day Indigenous leaders and scholars at a conference table discussing documents"
CHURCH="fifteenth century Portuguese church interior with candles"
EP=[
seg("In 1452, a Pope signed a document that gave a European king permission to conquer non-Christians and reduce them to perpetual servitude. It was written in Latin, sealed in lead, and it changed the world.",[BULL,POPE],"wind",["1452","permission","servitude"]),
seg("Last episode, we saw the 1444 landing at Lagos, where a chronicler wept and then justified what he saw. Now that justification gets the highest authority in Christian Europe.",[CHURCH,BULL],"fire",["Lagos","justification","authority"]),
seg("To understand why, we need to understand what a papal bull was, and why Portugal wanted one so badly.",[SEAL,KING],"fire",["papal","bull","Portugal"],"ACT ONE • THE DOCUMENTS"),
seg("A papal bull is a formal decree issued by the Pope, named after the bulla, the lead seal attached to it. In medieval Europe, Catholic kings treated these documents as carrying the authority of God.",[BULL,SEAL],"wind",["decree","bulla","authority"]),
seg("Portugal and Castile were rivals at sea. Both wanted the Atlantic islands and the African coast. Castile claimed the Canary Islands, Portugal wanted to keep the coast of Guinea for itself.",[CASTILE,CANARY],"fire",["rivals","Canary","Guinea"]),
seg("A papal grant could settle that rivalry. It could give one kingdom exclusive rights, backed by the threat of excommunication for anyone who interfered.",[POPE,MAP],"wind",["grant","exclusive","excommunication"]),
seg("Portugal had asked for such grants before. Its envoys in Rome worked hard, presenting the African voyages as a holy campaign against Islam that deserved the Church's blessing.",[ENVOY,VATICAN],"fire",["envoys","holy","blessing"]),
seg("In June 1452, Pope Nicholas the Fifth issued the bull Dum Diversas to King Afonso the Fifth of Portugal.",[POPE,KING],"fire",["1452","Nicholas","Dum Diversas"],"ACT TWO • DUM DIVERSAS"),
seg("Its language is direct. It authorised the king to invade, conquer and subdue Saracens, pagans and other enemies of Christ, to take their lands and goods, and to reduce them to perpetual servitude.",[BULL,CARAVEL],"wind",["invade","subdue","perpetual"]),
seg("Context matters. Christian Europe felt under threat. The Ottoman Empire was advancing, and in 1453, a year later, Constantinople would fall.",[CONST,POPE],"fire",["threat","Ottoman","1453"]),
seg("The bull was framed as part of a crusade against Muslim powers. But its words were broad enough to cover almost any non-Christian people the Portuguese met.",[BULL,MAP],"wind",["crusade","broad","non-Christian"]),
seg("Imagine how this looked from Lisbon. The king held a document, sealed in Rome, that declared his ships' raids and trades a holy work. Any doubt a captain felt now had an answer from the highest authority he knew.",[KING,BULL],"wind",["Lisbon","holy","answer"]),
seg("Three years later, in January 1455, the same Pope issued a longer and even more important bull: Romanus Pontifex.",[POPE,BULL],"fire",["1455","Romanus","Pontifex"],"ACT THREE • ROMANUS PONTIFEX"),
seg("Romanus Pontifex praised Prince Henry's voyages, and it mentioned the people already being brought from Guinea to Portugal, presenting their conversion as a good outcome.",[BULL,CHURCH],"wind",["praised","Guinea","conversion"]),
seg("Then it granted Portugal exclusive rights to the African coast south of Cape Bojador, and to trade, navigation and conquest there. Other Christians were forbidden to enter without Portuguese permission.",[MAP,CARAVEL],"fire",["exclusive","Bojador","forbidden"]),
seg("In effect, the Pope gave Portugal a monopoly. Not just over trade, but a religious licence to treat African lands as Portugal's to claim.",[KING,MAP],"wind",["monopoly","licence","claim"]),
seg("A third bull, Inter Caetera of 1456, confirmed the rights and gave Portugal's Order of Christ spiritual authority over the new lands. Prince Henry led that order.",[BULL,LAWYER],"fire",["1456","Inter Caetera","Order"]),
seg("And now imagine how it looked from the African coast. People there had never heard of the Pope, never agreed to his authority, and had no say in a decision that claimed their lands for a distant king.",[MAP,CARAVEL],"fire",["coast","never","claimed"]),
seg("Why do these documents matter so much? Because they turned commercial interest into a sacred duty. Merchants could profit and feel righteous at the same time.",[SCHOL,BULL],"fire",["sacred","duty","righteous"],"ACT FOUR • THE LONG SHADOW"),
seg("And they set a pattern. In 1493, after Columbus, a different Pope issued bulls dividing new lands between Spain and Portugal. The 1494 Treaty of Tordesillas drew a line across the world.",[TORDESILLAS,MAP],"wind",["1493","Columbus","Tordesillas"]),
seg("Historians and legal scholars connect these bulls to what is called the Doctrine of Discovery, the idea that Christian nations could claim lands of non-Christian peoples.",[LAWYER,ARCHIVE],"fire",["scholars","Doctrine","Discovery"]),
seg("That doctrine was later cited in colonial law, including a well known 1823 United States Supreme Court case, Johnson versus McIntosh, about Native American land.",[LAWYER,SCHOL],"wind",["colonial","1823","Native"]),
seg("In 2023, the Vatican issued a statement formally repudiating the Doctrine of Discovery, saying the papal documents had been manipulated for political purposes and did not reflect Catholic teaching. Many Indigenous groups welcomed the step, while asking for more.",[ARCHIVE,INDIG],"fire",["2023","repudiating","Indigenous"]),
seg("So a few pages of Latin from the 1450s are still debated today. That is how powerful a document can be.",[BULL,SCHOL],"wind",["Latin","debated","powerful"]),
seg("It is worth remembering that the bulls did not create greed or conquest. They gave both a respectable face, and made it easier for ordinary people to accept what was happening.",[SCHOL,CHURCH],"wind",["greed","respectable","accept"]),
seg("But permission is one thing. Building a business is another. Portugal needed somewhere to trade, to store goods, and to defend its monopoly on the coast.",[MAP,CARAVEL],"fire",["permission","business","monopoly"]),
seg("Next episode, a fortress rises on the Gold Coast, Elmina, built in 1482, not by conquest, but by negotiation with a local ruler who had his doubts.",[CARAVEL,MAP],"wind",["fortress","Elmina","negotiation"],"NEXT • ELMINA, 1482"),
seg("For now, one question. When religion is used to license profit, who is really speaking, the faith or the money?",[BULL,POPE],"fire",["religion","license","money"]),
]
adds=[(5,seg("Our sources here are unusually solid. The texts of the bulls survive, and you can read them in translation today.",[ARCHIVE,BULL],"fire",["sources","texts","translation"])),
(12,seg("Notice the phrase perpetual servitude. It did not just permit capture. It suggested that servitude could be permanent, passed on, and blessed.",[BULL,LAWYER],"fire",["perpetual","permanent","blessed"])),
(19,seg("Portuguese kings used the bulls in diplomacy for decades, showing them to rivals as proof of their rights.",[KING,ENVOY],"wind",["diplomacy","decades","proof"])),
(25,seg("Not everyone in the Church agreed with how these ideas were used. Later, figures like the Spanish friar Bartolomé de las Casas argued strongly for the rights of Indigenous peoples in the Americas.",[CHURCH,SCHOL],"wind",["agreed","Las Casas","rights"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("In 1452, a Pope gave a king permission to reduce non-Christians to perpetual servitude.",[POPE,BULL],"wind",["1452","perpetual"]),
seg("The document was called Dum Diversas, issued by Pope Nicholas the Fifth.",[BULL,SEAL],"fire",["Dum Diversas","Nicholas"]),
seg("It went to King Afonso the Fifth of Portugal.",[KING,ENVOY],"wind",["Afonso","Portugal"]),
seg("It authorised him to conquer and subdue enemies of Christ and take their lands.",[BULL,MAP],"fire",["conquer","lands"]),
seg("It was framed as a crusade, but its words reached far wider.",[CONST,BULL],"wind",["crusade","wider"]),
seg("Historians link it to the early Atlantic slave trade.",[SCHOL,CARAVEL],"fire",["Historians","Atlantic"]),
seg("The text survives, and you can read it today.",[ARCHIVE,BULL],"wind",["survives","today"]),
seg("Full story in Season Three, Episode Two. Can a document change the course of history?",[BULL,POPE],"fire",["document","history"]),
]
R2=[
seg("In 1823, the United States Supreme Court cited an idea that began with papal documents of the 1450s.",[LAWYER,BULL],"wind",["1823","1450s"]),
seg("It is called the Doctrine of Discovery.",[ARCHIVE,LAWYER],"fire",["Doctrine","Discovery"]),
seg("It held that Christian nations could claim lands of non-Christian peoples.",[MAP,BULL],"wind",["Christian","claim"]),
seg("The case, Johnson versus McIntosh, concerned Native American land.",[LAWYER,SCHOL],"fire",["Johnson","Native"]),
seg("In 2023, the Vatican formally repudiated the doctrine.",[ARCHIVE,INDIG],"wind",["2023","repudiated"]),
seg("It said the papal documents had been manipulated for political purposes.",[BULL,ARCHIVE],"fire",["manipulated","political"]),
seg("Many Indigenous groups welcomed the step, and asked for more.",[INDIG,SCHOL],"wind",["Indigenous","more"]),
seg("Full story in Season Three, Episode Two. How long can an old idea shape new laws?",[LAWYER,BULL],"fire",["idea","laws"]),
]
R3=[
seg("In 1455, a Pope gave Portugal a monopoly over the coast of Africa.",[POPE,MAP],"wind",["1455","monopoly"]),
seg("The bull Romanus Pontifex granted exclusive rights south of Cape Bojador.",[BULL,CARAVEL],"fire",["Romanus","Bojador"]),
seg("Other Christians could not sail there without Portuguese permission.",[CARAVEL,KING],"wind",["Christians","permission"]),
seg("Excommunication was the threat for anyone who broke it.",[SEAL,POPE],"fire",["Excommunication","threat"]),
seg("It praised Prince Henry's voyages and presented conversion as a good outcome.",[CHURCH,BULL],"wind",["Henry","conversion"]),
seg("Commercial interest became a sacred duty.",[SCHOL,BULL],"fire",["commercial","sacred"]),
seg("Thirty-eight years later, the world would be divided in two.",[TORDESILLAS,MAP],"wind",["divided","two"]),
seg("Full story in Season Three, Episode Two. Who gave anyone the right to give away a continent?",[MAP,POPE],"fire",["right","continent"]),
]
H=["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#DoctrineOfDiscovery","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Dum Diversas and Romanus Pontifex: The Papal Bulls That Licensed Conquest | S03 EP02",
 "In 1452 and 1455, papal bulls gave Portugal religious permission to conquer non-Christian lands and a monopoly over the African coast. Scholars link them to the Doctrine of Discovery, which the Vatican formally repudiated in 2023.\n\nThe Contract • Season 3, Episode 2: The Papal Bulls.\nDocumented: the texts of Dum Diversas (1452), Romanus Pontifex (1455), Inter Caetera (1456); the Vatican's 2023 statement.\n\nWhen religion is used to license profit, who is really speaking, the faith or the money?",H,
 "The texts of these bulls survive and can be read in translation. Episode 3: Elmina, 1482."),
"R1":m(DATE,"R1","Dum Diversas, 1452: The Papal Document That Permitted Perpetual Servitude | S03 EP02",
 "Pope Nicholas V's bull to Afonso V of Portugal.\nDocumented: the surviving text."+"\n\nCan a document change the course of history?",["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#HistoryDocumentary"],
 "Dum Diversas was issued in June 1452. Full story: S03 EP02."),
"R2":m(DATE,"R2","The Doctrine of Discovery: From 1450s Papal Bulls to an 1823 US Court | S03 EP02",
 "How a medieval idea reached modern law, and the Vatican's 2023 repudiation.\nDocumented: Johnson v. McIntosh (1823); Vatican statement (2023)."+"\n\nHow long can an old idea shape new laws?",["#UntoldHistory","#DoctrineOfDiscovery","#AtlanticHistory","#WhatReallyHappened"],
 "The Vatican said the documents had been manipulated for political purposes. Full story: S03 EP02."),
"R3":m(DATE,"R3","Romanus Pontifex, 1455: How a Pope Gave Portugal the Coast of Africa | S03 EP02",
 "The papal monopoly that shaped the Atlantic world.\nDocumented: the surviving text."+"\n\nWho gave anyone the right to give away a continent?",["#UntoldHistory","#AfricanHistory","#AtlanticHistory","#Portugal"],
 "The 1494 Treaty of Tordesillas later divided new lands between Spain and Portugal. Full story: S03 EP02."),
}
write(D,TAG,"S03E02",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
