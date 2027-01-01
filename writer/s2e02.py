import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-08"; D="days/"+DATE; TAG="S02 • EP. 02"
RHINO="small golden rhinoceros figurine made of thin gold foil, one horn, on dark velvet, museum lighting"
MHILL="flat-topped sandstone hill of Mapungubwe rising above the Limpopo valley, golden hour"
LIMPOPO="confluence of the Limpopo and Shashe rivers, wide sandy riverbeds and green trees, aerial view"
KING="medieval southern African king seated on a hilltop above his town, gold ornaments, attendants"
VALLEY="medieval southern African town of round thatched houses in a river valley below a hill, smoke rising"
GOLD="small gold beads and gold wire ornaments on a cloth, close up, warm light"
BEADS="colourful glass trade beads from the Indian Ocean spread on a mat, close up"
FARMERS="medieval southern African farmers harvesting sorghum in fields beside a river"
DIG="1930s archaeologists and local workers excavating on top of a sandstone hill, sepia photograph style"
MUSEUM="museum display case with gold artefacts and soft lighting, visitors looking in"
DROUGHT="dry cracked riverbed of the Limpopo valley under a harsh sun, dead grass"
ELEPH="elephants walking along a dry riverbed in the Limpopo valley at sunset"
IVORY="carved ivory tusks and bracelets laid out for trade, warm light"
COAST="Swahili dhow ship sailing along the East African coast, medieval era, turquoise sea"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="old map of southern Africa with the Zambezi and Limpopo rivers, candlelight"
MEDAL="close up of a South African national honour medal with a rhino emblem, ceremonial"
ENCL="aerial view of the Great Enclosure of Great Zimbabwe, elliptical stone walls among green trees"
EP=[
seg("In 1933, on top of a hill in South Africa, a group of men found a small rhinoceros made of gold. Then they tried to keep it secret.",[RHINO,DIG],"wind",["1933","gold","secret"]),
seg("The rhino came from the royal burials of Mapungubwe, a kingdom that grew rich on gold before Great Zimbabwe was even built.",[MHILL,GOLD],"wind",["Mapungubwe","kingdom","before"]),
seg("It sat in the dark for more than seven hundred years. And when it came out, it changed how a whole country understood its past.",[RHINO,MUSEUM],"fire",["seven","hundred","country"]),
seg("Last episode, we visited Great Zimbabwe and the lie about who built it. Today, we go to where its story really begins.",[ENCL,LIMPOPO],"fire",["Great","Zimbabwe","begins"],"ACT ONE • THE HILL"),
seg("Mapungubwe sits where the Limpopo and Shashe rivers meet, on the borders of today's South Africa, Zimbabwe and Botswana.",[LIMPOPO,MAP],"wind",["Limpopo","Shashe","borders"]),
seg("Before Mapungubwe, there was a nearby town archaeologists call K2, or Bambandyanalo. It grew large and wealthy, and around 1220 its people seem to have moved to the hill next door.",[VALLEY,LIMPOPO],"wind",["K2","Bambandyanalo","moved"]),
seg("From about the year one thousand, farming communities grew here, raising cattle, growing sorghum and millet, and trading with the coast.",[FARMERS,VALLEY],"wind",["cattle","sorghum","coast"]),
seg("What did they trade? Gold from the plateau to the north, and ivory from the elephants that still walk this valley today.",[IVORY,ELEPH],"wind",["gold","ivory","elephants"]),
seg("The Limpopo valley was a natural corridor. Goods from the interior could move down the river systems toward the coast, and ideas moved with them.",[LIMPOPO,MAP],"wind",["corridor","coast","ideas"]),
seg("In exchange came glass beads from India and the Middle East, and cloth from across the Indian Ocean, carried by Swahili traders.",[BEADS,COAST],"fire",["beads","India","Swahili"]),
seg("Archaeologists have found tens of thousands of glass beads at Mapungubwe and nearby sites. It was plugged into a trade network that reached halfway around the world.",[BEADS,DIG],"fire",["thousands","network","world"]),
seg("Some beads were even melted down and remade locally into larger beads, called garden roller beads by archaeologists. Local craftsmen added value to imported goods.",[BEADS,FARMERS],"fire",["melted","craftsmen","value"]),
seg("Around 1220, something new happened. The ruler moved up onto the flat top of Mapungubwe Hill. The common people stayed below.",[MHILL,KING],"wind",["1220","ruler","below"],"ACT TWO • THE KING ON THE HILL"),
seg("Archaeologists see this as one of the earliest signs of a class-based society in southern Africa. A king set apart, physically above his people.",[KING,VALLEY],"fire",["class","king","above"]),
seg("The hilltop was reached by narrow paths, and the king's compound had its own enclosures and houses. Below, the town spread across the valley floor.",[MHILL,VALLEY],"wind",["paths","compound","valley"]),
seg("Think about what that says. Power was no longer just about cattle. It was about distance, ritual, and being seen as different.",[KING,MHILL],"fire",["power","distance","ritual"]),
seg("Some researchers think the king also played a role in rainmaking ceremonies. In a dry valley, the person who seemed to control the rain held real power.",[KING,DROUGHT],"fire",["rainmaking","rain","power"]),
seg("And on that hilltop, the royal family was buried with gold. A golden rhino, a golden bowl, a golden sceptre, and thousands of gold beads.",[RHINO,GOLD],"wind",["royal","rhino","sceptre"]),
seg("The rhino is small, about fifteen centimetres long. It was made from thin sheets of gold foil hammered around a wooden core, with tiny gold tacks holding it in place.",[RHINO,RHINO],"wind",["fifteen","foil","tacks"]),
seg("Gold working here was skilled and delicate. The craftsmen hammered foil thinner than paper and shaped it with tiny tools. This was not raw wealth. It was art.",[GOLD,RHINO],"fire",["skilled","foil","art"]),
seg("It has one horn. Some see this as a symbol of royal power. Others point out that the rhino was a powerful animal in local belief. Its exact meaning is still debated.",[RHINO,SCHOL],"fire",["horn","symbol","debated"]),
seg("Now back to 1933. A local farmer and his son were guided to the hill by a man who knew of its secrets. Local tradition held that the hill was sacred and should not be climbed.",[MHILL,DIG],"wind",["farmer","sacred","climbed"],"ACT THREE • THE SECRET"),
seg("The men who climbed the hill took some of the gold away at first, and it took time for the authorities to step in. Some objects may never have been recovered.",[DIG,GOLD],"wind",["climbed","authorities","recovered"]),
seg("They found gold. Word reached the University of Pretoria, which bought the rights and began excavating.",[DIG,GOLD],"wind",["gold","Pretoria","excavating"]),
seg("And here is the uncomfortable part. Under South Africa's racial politics of the time, an African kingdom rich in gold did not fit the official story.",[SCHOL,MUSEUM],"fire",["uncomfortable","racial","official"]),
seg("Mapungubwe was studied, but it was barely mentioned in school textbooks for decades. Many South Africans grew up never hearing its name.",[SCHOL,MUSEUM],"fire",["textbooks","decades","never"]),
seg("There was also a long and painful issue with the human remains from the burials, which were studied and stored for decades. In 2007, they were respectfully reburied on the hill.",[MHILL,SCHOL],"fire",["remains","2007","reburied"]),
seg("Historians have described it as a kind of silence. Not a single conspiracy, but a long habit of looking away.",[SCHOL,MHILL],"fire",["silence","habit","away"]),
seg("That changed after apartheid ended. In 2003, the Mapungubwe Cultural Landscape became a UNESCO World Heritage Site.",[MHILL,LIMPOPO],"wind",["apartheid","2003","UNESCO"],"ACT FOUR • THE RETURN"),
seg("South Africa created the Order of Mapungubwe, one of its highest national honours. The golden rhino is now displayed at the University of Pretoria's museum.",[MEDAL,MUSEUM],"fire",["Order","honours","museum"]),
seg("Visitors can now walk the landscape, see the hill, and learn about the people who lived there, in a national park where elephants still roam.",[ELEPH,MHILL],"wind",["visitors","park","elephants"]),
seg("So what happened to the kingdom itself? Around 1290, Mapungubwe was abandoned. The hilltop palace fell silent.",[DROUGHT,MHILL],"wind",["1290","abandoned","silent"]),
seg("Many researchers link this to climate. Evidence suggests the region became cooler and drier around that time, making farming in the valley much harder.",[DROUGHT,FARMERS],"fire",["climate","cooler","drier"]),
seg("When rain fails, crops fail. When crops fail, a king who claimed to bring rain loses his authority. Climate can topple a dynasty without a single battle.",[DROUGHT,KING],"fire",["rain","crops","authority"]),
seg("And as Mapungubwe faded, power shifted north, to a plateau with better rainfall, more gold, and granite for building. Great Zimbabwe.",[ENCL,MAP],"wind",["shifted","north","Zimbabwe"],"NEXT • WHY THE KINGS MOVED"),
seg("For now, one question. If you discovered gold on a sacred hill, would you dig, or would you leave it alone?",[RHINO,MHILL],"fire",["gold","sacred","alone"]),
]
R1=[
seg("This golden rhinoceros is about eight hundred years old, and it was almost kept from the public.",[RHINO,MUSEUM],"wind",["golden","eight","hundred"]),
seg("It was found in 1933 in royal burials on Mapungubwe Hill, in today's South Africa.",[MHILL,DIG],"wind",["1933","Mapungubwe"]),
seg("It is made of thin gold foil hammered around a wooden core, held with tiny gold tacks.",[RHINO,GOLD],"fire",["foil","tacks"]),
seg("Mapungubwe was a gold-trading kingdom that thrived before Great Zimbabwe.",[LIMPOPO,GOLD],"wind",["gold-trading","before"]),
seg("Today the rhino is a national treasure, and South Africa named a top honour after the site.",[MUSEUM,MEDAL],"fire",["treasure","honour"]),
seg("Full story in Season Two, Episode Two. Why does a one-horned rhino matter so much?",[RHINO,MHILL],"fire",["one-horned","matter"]),
]
R2=[
seg("For decades, many South Africans never learned that an African gold kingdom existed in their own country.",[SCHOL,MHILL],"wind",["decades","gold","kingdom"]),
seg("Mapungubwe was excavated from 1933 onward by the University of Pretoria.",[DIG,MHILL],"wind",["1933","Pretoria"]),
seg("But under the racial politics of the time, it barely appeared in school textbooks.",[SCHOL,MUSEUM],"fire",["racial","textbooks"]),
seg("Historians describe it as a long habit of silence rather than a single conspiracy.",[SCHOL,CALI] if False else [SCHOL,MUSEUM],"fire",["silence","habit"]),
seg("In 2003 it became a UNESCO World Heritage Site.",[MHILL,LIMPOPO],"wind",["2003","UNESCO"]),
seg("The kingdom traded gold and ivory across the Indian Ocean before Great Zimbabwe rose.",[IVORY,COAST],"wind",["gold","ivory","Indian"]),
seg("Full story in Season Two, Episode Two. What else might be missing from your textbooks?",[SCHOL,RHINO],"fire",["missing","textbooks"]),
]
R3=[
seg("A king moved to the top of a hill, and southern Africa changed forever.",[KING,MHILL],"wind",["king","hill","forever"]),
seg("Around 1220, the ruler of Mapungubwe moved onto the flat hilltop, while ordinary people stayed in the valley below.",[MHILL,VALLEY],"wind",["1220","hilltop","valley"]),
seg("Archaeologists see it as one of the earliest signs of a class-based society in the region.",[KING,SCHOL],"fire",["earliest","class"]),
seg("The royal family was buried on the hill with gold, including a famous golden rhino.",[RHINO,GOLD],"wind",["royal","golden","rhino"]),
seg("Around 1290 the site was abandoned, probably because the climate turned drier.",[DROUGHT,MHILL],"fire",["1290","drier"]),
seg("Full story in Season Two, Episode Two. What does it mean when a ruler lives above everyone else?",[KING,VALLEY],"fire",["ruler","above"]),
]
H=["#UntoldHistory","#AfricanHistory","#Mapungubwe","#SouthAfrica","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Mapungubwe's Golden Rhino: South Africa's Gold Kingdom Before Zimbabwe | S02 EP02",
 "In 1933, a golden rhinoceros was found in royal burials on Mapungubwe Hill. The kingdom that made it traded gold and ivory across the Indian Ocean, then vanished around 1290.\n\nThe Stone City • Season 2, Episode 2: The Golden Rhino of Mapungubwe.\nDocumented: University of Pretoria excavations from 1933; UNESCO World Heritage listing (2003); glass bead finds. Debated: the rhino's meaning and the exact causes of abandonment.\n\nIf you discovered gold on a sacred hill, would you dig, or leave it alone?",H,
 "The golden rhino is on display at the Mapungubwe Collection, University of Pretoria. Episode 3: why the kings moved north to Great Zimbabwe."),
"R1":m(DATE,"R1","Mapungubwe's Golden Rhino: The 800-Year-Old Treasure Found in 1933 | S02 EP02",
 "The gold foil rhinoceros from the royal burials of Mapungubwe.\nDocumented: excavations from 1933."+"\n\nWhy does a one-horned rhino matter so much?",["#UntoldHistory","#AfricanHistory","#Mapungubwe","#SouthAfrica"],
 "The rhino is about 15 cm long, gold foil over a wooden core. Full story: S02 EP02."),
"R2":m(DATE,"R2","Why South African Schools Ignored the Mapungubwe Gold Kingdom | S02 EP02",
 "How an African gold kingdom stayed out of textbooks for decades.\nDocumented: Mapungubwe's excavation history and 2003 UNESCO listing."+"\n\nWhat else might be missing from your textbooks?",["#UntoldHistory","#AfricanHistory","#Mapungubwe","#SouthAfrica"],
 "South Africa's Order of Mapungubwe is one of the country's highest honours. Full story: S02 EP02."),
"R3":m(DATE,"R3","Mapungubwe Hill: Where Southern Africa's First Class Society Began | S02 EP02",
 "The king who moved to the hilltop around 1220, and what it meant.\nDocumented: archaeology of Mapungubwe. Debated: how the society was organised."+"\n\nWhat does it mean when a ruler lives above everyone else?",["#UntoldHistory","#AfricanHistory","#Mapungubwe","#HistoricalMystery"],
 "Researchers link Mapungubwe's abandonment around 1290 to a drier climate. Full story: S02 EP02."),
}
write(D,TAG,"S02E02",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
