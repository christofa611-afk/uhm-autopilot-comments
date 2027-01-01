import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-02"; D="days/"+DATE; TAG="S03 • EP. 13"
EQUIANO="eighteenth century African man in a dark coat and white cravat, dignified, portrait style, Olaudah Equiano"
BOOK="eighteenth century printed book title page, The Interesting Narrative, close up, candlelight"
CUGOANO="eighteenth century African man in a coat writing with a quill pen at a desk, London"
WHEATLEY="eighteenth century young African woman writing poetry with a quill, Boston"
LONDON="London street in the 1780s with bookshops and carriages"
BOOKSHOP="eighteenth century London bookshop with customers reading, shelves of books"
SPEAKING="eighteenth century man speaking to an audience in a meeting hall, England"
PETITION="huge eighteenth century petition scroll with thousands of signatures, close up"
SHIP="eighteenth century sailing ship on the open sea, distant view"
NAVY="eighteenth century Royal Navy ship deck with sailors, distant view"
CARIB="Caribbean island harbour in the eighteenth century, distant view"
VILLAGE="eighteenth century Igbo village with compounds and palm trees, peaceful, Nigeria"
COUNCIL="eighteenth century abolitionist committee meeting in a London room, men and women at a table"
SHARP="eighteenth century English gentleman in a wig reading legal papers, Granville Sharp"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MEDALLION="Wedgwood anti-slavery medallion, cameo with the motto Am I not a man and a brother, close up"
PLAQUE="blue heritage plaque on a London building wall, present day"
SONSAFRICA="group of African men in eighteenth century London coats meeting in a parlour, writing a letter"
EP=[
seg("In 1789, a book was published in London that became a bestseller. Its author had been taken from Africa as a child, enslaved, and bought his own freedom. His name was Olaudah Equiano, and his book helped change a nation's mind.",[BOOK,EQUIANO],"wind",["1789","bestseller","Equiano"]),
seg("For centuries, the Atlantic slave trade was described almost entirely by those who profited from it. This episode is about the people who wrote back.",[BOOKSHOP,SCHOL],"fire",["centuries","profited","wrote"]),
seg("Last episode, enslaved people resisted with escape, revolt and bargaining. Now we see a different weapon: words, published and read by the very public that bought the sugar.",[COUNCIL,BOOK],"fire",["resisted","words","sugar"],"ACT ONE • EQUIANO'S STORY"),
seg("Equiano wrote that he was born around 1745 in an Igbo village in what is now southeastern Nigeria. He described its customs, farming and family life in rich detail.",[VILLAGE,EQUIANO],"wind",["1745","Igbo","Nigeria"]),
seg("He wrote that at around eleven, he and his sister were kidnapped, and that he was sold and eventually carried across the Atlantic to the Caribbean and then Virginia.",[VILLAGE,SHIP],"fire",["eleven","kidnapped","Virginia"]),
seg("He was bought by a British naval officer, who renamed him Gustavus Vassa. Equiano spent years at sea, served during the Seven Years' War, and learned to read and write.",[NAVY,EQUIANO],"wind",["naval","Vassa","read"]),
seg("Later sold to a Quaker merchant in the Caribbean, he traded on the side, saved money, and in 1766 bought his own freedom for forty pounds.",[CARIB,EQUIANO],"fire",["Quaker","1766","forty pounds"]),
seg("Even after buying his freedom, he faced danger. He wrote of free Black people in the Caribbean being cheated, robbed or seized again, with no court to protect them. Freedom on paper was fragile.",[CARIB,SCHOL],"wind",["danger","cheated","fragile"]),
seg("As a free man, he travelled widely, including an Arctic expedition, and settled in London, where he joined the growing abolition movement.",[LONDON,SPEAKING],"wind",["free","Arctic","London"]),
seg("In 1789, he published The Interesting Narrative of the Life of Olaudah Equiano. It went through nine editions in his lifetime and made him wealthy.",[BOOK,BOOKSHOP],"fire",["1789","Narrative","nine"],"ACT TWO • THE BOOK"),
seg("The book also included a list of subscribers who paid in advance, among them nobles and public figures. That list itself was a statement: respected Britons were backing a Black author's testimony.",[BOOK,COUNCIL],"fire",["subscribers","nobles","testimony"]),
seg("Why was it so powerful? Because it gave British readers what pamphlets could not: a personal story, told in the first person, by someone who had lived it.",[BOOK,SCHOL],"wind",["powerful","personal","lived"]),
seg("He toured Britain and Ireland, speaking at meetings and selling his book. He lobbied members of Parliament and wrote letters to newspapers.",[SPEAKING,LONDON],"fire",["toured","lobbied","newspapers"]),
seg("Some historians, notably Vincent Carretta, have found records suggesting Equiano may have been born in South Carolina, not Africa. Others disagree. The debate is unresolved.",[SCHOL,BOOK],"wind",["Carretta","Carolina","unresolved"]),
seg("Either way, his account of the Atlantic crossing matches what thousands of others experienced, and his political impact is beyond doubt.",[SHIP,SPEAKING],"fire",["account","matches","impact"]),
seg("He was also appointed to a government scheme to resettle Black Londoners in Sierra Leone in 1786. He was dismissed after he complained about corruption in the supplies. Even then, he spoke up.",[LONDON,SHIP],"wind",["Sierra Leone","dismissed","corruption"]),
seg("Equiano was not alone. Ottobah Cugoano was born in the Fante region of present-day Ghana. Taken as a teenager, he was enslaved in Grenada, then brought to England, where he was freed.",[CUGOANO,LONDON],"wind",["Cugoano","Fante","Grenada"],"ACT THREE • CUGOANO AND OTHERS"),
seg("In 1787, two years before Equiano's book, Cugoano published Thoughts and Sentiments on the Evil and Wicked Traffic of the Slavery and Commerce of the Human Species.",[CUGOANO,BOOK],"fire",["1787","Thoughts","Sentiments"]),
seg("His argument was radical. He demanded not only an end to the trade, but immediate emancipation of all enslaved people, and he argued that every person had the right to resist enslavement.",[CUGOANO,SCHOL],"wind",["radical","emancipation","resist"]),
seg("Equiano and Cugoano belonged to a group of Black Londoners who called themselves the Sons of Africa. They wrote joint letters to newspapers and politicians, campaigning together.",[SONSAFRICA,LONDON],"fire",["Sons","Africa","campaigning"]),
seg("Cugoano also worked as a servant to the painters Richard and Maria Cosway in London, moving in elite artistic circles while writing one of the most radical books of the age.",[CUGOANO,LONDON],"fire",["Cosway","elite","radical"]),
seg("And there were others. Phillis Wheatley, taken from West Africa as a child, published a book of poems in 1773, the first by an African American woman. Her work challenged claims that Africans lacked intellectual ability.",[WHEATLEY,BOOK],"wind",["Wheatley","1773","poems"]),
seg("Ignatius Sancho, a London shopkeeper, wrote letters published after his death in 1780. He was the first known Black Briton to vote in a general election.",[LONDON,BOOKSHOP],"fire",["Sancho","shopkeeper","vote"]),
seg("Their writing reached people who would never read a parliamentary report. Readers met real lives with names, families and dreams, and could no longer think of the trade as abstract numbers.",[BOOKSHOP,BOOK],"fire",["reached","names","abstract"]),
seg("Together, these voices demolished one of the central lies of the trade: that Africans were somehow less than fully human. Their writing proved the opposite on every page.",[BOOK,SCHOL],"wind",["voices","lies","human"],"ACT FOUR • THE IMPACT"),
seg("They worked alongside white abolitionists like Granville Sharp, Thomas Clarkson and William Wilberforce, and Quaker activists. Ordinary people signed huge petitions, and many boycotted slave-grown sugar.",[COUNCIL,PETITION],"fire",["Sharp","Clarkson","petitions"]),
seg("The potter Josiah Wedgwood produced a medallion showing a kneeling African man, with the words Am I not a man and a brother. It became one of the first campaign symbols in history, worn as jewellery.",[MEDALLION,COUNCIL],"wind",["Wedgwood","medallion","symbol"]),
seg("Equiano married an Englishwoman, Susannah Cullen, in 1792, and they had two daughters. One, Joanna Vassa, lived until 1857. Her grave in London was restored in 2008.",[PLAQUE,LONDON],"wind",["Susannah","Joanna","2008"]),
seg("Equiano died in 1797, ten years before Britain abolished the trade. He did not live to see it. But his book, and the voices beside his, helped make that day possible.",[EQUIANO,PLAQUE],"fire",["1797","abolished","possible"]),
seg("Next episode is our Season Three finale: how the trade ended, how slavery itself ended, from 1807 to 1888, and what remained.",[PETITION,SCHOL],"wind",["finale","1807","1888"],"NEXT • THE FINALE"),
seg("For now, one question. Can a single true story, told by the person who lived it, change the mind of a nation?",[BOOK,EQUIANO],"fire",["story","lived","nation"]),
]
H=["#UntoldHistory","#AfricanHistory","#Abolition","#BlackHistory","#HistoryDocumentary"]
R1=[
seg("In 1789, a formerly enslaved man published a bestseller in London.",[BOOK,LONDON],"wind",["1789","bestseller"]),
seg("Olaudah Equiano's Narrative told his life in his own words.",[EQUIANO,BOOK],"fire",["Equiano","words"]),
seg("He wrote of his Igbo childhood, his capture, and years at sea.",[VILLAGE,NAVY],"wind",["Igbo","sea"]),
seg("In 1766, he bought his own freedom for forty pounds.",[CARIB,EQUIANO],"fire",["1766","freedom"]),
seg("His book went through nine editions in his lifetime.",[BOOKSHOP,BOOK],"wind",["nine","editions"]),
seg("He toured Britain, lobbied Parliament and fuelled the campaign to end the trade.",[SPEAKING,PETITION],"fire",["toured","Parliament"]),
seg("Some historians debate where he was born. His impact is not debated.",[SCHOL,EQUIANO],"wind",["debate","impact"]),
seg("Full story in Season Three, Episode Thirteen. Can one book change a nation?",[BOOK,EQUIANO],"fire",["book","nation"]),
]
R2=[
seg("In 1787, Ottobah Cugoano made a demand most abolitionists would not.",[CUGOANO,BOOK],"wind",["1787","demand"]),
seg("Born in the Fante region of Ghana, he was enslaved in Grenada, then freed in England.",[CUGOANO,CARIB],"fire",["Fante","Grenada"]),
seg("His book called for an end not just to the trade, but to slavery itself, immediately.",[BOOK,SCHOL],"wind",["end","immediately"]),
seg("He argued that every person had the right to resist being enslaved.",[CUGOANO,SCHOL],"fire",["right","resist"]),
seg("With Equiano, he belonged to the Sons of Africa, a group of Black Londoners.",[SONSAFRICA,LONDON],"wind",["Sons","Africa"]),
seg("They campaigned with letters to newspapers and politicians.",[SONSAFRICA,PETITION],"fire",["letters","politicians"]),
seg("Few people know his name today.",[CUGOANO,SCHOL],"wind",["few","name"]),
seg("Full story in Season Three, Episode Thirteen. Why are radical voices often forgotten?",[CUGOANO,BOOK],"fire",["radical","forgotten"]),
]
R3=[
seg("In 1773, a young woman taken from West Africa as a child published a book of poems.",[WHEATLEY,BOOK],"wind",["1773","poems"]),
seg("Phillis Wheatley became the first African American woman to publish a book.",[WHEATLEY,BOOKSHOP],"fire",["Wheatley","first"]),
seg("Some doubted she could have written it, so prominent Bostonians signed a statement confirming she had.",[WHEATLEY,COUNCIL],"wind",["doubted","Bostonians"]),
seg("Her work challenged claims that Africans lacked intellectual ability.",[WHEATLEY,SCHOL],"fire",["challenged","intellectual"]),
seg("She corresponded with figures including George Washington.",[WHEATLEY,BOOK],"wind",["Washington"]),
seg("She died young, in poverty, in 1784.",[WHEATLEY,SCHOL],"fire",["young","1784"]),
seg("Her poems are still read today.",[BOOK,WHEATLEY],"wind",["poems","today"]),
seg("Full story in Season Three, Episode Thirteen. What does it take to be believed?",[WHEATLEY,BOOK],"fire",["believed"]),
]
meta={
"EP":m(DATE,"EP","Olaudah Equiano and Ottobah Cugoano: The Voices That Wrote Back | S03 EP13",
 "In 1787 and 1789, Ottobah Cugoano and Olaudah Equiano published books that told the Atlantic trade from the inside. With Phillis Wheatley, Ignatius Sancho and the Sons of Africa, their words helped turn British opinion toward abolition.\n\nThe Contract • Season 3, Episode 13: Voices That Wrote Back.\nDocumented: their published works. Debated: Equiano's birthplace (Africa or South Carolina).\n\nCan a single true story, told by the person who lived it, change the mind of a nation?",H,
 "Equiano's Narrative went through nine editions in his lifetime. Season finale next: how the trade ended, and what remained."),
"R1":m(DATE,"R1","Olaudah Equiano's 1789 Narrative: The Bestseller That Fuelled Abolition | S03 EP13",
 "A formerly enslaved author who changed British opinion.\nDocumented: his Narrative. Debated: his birthplace."+"\n\nCan one book change a nation?",["#UntoldHistory","#AfricanHistory","#Abolition","#BlackHistory"],
 "Equiano bought his freedom in 1766 for forty pounds. Full story: S03 EP13."),
"R2":m(DATE,"R2","Ottobah Cugoano: The Ghanaian-Born Writer Who Demanded Full Emancipation | S03 EP13",
 "His 1787 book and the Sons of Africa.\nDocumented: his published work."+"\n\nWhy are radical voices often forgotten?",["#UntoldHistory","#AfricanHistory","#Abolition","#Ghana"],
 "Cugoano argued every person had the right to resist enslavement. Full story: S03 EP13."),
"R3":m(DATE,"R3","Phillis Wheatley: The First African American Woman to Publish a Book | S03 EP13",
 "Poetry, doubt and proof in 1773.\nDocumented: her published poems."+"\n\nWhat does it take to be believed?",["#UntoldHistory","#BlackHistory","#Poetry","#AfricanHistory"],
 "Wheatley's book was published in London in 1773. Full story: S03 EP13."),
}
write(D,TAG,"S03E13",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
