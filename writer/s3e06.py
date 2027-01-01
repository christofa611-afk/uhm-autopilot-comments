import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-26"; D="days/"+DATE; TAG="S03 • EP. 06"
AFONSO="sixteenth century king of Kongo in European-style robes and a crown with a cross, seated on a throne, African court"
LETTER="sixteenth century handwritten letter in Portuguese with a royal signature and wax seal, close up, candlelight"
WRITING="African king dictating a letter to a secretary at a wooden desk, sixteenth century, candlelight"
MBANZA="Mbanza Kongo, capital of the Kingdom of Kongo, with stone church and thatched houses on a plateau, sixteenth century"
CHURCH="sixteenth century stone cathedral in Mbanza Kongo, African congregation outside"
JOAO3="sixteenth century Portuguese King João III on a throne in Lisbon, reading a letter"
LISBON="Lisbon royal palace hall in the sixteenth century, nobles and courtiers"
TRADERS="Portuguese traders from São Tomé at a riverside market in Central Africa, sixteenth century, distant view"
SHIPS="Portuguese ships anchored at the mouth of the Congo River, sixteenth century"
CONGO="the wide Congo River estuary with forest on the banks, aerial view"
COUNCIL="Kongo nobles in a royal council, sixteenth century, serious discussion"
STUDENTS="young Kongo nobles studying books with a priest in Lisbon, sixteenth century"
HENRIQUE="young African bishop in robes and mitre in a cathedral, sixteenth century"
RAFFIA="finely woven Kongo raffia cloth with geometric patterns, close up"
ARCHIVE="Portuguese royal archive with old bound volumes of letters, dim light"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="sixteenth century map of the Kingdom of Kongo and the Congo River, candlelight"
EP=[
seg("In 1526, an African king sat down and wrote to the king of Portugal. His message, in plain words: your merchants are taking my people, and it must stop.",[WRITING,LETTER],"wind",["1526","wrote","stop"]),
seg("His letters survive. They are among the earliest African protests against the Atlantic slave trade, written by a Christian king who was Portugal's ally.",[LETTER,ARCHIVE],"fire",["survive","protests","ally"]),
seg("Last episode, we saw how São Tomé's sugar plantations hungered for labour, and drew captives from the mainland. Much of that mainland was the Kingdom of Kongo.",[MAP,TRADERS],"fire",["São Tomé","labour","Kongo"],"ACT ONE • THE KINGDOM"),
seg("Kongo was one of the great states of Central Africa, covering parts of present-day Angola and the two Congos. Its capital, Mbanza Kongo, sat on a plateau, and its king, the Manikongo, ruled through provincial governors.",[MBANZA,COUNCIL],"wind",["Kongo","Mbanza","Manikongo"]),
seg("Kongo had a currency of shells, a skilled cloth industry famous for its fine raffia, and a structured royal government.",[RAFFIA,MBANZA],"fire",["currency","raffia","government"]),
seg("Portuguese ships arrived at the mouth of the Congo River in 1483. Within a few years, Kongo's king had invited missionaries, and in 1491, King Nzinga a Nkuwu was baptised.",[SHIPS,CONGO],"wind",["1483","missionaries","1491"]),
seg("His son, Mvemba a Nzinga, became a devoted Christian and took the name Afonso. After a succession struggle, he became king around 1509, and ruled for more than three decades.",[AFONSO,CHURCH],"fire",["Mvemba","Afonso","1509"],"ACT TWO • THE CHRISTIAN KING"),
seg("Afonso was remarkable. He learned to read and write Portuguese, studied theology, and built churches and schools. He sent young nobles, including his own son Henrique, to study in Lisbon.",[AFONSO,STUDENTS],"wind",["read","schools","Henrique"]),
seg("Henrique became a bishop in 1518, one of the first sub-Saharan Africans to hold that rank in the Catholic Church.",[HENRIQUE,CHURCH],"fire",["bishop","1518","first"]),
seg("He also adopted Portuguese titles for his nobles, dukes and counts, and modelled parts of his court on Lisbon's, while keeping Kongo's own traditions of rule.",[COUNCIL,AFONSO],"fire",["titles","court","traditions"]),
seg("Afonso wanted partnership: Portuguese teachers, craftsmen, doctors and priests, in exchange for trade and alliance. For a time, that is what he got.",[AFONSO,LISBON],"wind",["partnership","teachers","alliance"]),
seg("But Portuguese traders, especially from São Tomé, wanted captives above all. And they were willing to bypass the king to get them.",[TRADERS,SHIPS],"fire",["traders","captives","bypass"],"ACT THREE • THE LETTERS"),
seg("Traders set up markets in the provinces and paid local nobles directly. Those nobles grew rich and less loyal to the king. The trade did not just take people. It undermined royal authority itself.",[TRADERS,COUNCIL],"wind",["markets","loyal","authority"]),
seg("In 1526, Afonso wrote a series of letters to King João the Third of Portugal. They survive in Portuguese archives.",[WRITING,JOAO3],"wind",["1526","João","archives"]),
seg("In one, he complains that Portuguese merchants are seizing people every day, including free people and even members of noble families, and selling them to the ships.",[LETTER,TRADERS],"fire",["merchants","free","noble"]),
seg("He writes that the corruption is so great that his country is being depopulated. And he asks the Portuguese king not to send any more merchants or goods, only priests and teachers.",[LETTER,AFONSO],"wind",["corruption","depopulated","priests"]),
seg("Afonso did not demand an end to all slavery. Kongo itself held captives taken in war. What he demanded was control: that only legally enslaved people be sold, through royal officials, not anyone a trader could seize.",[COUNCIL,AFONSO],"fire",["control","legally","officials"]),
seg("So he set up a royal committee to check every sale. It was an attempt to regulate the trade, to keep it within Kongo law.",[COUNCIL,LETTER],"wind",["committee","regulate","law"]),
seg("He also complained about Portuguese goods. Cheap imports were tempting his nobles away from loyalty, and they bought those goods by selling people. He saw clearly how trade and power were tied together.",[LETTER,TRADERS],"fire",["goods","tempting","tied"]),
seg("King João's reply was polite and dismissive. He suggested that Kongo had a huge population, and that the trade could hardly harm it. The trade went on.",[JOAO3,LETTER],"fire",["reply","dismissive","went"],"ACT FOUR • THE OUTCOME"),
seg("Afonso kept writing for years. He complained about corrupt priests and traders who flouted his authority. In one letter, he describes a group of Portuguese who tried to shoot him during Mass in 1540. He survived.",[LETTER,CHURCH],"wind",["writing","corrupt","survived"]),
seg("Afonso died around 1542 or 1543. Kongo remained a powerful kingdom for more than a century, but the trade drew in more and more of its people, and fed rivalries that weakened it.",[MBANZA,COUNCIL],"fire",["1542","powerful","weakened"]),
seg("The trade from Kongo and the lands to the south grew enormously in the following decades. Portugal later founded Luanda in 1576, further south, which became one of the largest ports of the whole Atlantic trade.",[SHIPS,MAP],"wind",["Luanda","1576","largest"]),
seg("Why does Afonso matter? Because his letters show an African ruler who saw the danger clearly, tried to stop it through law and diplomacy, and was ignored by the power that claimed to be his friend.",[AFONSO,ARCHIVE],"wind",["letters","danger","ignored"]),
seg("Next episode, we follow the trade across the ocean, to the moment Spain created a legal contract to supply its colonies in the Americas: the Asiento.",[SHIPS,MAP],"wind",["Spain","contract","Asiento"],"NEXT • THE ASIENTO"),
seg("For now, one question. If you wrote to your most powerful ally to say they were destroying your kingdom, and they said it could not be true, what would you do next?",[WRITING,AFONSO],"fire",["ally","destroying","next"]),
]
adds=[(5,seg("Our sources are unusually strong here, because Afonso himself wrote them. More than twenty of his letters survive. We also have Portuguese royal replies.",[ARCHIVE,LETTER],"fire",["Afonso","twenty","replies"])),
(11,seg("Historians still debate whether his faith was sincere, political, or both. His letters suggest he took it very seriously.",[SCHOL,AFONSO],"wind",["debate","sincere","seriously"])),
(17,seg("Some of these letters were written by Afonso\'s Kongolese secretaries, including a man named João Teixeira. Kongo had its own literate class.",[WRITING,STUDENTS],"wind",["secretaries","Teixeira","literate"])),
(23,seg("The phrase that echoes from these letters is this: so great is the corruption and licentiousness that our country is being completely depopulated.",[LETTER,MBANZA],"fire",["corruption","licentiousness","depopulated"])),
(27,seg("Afonso is remembered in Angola and Congo today as a significant figure, though people debate his legacy. Some admire his learning and resistance. Others question his close alliance with Portugal.",[AFONSO,SCHOL],"wind",["remembered","legacy","alliance"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("In 1526, an African king wrote to Portugal: your merchants are taking my people.",[WRITING,LETTER],"wind",["1526","merchants"]),
seg("Afonso the First of Kongo was a Christian king and Portugal's ally.",[AFONSO,CHURCH],"fire",["Afonso","ally"]),
seg("He wrote that traders were seizing free people, even nobles, every day.",[LETTER,TRADERS],"wind",["free","nobles"]),
seg("He said his country was being depopulated.",[MBANZA,LETTER],"fire",["depopulated"]),
seg("He asked Portugal to send only priests and teachers, not merchants.",[AFONSO,LISBON],"wind",["priests","teachers"]),
seg("Portugal's king replied politely, and the trade went on.",[JOAO3,LETTER],"fire",["politely","went"]),
seg("His letters still survive in Portuguese archives.",[ARCHIVE,LETTER],"wind",["letters","archives"]),
seg("He set up a royal committee to check every sale.",[COUNCIL,LETTER],"wind",["committee","sale"]),
seg("Full story in Season Three, Episode Six. Why didn't Portugal listen?",[AFONSO,JOAO3],"fire",["Portugal","listen"]),
]
R2=[
seg("In 1518, an African prince became a Catholic bishop.",[HENRIQUE,CHURCH],"wind",["1518","bishop"]),
seg("Henrique was the son of King Afonso the First of Kongo.",[HENRIQUE,AFONSO],"fire",["Henrique","Kongo"]),
seg("He studied in Lisbon, among young Kongo nobles sent to Portugal to learn.",[STUDENTS,LISBON],"wind",["Lisbon","nobles"]),
seg("He was one of the first sub-Saharan Africans to hold that rank.",[HENRIQUE,CHURCH],"fire",["first","rank"]),
seg("He returned to Kongo, but his health was poor, and he died young.",[MBANZA,CHURCH],"wind",["returned","young"]),
seg("His story shows how closely Kongo and Portugal were once linked.",[MAP,LISBON],"fire",["Kongo","linked"]),
seg("Few people outside Central Africa know his name.",[HENRIQUE,SCHOL],"wind",["few","name"]),
seg("Full story in Season Three, Episode Six. What might Kongo have become as an equal partner?",[MBANZA,AFONSO],"fire",["Kongo","equal"]),
]
R3=[
seg("Before Europeans arrived, the Kingdom of Kongo had its own currency and cloth industry.",[MBANZA,RAFFIA],"wind",["currency","cloth"]),
seg("Shells from the coast served as money across the kingdom.",[MBANZA,MAP],"fire",["shells","money"]),
seg("Kongo weavers made raffia cloth so fine that Europeans compared it to velvet and silk.",[RAFFIA,RAFFIA],"wind",["raffia","velvet"]),
seg("The king ruled through provincial governors from the capital, Mbanza Kongo.",[COUNCIL,MBANZA],"fire",["governors","Mbanza"]),
seg("Mbanza Kongo is now a UNESCO World Heritage Site in Angola.",[MBANZA,CHURCH],"wind",["UNESCO","Angola"]),
seg("This was a structured state, not a blank space on a map.",[MAP,COUNCIL],"fire",["structured","map"]),
seg("Its encounter with Portugal changed both.",[SHIPS,MBANZA],"wind",["encounter","both"]),
seg("Full story in Season Three, Episode Six. What else did old maps leave out?",[MAP,SCHOL],"fire",["maps","out"]),
]
H=["#UntoldHistory","#AfricanHistory","#Kongo","#AtlanticHistory","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Afonso I of Kongo: The African King Who Wrote to Portugal to Stop the Trade | S03 EP06",
 "In 1526, King Afonso I of Kongo, a Christian and Portugal's ally, wrote to King João III that Portuguese merchants were seizing free people and depopulating his kingdom. He asked for priests and teachers instead of traders. Portugal replied politely, and the trade went on.\n\nThe Contract • Season 3, Episode 6: The King Who Wrote to Portugal.\nDocumented: Afonso's surviving letters (1526 and later) and Portuguese replies. Debated: Afonso's legacy.\n\nIf your most powerful ally ignored your warning, what would you do next?",H,
 "More than twenty of Afonso's letters survive. Episode 7: The Asiento, Spain's licence system."),
"R1":m(DATE,"R1","Afonso I of Kongo's 1526 Letter: Your Merchants Are Taking My People | S03 EP06",
 "An African king's written protest against the Atlantic slave trade.\nDocumented: Afonso's surviving letters."+"\n\nWhy didn't Portugal listen?",["#UntoldHistory","#AfricanHistory","#Kongo","#AtlanticHistory"],
 "Afonso asked Portugal to send priests and teachers, not merchants. Full story: S03 EP06."),
"R2":m(DATE,"R2","Henrique of Kongo: The African Prince Who Became a Bishop in 1518 | S03 EP06",
 "The son of Afonso I and one of the first sub-Saharan African bishops.\nDocumented: Church and Portuguese records."+"\n\nWhat might Kongo have become as an equal partner?",["#UntoldHistory","#AfricanHistory","#Kongo","#ChurchHistory"],
 "Henrique studied in Lisbon with other young Kongo nobles. Full story: S03 EP06."),
"R3":m(DATE,"R3","Kingdom of Kongo: Shell Money, Fine Raffia Cloth and a Royal Capital | S03 EP06",
 "The state Portugal met in 1483.\nDocumented: Portuguese accounts; Mbanza Kongo UNESCO site."+"\n\nWhat else did old maps leave out?",["#UntoldHistory","#AfricanHistory","#Kongo","#Angola"],
 "Mbanza Kongo is a UNESCO World Heritage Site in northern Angola. Full story: S03 EP06."),
}
write(D,TAG,"S03E06",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
