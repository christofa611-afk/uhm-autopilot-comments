import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-13"; D="days/"+DATE; TAG="S04 • EP. 10"
MINARET="the tall mud-brick minaret of the Grand Mosque of Agadez with wooden beams sticking out, blue sky"
AGADEZ="old town of Agadez, Niger, with mud-brick houses and narrow lanes, aerial view"
AIR="Aïr Mountains of Niger with dark volcanic peaks rising from the desert"
SULTAN="Sultan of Agadez in white robes and turban on horseback with attendants, ceremony"
CARAVAN="camel caravan arriving at Agadez from the desert, dust, sunset"
TUAREG="Tuareg men in indigo robes and veils with camels at a market"
MARKET="busy market in Agadez with camels, salt, cloth and traders"
SALT="slabs of salt from Bilma loaded on camels, Niger"
BILMA="Bilma oasis in Niger with salt pans and palm trees"
CROSS="Agadez silver cross pendant, Tuareg jewellery, close up"
SILVERSMITH="Tuareg silversmith crafting jewellery by hand in a workshop"
LEO="sixteenth century traveller Leo Africanus in robes writing his description of Africa"
ASKIA="Songhai emperor Askia Muhammad in rich robes with a court, fifteenth century"
ROCKART="ancient rock engravings of giraffes in the Aïr Mountains, Niger"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="old map of Saharan trade routes through Agadez, candlelight"
DESERT="Ténéré desert of Niger, flat golden sand to the horizon"
EP=[
seg("In the middle of the Sahara stands a mud-brick tower almost thirty metres tall, its walls bristling with wooden beams. For five hundred years it has guided caravans to one city: Agadez.",[MINARET,CARAVAN],"wind",["thirty metres","five hundred","Agadez"]),
seg("Agadez was a crossroads where routes from North Africa, the Niger River and Lake Chad met. Whoever controlled it controlled the desert trade. And that raised a hard question: protection, or freedom?",[MAP,AGADEZ],"fire",["crossroads","controlled","freedom"]),
seg("Last episode, we explored the water laws that kept desert travellers alive. Now we go to a city that existed because of those travellers.",[CARAVAN,DESERT],"fire",["water","city","travellers"],"ACT ONE • THE CROSSROADS"),
seg("Agadez sits at the southern edge of the Aïr Mountains, in what is now Niger. The Aïr is a highland of volcanic peaks with valleys that catch rain, making it a rare green refuge in the Sahara.",[AIR,AGADEZ],"wind",["Aïr","Niger","refuge"]),
seg("People have lived in the Aïr for thousands of years. Ancient rock engravings show giraffes, elephants and cattle from a time when the Sahara was greener.",[ROCKART,AIR],"fire",["thousands","engravings","greener"]),
seg("When the Sahara dried, roughly five thousand years ago, the Aïr remained a place where people and herds could survive, a natural fortress and oasis in one.",[AIR,ROCKART],"wind",["dried","five thousand","fortress"]),
seg("The Tuareg, Berber-speaking nomadic peoples, became the dominant power in the region. They controlled the routes, guided caravans, and protected or raided them.",[TUAREG,CARAVAN],"wind",["Tuareg","routes","raided"]),
seg("Tuareg society was organised into confederations, each with noble families, vassal groups and craftspeople. Women held notable status, often owning property, and the men, not the women, wore the veil.",[TUAREG,SILVERSMITH],"fire",["confederations","women","veil"]),
seg("Agadez rose as a city in the fifteenth century. Tradition says the Tuareg confederations chose a sultan from outside their own rival groups, to serve as a neutral arbiter.",[SULTAN,AGADEZ],"fire",["fifteenth","sultan","neutral"],"ACT TWO • THE SULTAN"),
seg("That is a fascinating decision. Rather than one group ruling the others, they created a neutral office above them, to settle disputes and manage trade. The Sultanate of Agadez still exists today, in a ceremonial role.",[SULTAN,TUAREG],"wind",["neutral","disputes","today"]),
seg("The sultan's power depended on the Tuareg's support. He collected taxes from caravans, judged disputes, and represented the city to outside powers.",[SULTAN,MARKET],"fire",["support","taxes","judged"]),
seg("Imagine Agadez at its height. Merchants from Cairo, Tripoli, Gao and Kano in its markets. Camels by the thousand. Languages from across the desert mixing in its lanes.",[MARKET,AGADEZ],"wind",["Cairo","Kano","languages"]),
seg("Our sources include Leo Africanus, a traveller who visited around 1510 and described Agadez's merchants and markets, as well as the city's own chronicles and Tuareg traditions.",[LEO,SCHOL],"wind",["Leo Africanus","1510","chronicles"]),
seg("Leo Africanus wrote that the people of Agadez were mostly foreign merchants and craftsmen, and that the king was surrounded by guards. He was impressed by the city's wealth, despite its harsh setting.",[LEO,SULTAN],"fire",["merchants","guards","wealth"]),
seg("Around 1500, the Songhai emperor Askia Muhammad conquered Agadez and made it pay tribute. The city's trade passed through Songhai control for decades.",[ASKIA,AGADEZ],"fire",["1500","Askia","tribute"]),
seg("What was traded? Salt from Bilma and other Saharan pans. Dates. Leather goods. Cloth. Horses. Goods from North Africa and the Mediterranean. And, tragically, enslaved people crossing the desert northward.",[SALT,MARKET],"wind",["salt","dates","enslaved"],"ACT THREE • THE TRADE"),
seg("Agadez was also a gateway for pilgrims crossing toward Mecca, and for scholars carrying books between the Niger and North Africa. Ideas travelled with the salt.",[CARAVAN,MAP],"wind",["pilgrims","scholars","ideas"]),
seg("Caravans to Bilma were especially famous. Each year, huge salt caravans, called the azalai or taghlamt, crossed the Ténéré desert east of the Aïr to bring back salt.",[BILMA,DESERT],"fire",["Bilma","azalai","Ténéré"]),
seg("The Ténéré is one of the harshest parts of the Sahara, a sea of flat sand. Caravans timed their crossing carefully and moved in huge groups for safety.",[DESERT,CARAVAN],"wind",["harshest","timed","safety"]),
seg("At the Ténéré's heart once stood a single acacia tree, the Tree of Ténéré, the only tree for hundreds of kilometres, used as a landmark by caravans. In 1973, a truck driver knocked it down. Its remains are now in a museum in Niamey.",[DESERT,SCHOL],"fire",["Tree of Ténéré","1973","museum"]),
seg("Now the dilemma. Caravans that paid for Tuareg protection travelled safely. Those that did not risked being raided. Protection was a service, and a tax, and sometimes it looked like both.",[TUAREG,CARAVAN],"fire",["protection","raided","tax"],"ACT FOUR • PROTECTION OR FREEDOM"),
seg("For the Tuareg, protection payments were fair compensation for guiding, guarding and allowing passage through their lands. From their point of view, caravans were guests who owed something for safe passage.",[TUAREG,CARAVAN],"wind",["compensation","guarding","guests"]),
seg("For merchants, paying for protection reduced risk but cut profits. Refusing kept profits but risked everything. Most paid.",[MARKET,CARAVAN],"wind",["merchants","risk","paid"]),
seg("In return, the system kept the desert routes open for centuries. Agadez's Grand Mosque, built in 1515 and rebuilt in the 1840s, still stands as the tallest mud-brick minaret in the world.",[MINARET,AGADEZ],"fire",["routes","1515","tallest"]),
seg("Every year, the minaret is carefully replastered with fresh mud, using the protruding beams as permanent scaffolding. Its survival is a community effort.",[MINARET,AGADEZ],"fire",["replastered","scaffolding","community"]),
seg("Agadez's historic centre became a UNESCO World Heritage Site in 2013, praised for its earthen architecture and its role in trans-Saharan trade.",[AGADEZ,MINARET],"wind",["UNESCO","2013","earthen"]),
seg("Tuareg silversmiths in Agadez still make the famous Agadez cross, a silver pendant passed from fathers to sons. Its origins are debated, but it has become a symbol of Tuareg identity.",[CROSS,SILVERSMITH],"fire",["silversmiths","cross","identity"]),
seg("In the twentieth century, French colonial rule and later Tuareg rebellions reshaped the region. The old caravan economy declined as trucks replaced camels.",[AGADEZ,TUAREG],"wind",["colonial","rebellions","trucks"]),
seg("Today, Agadez remains a crossroads, for migrants heading north toward the Mediterranean. The routes have changed purpose, but the city's role as a gateway continues.",[AGADEZ,DESERT],"wind",["migrants","gateway","continues"]),
seg("Next episode, a king crosses the desert from Lake Chad to Mecca. In the 1570s, Mai Idris Alooma of Bornu made the pilgrimage, and brought home new ideas and weapons.",[CARAVAN,MAP],"wind",["Mecca","Idris Alooma","Bornu"],"NEXT • THE ROAD TO MECCA"),
seg("For now, one question. Would you pay strangers to protect you, knowing they might be the danger if you refused?",[TUAREG,CARAVAN],"fire",["pay","protect","danger"]),
]
H=["#UntoldHistory","#AfricanHistory","#Agadez","#Niger","#HistoryDocumentary"]
R1=[
seg("In the middle of the Sahara stands a mud-brick tower almost thirty metres high.",[MINARET,DESERT],"wind",["mud-brick","thirty"]),
seg("The minaret of Agadez's Grand Mosque is the tallest mud-brick minaret in the world.",[MINARET,AGADEZ],"fire",["Agadez","tallest"]),
seg("First built in 1515 and rebuilt in the 1840s.",[MINARET,SCHOL],"wind",["1515","1840s"]),
seg("Its wooden beams are used as scaffolding to replaster it.",[MINARET,MINARET],"fire",["beams","scaffolding"]),
seg("For centuries, it guided caravans across the desert to the city.",[CARAVAN,MINARET],"wind",["guided","caravans"]),
seg("Agadez's old town is a UNESCO World Heritage Site.",[AGADEZ,MINARET],"fire",["UNESCO","Heritage"]),
seg("Built of earth, still standing.",[MINARET,AGADEZ],"wind",["earth","standing"]),
seg("Full story in Season Four, Episode Ten. How does a mud tower last five centuries?",[MINARET,AGADEZ],"fire",["mud","centuries"]),
]
R2=[
seg("The Tuareg of the Aïr chose a sultan from outside their own rival groups.",[SULTAN,TUAREG],"wind",["Tuareg","sultan"]),
seg("Tradition says it was to have a neutral arbiter above them.",[SULTAN,SCHOL],"fire",["neutral","arbiter"]),
seg("The Sultan of Agadez settled disputes and collected taxes from caravans.",[SULTAN,MARKET],"wind",["disputes","taxes"]),
seg("His power depended on Tuareg support.",[TUAREG,SULTAN],"fire",["power","support"]),
seg("The sultanate dates back to the fifteenth century.",[AGADEZ,SULTAN],"wind",["fifteenth","century"]),
seg("It still exists today, in a ceremonial role.",[SULTAN,MINARET],"fire",["exists","ceremonial"]),
seg("A neutral ruler as a solution to rivalry.",[SULTAN,TUAREG],"wind",["neutral","rivalry"]),
seg("Agadez rose around this office.",[AGADEZ,MINARET],"wind",["Agadez","office"]),
seg("Caravans paid it for passage.",[CARAVAN,SULTAN],"fire",["caravans","passage"]),
seg("Full story in Season Four, Episode Ten. Could a neutral leader solve rivalries today?",[SULTAN,TUAREG],"fire",["neutral","today"]),
]
R3=[
seg("Every year, huge salt caravans crossed one of the harshest deserts on earth.",[SALT,DESERT],"wind",["salt","harshest"]),
seg("They travelled from the Aïr Mountains across the Ténéré to Bilma.",[AIR,BILMA],"fire",["Ténéré","Bilma"]),
seg("The Ténéré is a sea of flat sand with almost no landmarks.",[DESERT,DESERT],"wind",["flat","landmarks"]),
seg("Caravans moved in huge groups for safety, timing their crossing carefully.",[CARAVAN,DESERT],"fire",["groups","timing"]),
seg("They brought back salt and dates to sell across the Sahel.",[SALT,MARKET],"wind",["salt","dates"]),
seg("Some salt caravans still make this crossing today.",[CARAVAN,SALT],"fire",["still","today"]),
seg("A tradition centuries old, still moving.",[CARAVAN,DESERT],"wind",["tradition","moving"]),
seg("Full story in Season Four, Episode Ten. Would you join a salt caravan across the Ténéré?",[CARAVAN,DESERT],"fire",["join","Ténéré"]),
]
meta={
"EP":m(DATE,"EP","Agadez: The Sahara Crossroads Ruled by a Sultan Chosen by the Tuareg | S04 EP10",
 "At the edge of Niger's Aïr Mountains, Agadez grew in the 15th century where trade routes crossed. Tuareg confederations chose a neutral sultan, caravans paid for protection, and the world's tallest mud-brick minaret still guides travellers.\n\nAgainst the Odds • Season 4, Episode 10: Agadez and the Crossroads.\nDocumented: Leo Africanus (c.1510); UNESCO World Heritage listing (2013). Tradition: the choosing of the sultan.\n\nWould you pay strangers to protect you, knowing they might be the danger if you refused?",H,
 "The Sultanate of Agadez still exists in a ceremonial role. Episode 11: Mai Idris Alooma's pilgrimage from Bornu."),
"R1":m(DATE,"R1","Agadez Grand Mosque: The Tallest Mud-Brick Minaret in the World | S04 EP10",
 "Earthen architecture in the heart of the Sahara.\nDocumented: UNESCO World Heritage Site."+"\n\nHow does a mud tower last five centuries?",["#UntoldHistory","#AfricanHistory","#Agadez","#Niger"],
 "The protruding beams serve as permanent scaffolding. Full story: S04 EP10."),
"R2":m(DATE,"R2","The Sultan of Agadez: A Neutral Ruler Chosen by Rival Tuareg Groups | S04 EP10",
 "A centuries-old solution to desert rivalry.\nTradition and documented history."+"\n\nCould a neutral leader solve rivalries today?",["#UntoldHistory","#AfricanHistory","#Tuareg","#Niger"],
 "The sultanate dates to the 15th century. Full story: S04 EP10."),
"R3":m(DATE,"R3","The Salt Caravans of the Ténéré: Crossing Niger's Harshest Desert | S04 EP10",
 "From the Aïr to Bilma and back.\nDocumented: historical and modern accounts."+"\n\nWould you join a salt caravan across the Ténéré?",["#UntoldHistory","#Sahara","#Niger","#Survival"],
 "Some salt caravans still cross to Bilma today. Full story: S04 EP10."),
}
write(D,TAG,"S04E10",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
