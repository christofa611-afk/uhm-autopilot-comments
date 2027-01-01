import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-17"; D="days/"+DATE; TAG="S02 • EP. 11"
PRIEST="sixteenth century Jesuit priest in a black robe walking through the African bush with a small group, hot sun"
COURT="southern African royal court in a stockade of wooden poles, young king seated, attendants kneeling"
KING="young southern African king in leopard skin and gold ornaments, thoughtful, sixteenth century"
MOTHER="dignified older southern African royal woman with beads and cloth, seated in a court"
SWAHILI="Swahili Muslim merchants in white robes talking quietly at a riverbank, sixteenth century"
SPIRIT="southern African spirit medium in a trance, wearing beads and cloth, firelight"
COUNCIL="southern African elders in a council meeting under a tree, serious faces"
NIGHT="moonlit African village with round thatched huts and a single lamp in a doorway, night, tension"
LISBON="Lisbon royal palace hall in the sixteenth century, nobles and courtiers"
SEBASTIAN="young Portuguese king in armour on a throne in a dark hall, sixteenth century"
PORTREC="sixteenth century Portuguese official writing a report by candlelight, quill pen"
GIFTS="gifts of cloth, a painted religious image and beads laid on a mat before an African king"
ZAMBEZI="the Zambezi River valley with green hills and a wide river, aerial view"
RIVER="small boat on the Zambezi River at dawn, mist over the water"
CHURCH="small sixteenth century chapel in Goa, India, with whitewashed walls"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="old sixteenth century Portuguese map of the African coast with compass roses, candlelight"
EP=[
seg("In 1561, a Portuguese priest walked into the court of the Mutapa king, and within weeks he had baptised him. Within weeks more, the priest was dead, and the king had turned against him.",[PRIEST,COURT],"wind",["1561","baptised","turned"]),
seg("What happened in those few months would give Portugal an excuse for war. And the story we have comes almost entirely from one side.",[COURT,PORTREC],"fire",["months","excuse","one side"]),
seg("Last episode, we saw Portugal forced to trade on the Mutapa king's terms. Now a new idea arrived from Lisbon: if you cannot command the king, convert him.",[KING,LISBON],"fire",["terms","Lisbon","convert"],"ACT ONE • THE MISSION"),
seg("The priest was Gonçalo da Silveira, a Portuguese Jesuit from a noble family. He had worked in India, in Goa, and he volunteered for the mission to Monomotapa.",[PRIEST,CHURCH],"wind",["Gonçalo","Silveira","Goa"]),
seg("He travelled up the coast and then inland along the Zambezi in 1560, with a small party. By early 1561, he reached the court.",[RIVER,PRIEST],"wind",["Zambezi","1560","court"]),
seg("The Mutapa ruler at the time was young. Portuguese sources call him Nogomo, and his formal name is often given as Negomo Mupunzagutu.",[KING,COURT],"fire",["young","Nogomo","Negomo"]),
seg("And the reception was warm. The king offered gifts of gold, land and cattle, which Silveira politely refused, perhaps to show he had not come for wealth.",[GIFTS,KING],"wind",["warm","gold","refused"]),
seg("Accounts say the king was impressed by a painted image of the Virgin Mary that Silveira brought, and asked to keep it.",[GIFTS,KING],"fire",["impressed","image","keep"],"ACT TWO • THE BAPTISM"),
seg("Within weeks, Silveira baptised the king, his mother, and around three hundred people at court. The king took the Christian name Sebastião, after the young king of Portugal.",[COURT,MOTHER],"wind",["baptised","Sebastião","three hundred"]),
seg("Why would a Mutapa king accept baptism so quickly? Historians offer several possibilities, and none of them is simply sudden faith.",[KING,SCHOL],"fire",["quickly","possibilities","faith"]),
seg("One possibility: diplomacy. Accepting the religion of a powerful trading partner could strengthen an alliance and bring prestige.",[KING,LISBON],"wind",["diplomacy","alliance","prestige"]),
seg("Another: the king may have seen baptism as adding another spiritual power to those he already had, not replacing his ancestors. Many African rulers treated new religions this way.",[SPIRIT,KING],"fire",["adding","ancestors","replacing"]),
seg("And a third: he may not have fully understood what Silveira believed baptism required, namely abandoning the spirits that underpinned royal power.",[SPIRIT,PRIEST],"wind",["understood","abandoning","spirits"]),
seg("Silveira also pushed hard. Jesuit accounts suggest he urged the king to give up practices tied to the ancestral spirits, and to treat Muslim merchants with suspicion.",[PRIEST,KING],"fire",["pushed","practices","suspicion"]),
seg("To a young ruler, still building his authority, that was a lot to ask. Every word the priest spoke against the spirits was heard by people whose status depended on them.",[KING,SPIRIT],"wind",["young","authority","status"]),
seg("Then the mood at court changed. Swahili Muslim merchants, who had traded with the kingdom for generations, saw Silveira as a danger to their position.",[SWAHILI,COURT],"fire",["changed","Swahili","danger"],"ACT THREE • THE TURN"),
seg("Portuguese accounts say they warned the king that the priest was a spy and a sorcerer, sent to prepare the way for a Portuguese invasion.",[SWAHILI,KING],"wind",["spy","sorcerer","invasion"]),
seg("We should be careful here. These accounts were written by Portuguese and Jesuit authors, who had every reason to blame Muslim rivals. But the fear was not unreasonable.",[PORTREC,SCHOL],"fire",["careful","blame","unreasonable"]),
seg("Spirit mediums and royal advisers may also have felt threatened. A king who abandoned the ancestral spirits risked his own legitimacy.",[SPIRIT,COUNCIL],"fire",["mediums","threatened","legitimacy"]),
seg("In March 1561, the king's council turned against Silveira. He was killed at night in his hut, on the king's order, according to Portuguese sources.",[NIGHT,COUNCIL],"wind",["March","council","night"]),
seg("The Jesuits honoured him as a martyr. In Portugal, his death became a cause for outrage, and for something more useful to some officials: a reason to send an army.",[LISBON,SEBASTIAN],"fire",["martyr","outrage","army"],"ACT FOUR • THE CONSEQUENCE"),
seg("Remember, some Portuguese already dreamed of seizing the gold mines directly. Now they could frame a war of conquest as justice for a murdered priest.",[MAP,SEBASTIAN],"fire",["dreamed","frame","justice"]),
seg("The young king of Portugal, Sebastião, was deeply religious and eager for crusades. That would shape the expedition that followed.",[SEBASTIAN,LISBON],"wind",["Sebastião","religious","crusades"]),
seg("The Mutapa king also had his own fears. He had watched the Portuguese build forts on the coast and push up the Zambezi. A priest living at his court, reporting to Portuguese officials, looked a lot like the first step of a takeover.",[KING,RIVER],"fire",["fears","forts","takeover"]),
seg("From the court's point of view, removing Silveira may have seemed like ending a threat before it grew. From Lisbon's point of view, it was an outrage. Same event, two stories.",[COURT,LISBON],"wind",["threat","outrage","two"]),
seg("And notice who disappears from the story. The Mutapa king, his mother, his advisers, their reasons and fears. We see them only through the eyes of those who mourned the priest.",[MOTHER,KING],"fire",["disappears","reasons","eyes"]),
seg("Next episode, Portugal sends an army up the Zambezi to conquer the gold of Monomotapa. It will meet an enemy it did not expect.",[RIVER,ZAMBEZI],"wind",["army","Zambezi","enemy"],"NEXT • THE BARRETO EXPEDITION"),
seg("For now, one question. If a stranger arrived and changed the beliefs at the heart of your kingdom within weeks, would you see a friend or a threat?",[PRIEST,KING],"fire",["stranger","beliefs","threat"]),
]
adds=[(5,seg("Our main sources are Jesuit letters and later histories. Shona oral tradition about these events survives only in fragments. Keep that in mind as we go.",[PORTREC,COUNCIL],"fire",["Jesuit","fragments","mind"])),
(10,seg("The speed alarmed some observers even then. Mass baptisms after a few weeks of contact left little time for real instruction.",[COURT,SCHOL],"wind",["speed","weeks","instruction"])),
(15,seg("A Mutapa king's power rested on the mhondoro, the royal ancestral spirits. If he turned away from them, who would speak for him?",[SPIRIT,KING],"fire",["mhondoro","turned","speak"])),
(20,seg("Some accounts say Silveira knew the danger and refused to flee, spending his last night in prayer.",[NIGHT,PRIEST],"wind",["danger","refused","prayer"])),
(24,seg("Silveira's death was not the cause of what followed. It was the justification. The real goal had always been the gold.",[MAP,PORTREC],"fire",["cause","justification","gold"])),
(27,seg("Historians today stress that the king's decision makes political sense. A ruler facing growing foreign influence, and internal pressure, chose to cut it off.",[SCHOL,KING],"fire",["political","influence","cut"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("In 1561, a Jesuit priest baptised the king of Monomotapa within weeks of arriving.",[PRIEST,KING],"wind",["1561","baptised","weeks"]),
seg("Gonçalo da Silveira also baptised the king's mother and about three hundred courtiers.",[COURT,MOTHER],"fire",["Silveira","three hundred"]),
seg("The king took the Christian name Sebastião, after Portugal's young king.",[KING,SEBASTIAN],"wind",["Sebastião","Portugal"]),
seg("Then the mood turned. Rivals warned the king the priest was a spy.",[SWAHILI,KING],"fire",["turned","spy"]),
seg("Within weeks, the council turned against him, and he was killed.",[NIGHT,COUNCIL],"wind",["council","killed"]),
seg("Our sources come almost entirely from the Portuguese side.",[PORTREC,SCHOL],"fire",["sources","Portuguese"]),
seg("Why the king changed his mind is still debated.",[KING,SCHOL],"wind",["changed","debated"]),
seg("Full story in Season Two, Episode Eleven. Was it betrayal or self-defence?",[KING,COUNCIL],"fire",["betrayal","self-defence"]),
]
R2=[
seg("Why would an African king accept baptism after just a few weeks?",[KING,PRIEST],"wind",["baptism","weeks"]),
seg("Historians suggest diplomacy: sharing a powerful partner's religion could bring prestige.",[KING,LISBON],"fire",["diplomacy","prestige"]),
seg("Or he saw it as adding one more spiritual power, not replacing his ancestors.",[SPIRIT,KING],"wind",["adding","ancestors"]),
seg("Many African rulers treated new religions this way.",[COUNCIL,KING],"fire",["rulers","religions"]),
seg("But the priest expected him to abandon the spirits that held up royal power.",[PRIEST,SPIRIT],"wind",["abandon","royal"]),
seg("Those two ideas could not both be true.",[KING,PRIEST],"fire",["two","true"]),
seg("Within weeks, the alliance collapsed.",[NIGHT,COURT],"wind",["weeks","collapsed"]),
seg("Full story in Season Two, Episode Eleven. Can a king serve two faiths at once?",[KING,SPIRIT],"fire",["serve","faiths"]),
]
R3=[
seg("A priest's death in 1561 gave Portugal its excuse for war.",[NIGHT,SEBASTIAN],"wind",["1561","excuse"]),
seg("Gonçalo da Silveira was killed on the Mutapa king's order after a brief mission.",[COURT,PRIEST],"fire",["Silveira","order"]),
seg("In Lisbon, his death caused outrage, and he was honoured as a martyr.",[LISBON,PRIEST],"wind",["outrage","martyr"]),
seg("But some officials had wanted the gold mines long before.",[MAP,PORTREC],"fire",["officials","gold"]),
seg("Now a war of conquest could be presented as justice.",[SEBASTIAN,MAP],"wind",["conquest","justice"]),
seg("The death was the justification, not the cause.",[PORTREC,SCHOL],"fire",["justification","cause"]),
seg("An army would soon head up the Zambezi.",[RIVER,ZAMBEZI],"wind",["army","Zambezi"]),
seg("Full story in Season Two, Episode Eleven. How often is a war's excuse its real reason?",[SEBASTIAN,MAP],"fire",["excuse","reason"]),
]
H=["#UntoldHistory","#AfricanHistory","#Mutapa","#Zimbabwe","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","The Priest Who Baptised the King of Monomotapa, Then Lost Everything | S02 EP11",
 "In 1561 the Jesuit Gonçalo da Silveira reached the Mutapa court, baptised the young king within weeks, and was killed on royal orders soon after. Portugal used his death to justify a war for the gold.\n\nThe Stone City • Season 2, Episode 11: A Priest at Court.\nDocumented: Silveira's mission and death (1561) in Jesuit sources. Debated: why the king accepted baptism and why he turned.\n\nIf a stranger changed the beliefs at the heart of your kingdom within weeks, would you see a friend or a threat?",H,
 "Our account of 1561 comes almost entirely from Portuguese and Jesuit writers. Episode 12: the Barreto expedition up the Zambezi."),
"R1":m(DATE,"R1","Gonçalo da Silveira: Baptised the Mutapa King in Weeks, Then Was Killed | S02 EP11",
 "The 1561 mission to Monomotapa and how it ended.\nDocumented: Jesuit accounts. Debated: the king's motives."+"\n\nWas it betrayal or self-defence?",["#UntoldHistory","#AfricanHistory","#Mutapa","#HistoricalMystery"],
 "The king took the baptismal name Sebastião. Full story: S02 EP11."),
"R2":m(DATE,"R2","Why Did the King of Monomotapa Accept Baptism So Quickly? | S02 EP11",
 "Diplomacy, ancestors and two incompatible ideas of faith.\nDebated: historians' interpretations of 1561."+"\n\nCan a king serve two faiths at once?",["#UntoldHistory","#AfricanHistory","#Mutapa","#WhatReallyHappened"],
 "Many African rulers added new religions alongside ancestral practice. Full story: S02 EP11."),
"R3":m(DATE,"R3","How One Priest's Death Became Portugal's Excuse for a Gold War | S02 EP11",
 "From martyr to justification: the road to the Barreto expedition.\nDocumented: Portuguese records."+"\n\nHow often is a war's excuse its real reason?",["#UntoldHistory","#AfricanHistory","#Portugal","#Mutapa"],
 "Portugal's King Sebastião was eager for religious wars. Full story: S02 EP11."),
}
write(D,TAG,"S02E11",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
