import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-07"; D="days/"+DATE; TAG="S02 • EP. 01"
WALL="massive curved dry stone granite wall of Great Zimbabwe, chevron pattern along the top, golden light"
ENCL="aerial view of the Great Enclosure of Great Zimbabwe, elliptical stone walls among green trees"
HILL="Hill Complex of Great Zimbabwe, stone walls built among huge granite boulders on a hilltop, morning mist"
TOWER="conical stone tower inside the Great Enclosure of Great Zimbabwe, narrow passage, dramatic light"
BUILDERS="medieval southern African builders stacking shaped granite blocks without mortar, savanna, sunlight"
BLOCKS="close up of neatly stacked granite blocks in a dry stone wall, no mortar, texture"
KING="medieval southern African king in leopard skin and gold ornaments on a hilltop, attendants around him"
CATTLE="herd of cattle on a green southern African plateau at sunrise, medieval herders"
MAUCH="nineteenth century German explorer with a notebook standing before ancient stone ruins in Africa"
COLONIAL="colonial era officials in pith helmets examining stone ruins, 1890s photograph style, sepia"
ARCH="archaeologist in 1920s clothing excavating a trench beside stone walls, southern Africa"
GOLD="small gold beads and gold wire ornaments on a cloth, close up, warm light"
BIRD="carved soapstone bird on top of a stone pillar, Great Zimbabwe, dramatic sky"
PLATEAU="wide green Zimbabwean plateau with granite kopjes and msasa trees, golden hour"
FLAG="national flag of Zimbabwe waving in the wind with the soapstone bird emblem, blue sky"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="old map of southern Africa with the Zambezi and Limpopo rivers, candlelight"
EP=[
seg("Nearly a million granite blocks. Walls taller than a three-storey house. And not a single drop of mortar holding them together.",[WALL,BLOCKS],"wind",["million","taller","mortar"]),
seg("This is Great Zimbabwe. And for almost a hundred years, powerful people insisted that Africans could not have built it.",[ENCL,COLONIAL],"wind",["Great","Zimbabwe","insisted"]),
seg("Welcome to Season Two of Untold History Mysteries: The Stone City. Fourteen episodes about gold, kings, trade, and the lie that lasted a century.",[PLATEAU,GOLD],"fire",["Season","Two","lie"]),
seg("Great Zimbabwe sits on a plateau in the south of modern Zimbabwe. The name comes from the Shona words often translated as houses of stone.",[PLATEAU,WALL],"wind",["plateau","Shona","stone"],"ACT ONE • THE CITY"),
seg("Imagine arriving here in the thirteen hundreds. Smoke from hundreds of homes, cattle on the hills, traders arriving with cloth and beads, and above it all, the stone walls of the king.",[PLATEAU,HILL],"wind",["smoke","cattle","walls"]),
seg("The site has three main parts. The Hill Complex, built among giant boulders on a hilltop. The Great Enclosure in the valley below. And the valley ruins, where most people lived.",[HILL,ENCL],"wind",["Hill","Enclosure","valley"]),
seg("The outer wall of the Great Enclosure is about two hundred and fifty metres long. In places, it is over ten metres high and around five metres thick.",[WALL,ENCL],"wind",["metres","high","thick"]),
seg("Inside, a narrow passage runs between two walls toward a solid conical tower about nine metres tall. Nobody knows exactly what it was for. That mystery has its own episode.",[TOWER,ENCL],"wind",["passage","tower","mystery"]),
seg("It is the largest ancient stone structure in Africa south of the Sahara. And it was built over several centuries, roughly from the eleven hundreds to the fourteen hundreds.",[ENCL,PLATEAU],"fire",["largest","centuries","fourteen"]),
seg("How do you build that without mortar? The builders split granite from the hills using heat and the natural layers of the rock, shaped the blocks, and stacked them with incredible skill.",[BUILDERS,BLOCKS],"wind",["granite","heat","stacked"],"ACT TWO • THE BUILDERS"),
seg("There are no straight lines and no right angles. The builders worked with the shape of the land, curving walls around boulders instead of clearing them away.",[HILL,WALL],"fire",["straight","curving","boulders"]),
seg("The walls lean slightly inward as they rise. Their curves follow the land. Along the top of the great wall runs a decorative chevron pattern.",[WALL,BLOCKS],"wind",["lean","curves","chevron"]),
seg("At its peak, around the thirteen and fourteen hundreds, Great Zimbabwe may have been home to many thousands of people. Estimates range widely, and the exact number is debated.",[PLATEAU,CATTLE],"fire",["peak","thousands","debated"]),
seg("Many archaeologists think the Hill Complex was the home of the ruler and a centre of ritual, while the Great Enclosure may have been a royal residence too. These interpretations are still debated.",[HILL,ENCL],"fire",["ruler","ritual","debated"]),
seg("Its rulers grew rich on cattle and on something the whole Indian Ocean wanted: gold.",[CATTLE,GOLD],"wind",["cattle","Indian","gold"]),
seg("Archaeologists have found glass beads from India, pottery from Persia, and porcelain from China at Great Zimbabwe. This was a capital connected to the world.",[GOLD,ARCH],"fire",["India","Persia","China"]),
seg("Gold from the plateau flowed east to the Indian Ocean coast, to Swahili trading cities like Kilwa, and from there across the sea. Great Zimbabwe sat at the start of that chain of trade.",[GOLD,MAP],"wind",["east","Swahili","Kilwa"]),
seg("So who built it? The archaeological answer is clear. The ancestors of the Shona people, Bantu-speaking Africans who lived on this plateau.",[BUILDERS,KING],"fire",["ancestors","Shona","Bantu"],"ACT THREE • THE LIE"),
seg("But when Europeans arrived in the late eighteen hundreds, many refused to accept that answer.",[COLONIAL,MAUCH],"wind",["Europeans","refused"]),
seg("In 1871, the German explorer Karl Mauch reached the ruins. He claimed they were a copy of the Queen of Sheba's palace, and that a wooden beam smelled like cedar from Lebanon.",[MAUCH,WALL],"wind",["1871","Mauch","Sheba"]),
seg("The cedar claim was never proven. Later analysis suggested the wood was local. But the story spread anyway, because people wanted to believe it.",[MAUCH,SCHOL],"fire",["cedar","local","believe"]),
seg("Others suggested Phoenicians, Arabs, or the biblical King Solomon. Anyone, it seemed, except Africans.",[COLONIAL,MAP],"fire",["Phoenicians","Solomon","except"]),
seg("Why? Because colonisation needed a story. If Africans had built a great civilisation, then the claim that Europeans were bringing civilisation would collapse.",[COLONIAL,SCHOL],"fire",["colonisation","story","collapse"]),
seg("In the 1890s, after Cecil Rhodes's company took the territory, treasure hunters dug through the site looking for gold, destroying layers that archaeologists would have needed.",[COLONIAL,HILL],"wind",["Rhodes","treasure","destroying"]),
seg("One early excavator, Richard Hall, cleared away metres of deposits from the Great Enclosure, removing exactly the evidence that would have dated it. It was a disaster for archaeology.",[COLONIAL,ENCL],"wind",["Hall","cleared","disaster"]),
seg("Then, in 1905, the archaeologist David Randall-MacIver excavated properly. His conclusion was blunt: the ruins were African and medieval.",[ARCH,ENCL],"fire",["1905","Randall-MacIver","African"],"ACT FOUR • THE EVIDENCE"),
seg("In 1929, Gertrude Caton-Thompson excavated again. She reached the same conclusion, and said the evidence was unanimous.",[ARCH,WALL],"fire",["1929","Caton-Thompson","unanimous"],"DOCUMENTED: CATON-THOMPSON 1929"),
seg("Later radiocarbon dating confirmed the timeline. The pottery, the burials, the building styles all fit local African cultures.",[ARCH,BLOCKS],"fire",["radiocarbon","pottery","local"]),
seg("Shona oral traditions had always remembered the site as an ancestral place. Local people never needed an excavation to know who built it.",[KING,PLATEAU],"fire",["Shona","oral","ancestral"]),
seg("And yet, the myth did not die. Decades later, under white minority rule in Rhodesia, official guidebooks were pressured to stay vague about who built the site.",[COLONIAL,SCHOL],"wind",["myth","Rhodesia","vague"]),
seg("Some archaeologists who spoke clearly about African origins faced censorship or left the country. That story gets its own episode at the end of this season.",[SCHOL,ARCH],"fire",["censorship","left","season"]),
seg("When the country won independence in 1980, it took its name from the ruins. Zimbabwe. And the soapstone bird found at the site went onto the national flag.",[FLAG,BIRD],"fire",["1980","Zimbabwe","flag"]),
seg("Today, Great Zimbabwe is a UNESCO World Heritage Site, and one of the most important symbols in Africa.",[ENCL,PLATEAU],"wind",["UNESCO","symbols","Africa"]),
seg("But Great Zimbabwe was not the first. A few hundred kilometres south, on the Limpopo River, an earlier kingdom had already grown rich on gold, and buried its kings with a golden rhinoceros.",[GOLD,MAP],"wind",["Limpopo","earlier","rhinoceros"],"NEXT • THE GOLDEN RHINO"),
seg("For now, one question. Why is it so hard for some people to accept who built something great?",[WALL,COLONIAL],"fire",["hard","accept","built"]),
]
R1=[
seg("Nearly a million granite blocks, walls over ten metres high, and no mortar at all.",[WALL,BLOCKS],"wind",["million","ten","mortar"]),
seg("This is Great Zimbabwe, built by the ancestors of the Shona people between about 1100 and 1450.",[ENCL,BUILDERS],"wind",["Great","Zimbabwe","Shona"]),
seg("Its outer wall runs about two hundred and fifty metres and is around five metres thick.",[WALL,PLATEAU],"fire",["two","hundred","fifty"]),
seg("The builders split granite with heat and stacked it with incredible precision.",[BUILDERS,BLOCKS],"wind",["heat","precision"]),
seg("It is the largest ancient stone structure in Africa south of the Sahara.",[ENCL,PLATEAU],"fire",["largest","Sahara"]),
seg("The walls follow the land, curving around boulders with no straight lines.",[HILL,WALL],"wind",["curving","boulders"]),
seg("Full story in Season Two, Episode One. How did they keep it standing for eight hundred years?",[WALL,ENCL],"fire",["standing","eight","hundred"]),
]
R2=[
seg("A German explorer looked at African stone ruins and decided they belonged to the Queen of Sheba.",[MAUCH,WALL],"wind",["German","Queen","Sheba"]),
seg("Karl Mauch reached Great Zimbabwe in 1871 and claimed a wooden beam smelled of Lebanese cedar.",[MAUCH,ENCL],"wind",["Mauch","1871","cedar"]),
seg("Others credited Phoenicians, Arabs, or King Solomon. Anyone except Africans.",[COLONIAL,MAP],"fire",["Phoenicians","except"]),
seg("Archaeologists proved the site African and medieval in 1905 and again in 1929.",[ARCH,WALL],"fire",["1905","1929"]),
seg("But the myth served colonial power, so it survived for decades.",[COLONIAL,SCHOL],"fire",["myth","colonial"]),
seg("Early treasure hunters even destroyed evidence while digging for gold.",[COLONIAL,HILL],"wind",["treasure","destroyed"]),
seg("Full story in Season Two, Episode One. Why do myths outlive the evidence?",[WALL,COLONIAL],"fire",["myths","evidence"]),
]
R3=[
seg("A country named itself after a ruin, and put a stone bird on its flag.",[FLAG,BIRD],"wind",["country","ruin","flag"]),
seg("When Zimbabwe won independence in 1980, it took its name from Great Zimbabwe.",[FLAG,ENCL],"wind",["1980","Great","Zimbabwe"]),
seg("The name comes from Shona words often translated as houses of stone.",[WALL,PLATEAU],"fire",["Shona","houses","stone"]),
seg("The bird on the flag is based on carved soapstone birds found at the site.",[BIRD,FLAG],"wind",["soapstone","birds"]),
seg("For a nation emerging from colonial rule, the ruins were proof of a great African past.",[ENCL,KING],"fire",["colonial","proof","past"]),
seg("Today the site is a UNESCO World Heritage Site and a national symbol.",[ENCL,FLAG],"fire",["UNESCO","symbol"]),
seg("Full story in Season Two, Episode One. What would you name a nation after?",[FLAG,WALL],"fire",["name","nation"]),
]
H=["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#HistoricalMystery","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Great Zimbabwe: Who Really Built Africa's Stone City Without Mortar? | S02 EP01",
 "Nearly a million granite blocks, walls over ten metres high, and no mortar. Great Zimbabwe was built by the ancestors of the Shona people, yet colonial writers credited the Queen of Sheba, Phoenicians, anyone but Africans.\n\nThe Stone City • Season 2, Episode 1: The City Without Mortar.\nDocumented: excavations by Randall-MacIver (1905) and Caton-Thompson (1929); radiocarbon dating; UNESCO World Heritage listing. Debated: the city's peak population.\n\nWhy is it so hard for some people to accept who built something great?",H,
 "Season 2 runs 14 episodes. Episode 2 goes south to Mapungubwe, the earlier gold kingdom on the Limpopo, and its famous golden rhino."),
"R1":m(DATE,"R1","Great Zimbabwe: A Million Granite Blocks and Not a Drop of Mortar | S02 EP01",
 "How the builders of Great Zimbabwe raised walls over ten metres high without mortar.\nDocumented: archaeology of the Great Enclosure and Hill Complex."+"\n\nHow did they keep it standing for eight hundred years?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#AncientEngineering"],
 "The Great Enclosure's outer wall is often estimated at around 15,000 tonnes of stone. Full story: S02 EP01."),
"R2":m(DATE,"R2","Karl Mauch and the Queen of Sheba Myth About Great Zimbabwe | S02 EP01",
 "How a nineteenth-century explorer started a myth about Great Zimbabwe.\nDocumented: Mauch's 1871 visit; excavations of 1905 and 1929 disproved the claims."+"\n\nWhy do myths outlive the evidence?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#MythBusting"],
 "Gertrude Caton-Thompson concluded in 1929 that every piece of evidence pointed to African builders. Full story: S02 EP01."),
"R3":m(DATE,"R3","Why Zimbabwe Named Itself After a Ruin and Put a Stone Bird on Its Flag | S02 EP01",
 "Great Zimbabwe as a national symbol after independence in 1980.\nDocumented: the national flag and name."+"\n\nWhat would you name a nation after?",["#UntoldHistory","#AfricanHistory","#GreatZimbabwe","#Heritage"],
 "Several of the soapstone birds were taken abroad and later returned to Zimbabwe. Their story is in Episode 5."),
}
write(D,TAG,"S02E01",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
