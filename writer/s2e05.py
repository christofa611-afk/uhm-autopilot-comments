import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-11"; D="days/"+DATE; TAG="S02 • EP. 05"
BIRD="carved soapstone bird on top of a stone pillar, Great Zimbabwe, dramatic sky"
BIRDS="row of carved greenish soapstone birds on tall columns in a museum, soft lighting"
HILL="Hill Complex of Great Zimbabwe, stone walls built among huge granite boulders on a hilltop, morning mist"
EASTERN="ruined stone enclosure on a hilltop among boulders, Great Zimbabwe, monoliths standing"
HUNTER="1880s European hunter in a wide hat carrying a carved stone object away from ruins, sepia"
MANSION="grand colonial Cape Dutch mansion with white gables, Cape Town, nineteenth century"
MUSEUM="museum storeroom with wooden crates and catalogued artefacts, dim light"
BERLIN="nineteenth century European ethnographic museum hall with display cases, Berlin"
TRAIN="1940s freight train carrying crates through a ruined European city, winter, sepia"
CEREMONY="Zimbabwean officials and elders at a ceremony welcoming the return of a carved stone bird, flags"
FLAG="national flag of Zimbabwe waving in the wind with the soapstone bird emblem, blue sky"
EAGLE="bateleur eagle flying over the African savanna, wings spread, blue sky"
CARVER="medieval southern African sculptor carving a bird from soapstone with iron tools, sunlight"
KING="medieval southern African king in leopard skin and gold ornaments on a hilltop, attendants around him"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
COIN="Zimbabwean coin with a bird emblem, close up, soft light"
ANCESTOR="southern African elders making offerings at a sacred hill shrine, mist, solemn"
EP=[
seg("Eight birds carved from stone once stood on a sacred hill in Zimbabwe. Within forty years of colonial arrival, they were scattered across three countries.",[BIRDS,HILL],"wind",["eight","birds","scattered"]),
seg("One ended up in the house of Cecil Rhodes. Another travelled from Germany to Russia and back. And a nation would fight for decades to bring them home.",[MANSION,TRAIN],"wind",["Rhodes","Russia","home"]),
seg("Last episode, we explored the mystery of the conical tower. Today, the story of Great Zimbabwe's most famous objects, and what their journey reveals.",[EASTERN,BIRD],"fire",["tower","famous","journey"],"ACT ONE • THE BIRDS"),
seg("The Zimbabwe birds are carved from soapstone, a soft greenish stone that is easy to shape. Each stands on top of a tall column, over a metre high in total.",[BIRD,CARVER],"wind",["soapstone","column","metre"]),
seg("They are not realistic birds. They have human-like features, with toes instead of talons in some cases, and stylised bodies. They are symbols, not portraits.",[BIRDS,BIRD],"fire",["human-like","toes","symbols"]),
seg("Most were found in an area of the Hill Complex often called the Eastern Enclosure, a space many archaeologists consider ritual or religious.",[EASTERN,HILL],"wind",["Hill","Eastern","ritual"]),
seg("What did they mean? A common interpretation links them to the bateleur eagle, or to messengers between the living and the ancestors.",[EAGLE,ANCESTOR],"fire",["bateleur","messengers","ancestors"]),
seg("Some researchers suggest each bird may have represented a past ruler, watching over the royal hill. That interpretation is debated, but it fits the care with which they were made.",[BIRD,KING],"fire",["ruler","debated","care"]),
seg("Whatever they meant exactly, they were sacred. And that is what makes the next part painful.",[BIRDS,ANCESTOR],"fire",["sacred","painful"]),
seg("In 1889, a hunter and trader named Willi Posselt visited the site. He took one of the birds, cutting it from its column and carrying it away.",[HUNTER,BIRD],"wind",["1889","Posselt","carrying"],"ACT TWO • THE TAKING"),
seg("He sold it to Cecil Rhodes, the mining magnate whose company would soon take over the territory. Rhodes placed it in his mansion in Cape Town, Groote Schuur.",[MANSION,HUNTER],"wind",["Rhodes","mansion","Groote"]),
seg("Think about the symbolism. A sacred object of an African kingdom, decorating the home of the man who led the colonisation of that kingdom's land.",[MANSION,BIRD],"fire",["symbolism","sacred","colonisation"]),
seg("Rhodes was reportedly fascinated by the bird, and copies of it appear in the decoration of his house. To him, it was a trophy.",[MANSION,BIRDS],"fire",["fascinated","copies","trophy"]),
seg("Other birds were removed in the 1890s by colonial excavators and sent to the South African Museum in Cape Town.",[MUSEUM,HUNTER],"wind",["removed","1890s","Cape"]),
seg("And one bird took an even stranger road. Its lower part was sold to a German missionary and ended up in a Berlin museum around 1907.",[BERLIN,MUSEUM],"wind",["German","Berlin","1907"],"ACT THREE • THE LONG ROAD"),
seg("During the Second World War, museum collections in Berlin were moved for safety. After the war, Soviet forces took many objects to Russia, including the bird fragment.",[TRAIN,BERLIN],"wind",["war","Soviet","Russia"]),
seg("Decades later, after the Cold War, it was returned to Germany. And only then did the long negotiation for its return to Zimbabwe properly begin.",[BERLIN,SCHOL],"fire",["Cold","War","negotiation"]),
seg("In 2003, the fragment came home, on a long-term loan, and was reunited with its upper half, which had stayed in Zimbabwe.",[CEREMONY,BIRD],"wind",["2003","home","reunited"]),
seg("A single carved bird, split apart, carried to Berlin, to Russia, back to Berlin, and finally home. Its journey maps a century of empire and war.",[BIRD,TRAIN],"fire",["split","Berlin","home"]),
seg("Meanwhile, the birds in Cape Town had already gone back. In 1981, shortly after independence, South Africa returned several of them to Zimbabwe in an exchange arranged between the two countries' museums.",[CEREMONY,MUSEUM],"wind",["1981","returned","exchange"]),
seg("But the bird in Rhodes's house was not part of that return. It is still in South Africa, at Groote Schuur, and Zimbabwe has repeatedly asked for it back.",[MANSION,BIRD],"fire",["still","Groote","asked"],"ACT FOUR • THE QUESTION"),
seg("This is part of a much bigger debate. Museums in Europe and elsewhere hold thousands of objects taken from Africa during colonial rule.",[BERLIN,MUSEUM],"fire",["debate","thousands","colonial"]),
seg("Some argue that museums keep objects safe and let millions see them. Others argue that sacred and royal objects belong with the people who made them, whatever the circumstances of their removal.",[MUSEUM,ANCESTOR],"fire",["safe","sacred","belong"]),
seg("In recent years, several countries have begun returning objects. Germany has returned Benin Bronzes to Nigeria. The conversation has changed.",[CEREMONY,SCHOL],"wind",["returning","Benin","changed"]),
seg("And for Zimbabwe, the birds are more than artefacts. The bird appears on the national flag, the coat of arms, and the currency. It is the symbol of the nation itself.",[FLAG,COIN],"fire",["flag","currency","nation"]),
seg("When independence came in 1980, the new government chose the bird as its emblem almost immediately. It connected a new nation to a deep and proud past.",[FLAG,HILL],"fire",["1980","emblem","past"]),
seg("Imagine your country's national symbol sitting in someone else's house.",[MANSION,FLAG],"wind",["symbol","someone","house"]),
seg("Next episode, we follow Great Zimbabwe's gold to the coast, to a city of coral stone and copper coins whose sultans grew rich as the middlemen of the Indian Ocean. Kilwa.",[EAGLE,HILL],"wind",["coast","coins","Kilwa"],"NEXT • KILWA, CITY OF COINS"),
seg("For now, one question. Should objects taken during colonial rule always go home, even if they are safer and more widely seen where they are now?",[BIRD,MUSEUM],"fire",["objects","home","safer"]),
]
adds=[(4,seg("Soapstone is soft enough to carve with iron tools, but it takes patience and skill to shape a bird and its column from a single block.",[CARVER,BIRD],"wind",["soft","patience","single"])),
(9,seg("Birds appear in many southern African traditions as links between heaven and earth. A bird can fly where people cannot, carrying messages between worlds.",[EAGLE,ANCESTOR],"fire",["heaven","messages","worlds"])),
(15,seg("By the time professional archaeologists arrived in 1905, the birds were already gone from the hill. Their exact original positions were partly lost.",[HILL,SCHOL],"fire",["1905","gone","positions"])),
(21,seg("Zimbabwean officials described the return as bringing home part of the nation's soul. Crowds gathered to see it.",[CEREMONY,FLAG],"fire",["officials","soul","crowds"])),
(23,seg("The Groote Schuur estate is now an official residence of the South African government. The bird is part of its collection.",[MANSION,MUSEUM],"wind",["official","residence","collection"])),
(26,seg("That is why every return matters so much. It is not about stone. It is about who gets to tell the story of a people.",[CEREMONY,BIRD],"fire",["return","stone","story"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(i,sg)
R1=[
seg("Cecil Rhodes kept a sacred Zimbabwean bird in his Cape Town mansion.",[MANSION,BIRD],"wind",["Rhodes","sacred","mansion"]),
seg("In 1889, the hunter Willi Posselt took a soapstone bird from Great Zimbabwe.",[HUNTER,BIRD],"wind",["1889","Posselt"]),
seg("He sold it to Rhodes, whose company soon colonised the territory.",[MANSION,HUNTER],"fire",["sold","colonised"]),
seg("Rhodes placed it at his home, Groote Schuur, and copies appear in the house's decoration.",[MANSION,BIRDS],"wind",["Groote","Schuur","copies"]),
seg("It is still in South Africa today, and Zimbabwe has repeatedly asked for its return.",[MANSION,FLAG],"fire",["still","return"]),
seg("The bird is on Zimbabwe's national flag.",[FLAG,BIRD],"wind",["national","flag"]),
seg("Rhodes even named his house's style and decorations around ideas he took from the ruins.",[MANSION,BIRDS],"wind",["decorations","ruins"]),
seg("Full story in Season Two, Episode Five. Should it go home?",[BIRD,MANSION],"fire",["go","home"]),
]
R2=[
seg("One carved bird from Great Zimbabwe travelled to Berlin, to Russia, back to Berlin, and finally home.",[BIRD,TRAIN],"wind",["Berlin","Russia","home"]),
seg("Its lower half was sold to a German missionary and reached a Berlin museum around 1907.",[BERLIN,MUSEUM],"wind",["German","1907"]),
seg("After the Second World War, Soviet forces took it to Russia with other collections.",[TRAIN,BERLIN],"fire",["Soviet","Russia"]),
seg("After the Cold War, it returned to Germany.",[BERLIN,SCHOL],"wind",["Cold","War"]),
seg("In 2003, it came home to Zimbabwe and was reunited with its upper half.",[CEREMONY,BIRD],"fire",["2003","reunited"]),
seg("One object, a century of empire and war.",[BIRD,TRAIN],"wind",["century","empire"]),
seg("Its upper half had stayed in Zimbabwe the whole time, waiting.",[BIRD,HILL],"wind",["upper","waiting"]),
seg("Full story in Season Two, Episode Five. What story would your family heirlooms tell?",[BIRD,MUSEUM],"fire",["story","heirlooms"]),
]
R3=[
seg("Zimbabwe's national symbol is a bird carved in stone eight hundred years ago.",[BIRD,FLAG],"wind",["symbol","eight","hundred"]),
seg("The Zimbabwe birds were carved from soapstone and stood on columns at Great Zimbabwe's Hill Complex.",[BIRDS,HILL],"wind",["soapstone","Hill"]),
seg("They have human-like features, and may have represented ancestors or past rulers.",[BIRD,ANCESTOR],"fire",["human-like","ancestors"]),
seg("Several were taken away in colonial times and later returned.",[MUSEUM,CEREMONY],"wind",["taken","returned"]),
seg("Today the bird is on the flag, the coat of arms and the currency.",[FLAG,COIN],"fire",["flag","currency"]),
seg("Few nations carry an ancient artwork as their emblem.",[FLAG,BIRDS],"wind",["ancient","emblem"]),
seg("Historians think each one was carved by a skilled sculptor for the royal hill.",[CARVER,HILL],"fire",["sculptor","royal"]),
seg("Full story in Season Two, Episode Five. What symbol would you choose for your country?",[FLAG,BIRD],"fire",["symbol","country"]),
]
H=["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#Repatriation","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","The Zimbabwe Birds: How Great Zimbabwe's Sacred Carvings Came Home | S02 EP05",
 "Eight soapstone birds once stood on Great Zimbabwe's sacred hill. One went to Cecil Rhodes's mansion. One travelled to Berlin, Russia and back. Zimbabwe fought for decades to bring them home.\n\nThe Stone City • Season 2, Episode 5: The Soapstone Birds.\nDocumented: Posselt's removal (1889), the 1981 return from South Africa, the 2003 return of the Berlin fragment. Debated: what the birds represented.\n\nShould objects taken during colonial rule always go home?",H,
 "The Zimbabwe bird appears on the national flag, coat of arms and currency. Episode 6: Kilwa, the Swahili city of coins that grew rich on Zimbabwe's gold."),
"R1":m(DATE,"R1","Why a Sacred Zimbabwe Bird Still Sits in Cecil Rhodes's Old House | S02 EP05",
 "The soapstone bird taken from Great Zimbabwe in 1889 and kept at Groote Schuur.\nDocumented: Posselt's removal and its sale to Rhodes."+"\n\nShould it go home?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#Repatriation"],
 "Several other birds were returned from South Africa to Zimbabwe in 1981. Full story: S02 EP05."),
"R2":m(DATE,"R2","Berlin, Russia, Home: The 100-Year Journey of a Zimbabwe Bird | S02 EP05",
 "How one carved bird fragment crossed empires and wars before returning in 2003.\nDocumented: museum and return records."+"\n\nWhat story would your family heirlooms tell?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#Repatriation"],
 "The fragment was reunited with its upper half when it came home. Full story: S02 EP05."),
"R3":m(DATE,"R3","The Zimbabwe Bird: An 800-Year-Old Carving on a Modern Nation's Flag | S02 EP05",
 "How the soapstone birds of Great Zimbabwe became a national emblem.\nDocumented: the flag and coat of arms. Debated: the birds' original meaning."+"\n\nWhat symbol would you choose for your country?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#Heritage"],
 "Many researchers link the birds to the bateleur eagle or to ancestral messengers. Full story: S02 EP05."),
}
write(D,TAG,"S02E05",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
