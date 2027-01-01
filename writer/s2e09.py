import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-01-15"; D="days/"+DATE; TAG="S02 • EP. 09"
ZAMBEZI="the Zambezi River valley with green hills and a wide river, aerial view"
MUTOTA="medieval southern African prince in leopard skin leading warriors and families north across hills, dramatic sky"
SALT="people collecting salt from a dry pan in the Zambezi valley, medieval southern Africa, harsh sun"
COURT="medieval southern African royal court in a stockade of wooden poles and stone, king seated, attendants kneeling"
KING="medieval southern African king in leopard skin and gold ornaments seated on a mat, attendants around him"
GOLDMINE="medieval southern African miners digging a narrow shaft into a hillside for gold ore, firelight"
GOLD="small gold beads and gold wire ornaments on a cloth, close up, warm light"
FEIRA="riverside trading fair with thatched huts, African and Swahili traders exchanging cloth and gold"
SPIRIT="southern African spirit medium in a trance, wearing beads and cloth, firelight, ceremony"
FIRE="royal fire burning in a sacred hut, southern Africa, attendants watching, night"
WARRIORS="southern African warriors with shields and spears marching through the bush, wide shot"
COUNCIL="southern African elders in a council meeting under a tree, serious faces, medieval"
HILLS="rugged green hills of northern Zimbabwe with granite outcrops at sunrise"
COAST="Swahili dhow ship sailing along the East African coast, medieval era, turquoise sea"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="old map of southern Africa with the Zambezi and Limpopo rivers, candlelight"
ENCL="aerial view of the Great Enclosure of Great Zimbabwe, elliptical stone walls among green trees"
PORTREC="sixteenth century Portuguese chronicler writing a report by candlelight"
EP=[
seg("A prince went looking for salt, and founded an empire instead. At least, that is how the tradition tells it.",[MUTOTA,SALT],"wind",["salt","founded","empire"]),
seg("His name was Nyatsimba Mutota. And the kingdom he founded, Mutapa, would control the gold of the Zambezi, and face the Portuguese empire head on.",[MUTOTA,ZAMBEZI],"wind",["Nyatsimba","Mutota","Mutapa"]),
seg("Last episode, we saw Great Zimbabwe slowly empty. Its people did not vanish. Some went southwest to Khami. Others went north. This is the northern story.",[ENCL,MUTOTA],"fire",["empty","southwest","north"],"ACT ONE • THE JOURNEY NORTH"),
seg("Our sources here are a mix. Shona oral traditions recorded later, and Portuguese reports from the fifteen hundreds onward. Both have their own biases, and dates are approximate.",[SCHOL,PORTREC],"fire",["oral","Portuguese","approximate"]),
seg("Tradition says that around the 1430s or 1440s, Mutota led an expedition north from the Great Zimbabwe region. One reason given is a shortage of salt.",[MUTOTA,HILLS],"wind",["1430s","north","salt"]),
seg("Salt matters more than you might think. People and cattle need it to survive, and on the inland plateau it was scarce. The Zambezi valley had salt pans.",[SALT,ZAMBEZI],"fire",["survive","scarce","pans"]),
seg("Historians see a bigger picture behind the salt story. The north offered gold, ivory, and access to the trade routes now running along the Zambezi to the coast.",[GOLDMINE,ZAMBEZI],"wind",["gold","ivory","Zambezi"]),
seg("Mutota's forces conquered or absorbed the peoples of the region. Tradition says they called him Mwenemutapa, often translated as lord of the conquered lands, or master of the pillaged lands.",[WARRIORS,KING],"wind",["conquered","Mwenemutapa","lord"]),
seg("That title became the name of the kingdom and its rulers. The Portuguese wrote it as Monomotapa, and for centuries it appeared on European maps as a land of fabulous gold.",[MAP,GOLD],"fire",["Monomotapa","maps","fabulous"]),
seg("Mutota died around 1450, and his son Matope continued the expansion. At its height, Mutapa's influence stretched from the plateau to the Indian Ocean coast.",[KING,MAP],"wind",["Matope","expansion","coast"],"ACT TWO • THE KINGDOM"),
seg("How was it run? The Mutapa ruler sat at the centre of a network of chiefs and provinces. He received tribute in gold, ivory, cattle, and goods.",[COURT,COUNCIL],"fire",["network","chiefs","tribute"]),
seg("Unlike Great Zimbabwe, the Mutapa capital did not have huge stone walls. The rulers lived in large enclosures of wooden poles, clay, and some stonework. Power was shown in ceremony, not granite.",[COURT,KING],"fire",["poles","ceremony","granite"]),
seg("Portuguese visitors later described the court in detail: the king receiving visitors who approached on their knees, clapping in a special rhythm, and speaking only when allowed.",[COURT,PORTREC],"wind",["knees","clapping","allowed"]),
seg("They also described a royal fire, kept burning as a symbol of the kingdom. When a ruler died, it was put out, and a new one was lit for his successor.",[FIRE,KING],"fire",["royal","fire","successor"]),
seg("And then there were the spirit mediums. In Shona belief, the spirits of past rulers, called mhondoro, could speak through chosen people, giving guidance and approving or criticising kings.",[SPIRIT,FIRE],"wind",["spirit","mhondoro","approving"],"ACT THREE • THE SPIRITS"),
seg("Think about what that means politically. A king's legitimacy depended partly on the voice of his ancestors, spoken through a medium the king did not fully control.",[SPIRIT,KING],"fire",["legitimacy","ancestors","control"]),
seg("Mutota himself became one of the most important ancestral spirits in the region. Mediums claiming to speak for him have been respected in Zimbabwe for centuries, even into modern times.",[SPIRIT,HILLS],"fire",["Mutota","ancestral","modern"]),
seg("Mediums played a role in later resistance to colonial rule, too. A founder who died over five hundred years ago could still shape politics. That is a long shadow.",[SPIRIT,WARRIORS],"fire",["resistance","five","shadow"]),
seg("Historians still debate how far the Mutapa state really reached. Portuguese writers sometimes exaggerated its size to impress readers back home, or to justify their own plans for it.",[MAP,PORTREC],"fire",["debate","exaggerated","justify"]),
seg("Now the gold. Mutapa's wealth came from many small mines and river workings across its territory. Ordinary people mined in the dry season, when farming slowed.",[GOLDMINE,GOLD],"wind",["mines","dry","season"],"ACT FOUR • THE GOLD"),
seg("Gold was traded at markets, often called fairs, along the rivers. Swahili and later Portuguese traders came to these fairs with cloth, beads and other goods.",[FEIRA,COAST],"wind",["fairs","Swahili","cloth"]),
seg("The Mutapa ruler tried to control the trade by controlling where and how traders could operate. Foreigners needed permission, and paid for it.",[KING,FEIRA],"fire",["control","permission","paid"]),
seg("Gold was also used at home, worked into beads, wire and ornaments for the elite. Not every grain went to the coast.",[GOLD,COURT],"wind",["beads","ornaments","coast"]),
seg("That system worked well with Swahili merchants, who had dealt with inland kings for centuries. But a new kind of trader was about to arrive, one who wanted not just to trade, but to rule.",[COAST,PORTREC],"fire",["Swahili","centuries","rule"]),
seg("Next episode, the Portuguese reach the coast of Mutapa, build forts at Sofala, Sena and Tete, and try to take the gold for themselves.",[COAST,FEIRA],"wind",["Portuguese","forts","gold"],"NEXT • THE PORTUGUESE AND THE GOLD"),
seg("For now, one question. Would you trust a king whose power depended on the approval of his ancestors' spirits, or would that make him more trustworthy?",[SPIRIT,KING],"fire",["trust","spirits","trustworthy"]),
]
adds=[(5,seg("Imagine the journey: families, cattle, warriors and spirit mediums moving through hills and river valleys, setting up new villages as they went.",[MUTOTA,HILLS],"wind",["families","cattle","villages"])),
(10,seg("The Portuguese name stuck so firmly that European writers later imagined Monomotapa as a vast empire covering half of southern Africa. The reality was smaller, but still powerful.",[MAP,SCHOL],"fire",["imagined","vast","powerful"])),
(15,seg("The Portuguese were struck by how much respect the ruler commanded. One wrote that no one dared to look at him directly without permission.",[COURT,PORTREC],"wind",["respect","dared","permission"])),
(20,seg("Kings sometimes faced challenges from mediums, and mediums sometimes faced pressure from kings. It was a balance of power between the living and the dead.",[SPIRIT,COUNCIL],"fire",["challenges","balance","living"])),
(25,seg("The Mutapa state was never fully centralised. Powerful provincial chiefs, sometimes royal relatives, could break away. That weakness would matter later.",[COUNCIL,WARRIORS],"fire",["centralised","provincial","later"])),
(28,seg("Mutapa is often treated as a footnote to Portuguese history. In reality, it was an African state that set the terms for decades, and the Portuguese had to adapt to it.",[KING,SCHOL],"fire",["footnote","terms","adapt"]))]
for i,sg in sorted(adds,reverse=True): EP.insert(min(i,len(EP)-2),sg)
R1=[
seg("A prince went north looking for salt and founded a kingdom of gold.",[MUTOTA,SALT],"wind",["salt","kingdom","gold"]),
seg("Tradition says Nyatsimba Mutota left the Great Zimbabwe region around the 1430s or 1440s.",[MUTOTA,HILLS],"wind",["Nyatsimba","Mutota","1440s"]),
seg("The Zambezi valley had salt, gold, ivory and trade routes to the coast.",[ZAMBEZI,GOLDMINE],"fire",["salt","gold","coast"]),
seg("His title, Mwenemutapa, became the name of the kingdom.",[KING,COURT],"wind",["Mwenemutapa","kingdom"]),
seg("The Portuguese wrote it Monomotapa, a name that appeared on European maps for centuries.",[MAP,GOLD],"fire",["Monomotapa","maps"]),
seg("Dates come from oral tradition and are approximate.",[SCHOL,SPIRIT],"wind",["oral","approximate"]),
seg("Historians think gold, ivory and trade routes mattered just as much as salt.",[GOLDMINE,ZAMBEZI],"fire",["gold","ivory"]),
seg("Full story in Season Two, Episode Nine. Salt or gold, which really drove him north?",[MUTOTA,ZAMBEZI],"fire",["salt","gold"]),
]
R2=[
seg("In the Mutapa kingdom, dead kings could still speak.",[SPIRIT,FIRE],"wind",["dead","kings","speak"]),
seg("Shona belief held that royal ancestral spirits, called mhondoro, spoke through spirit mediums.",[SPIRIT,KING],"fire",["mhondoro","mediums"]),
seg("Mediums could approve or criticise a living king.",[SPIRIT,COURT],"fire",["approve","criticise"]),
seg("The founder, Nyatsimba Mutota, became one of the most important of these spirits.",[MUTOTA,SPIRIT],"wind",["Mutota","important"]),
seg("Mediums later played roles in resistance to colonial rule.",[SPIRIT,WARRIORS],"fire",["resistance","colonial"]),
seg("A founder's influence lasting five centuries is a remarkable thing.",[HILLS,SPIRIT],"wind",["five","centuries"]),
seg("Kings and mediums balanced each other, the living and the dead sharing power.",[KING,SPIRIT],"wind",["balanced","living"]),
seg("Full story in Season Two, Episode Nine. Would ancestors make better advisers than politicians?",[SPIRIT,COUNCIL],"fire",["ancestors","advisers"]),
]
R3=[
seg("Visitors to the Mutapa king approached on their knees, clapping in rhythm.",[COURT,KING],"wind",["knees","clapping"]),
seg("Portuguese accounts from the fifteen hundreds describe this royal etiquette in detail.",[PORTREC,COURT],"fire",["Portuguese","etiquette"]),
seg("No one spoke to the king without permission.",[COURT,COUNCIL],"wind",["spoke","permission"]),
seg("A royal fire burned as a symbol of the kingdom, put out when a king died.",[FIRE,KING],"fire",["royal","fire"]),
seg("A new fire was lit for each new ruler.",[FIRE,COURT],"wind",["new","ruler"]),
seg("Power was shown through ceremony rather than stone walls.",[COURT,KING],"fire",["ceremony","walls"]),
seg("Clapping as a respectful greeting is still common in Zimbabwe today.",[COUNCIL,COURT],"wind",["clapping","today"]),
seg("Full story in Season Two, Episode Nine. What rituals of power still exist today?",[FIRE,COURT],"fire",["rituals","today"]),
]
H=["#UntoldHistory","#AfricanHistory","#Mutapa","#Zimbabwe","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Nyatsimba Mutota and the Rise of the Mutapa Kingdom of Gold | S02 EP09",
 "Tradition says Nyatsimba Mutota went north from the Great Zimbabwe region in search of salt, and founded the Mutapa kingdom, which controlled the gold of the Zambezi and appeared on European maps as Monomotapa.\n\nThe Stone City • Season 2, Episode 9: The Mutapa Kingdom Rises.\nDocumented: Portuguese descriptions of the Mutapa court (16th century). Tradition: Mutota's journey north and the founding. Debated: exact dates and the kingdom's extent.\n\nWould a king who needs his ancestors' approval be more trustworthy, or less?",H,
 "Mediums of Mutota's spirit have been respected in the region for centuries. Episode 10: the Portuguese reach Mutapa's coast and try to take the gold."),
"R1":m(DATE,"R1","Nyatsimba Mutota: The Prince Who Went North for Salt and Found an Empire | S02 EP09",
 "The traditional founding story of the Mutapa kingdom.\nTradition: Shona oral history. Debated: exact dates."+"\n\nSalt or gold, which really drove him north?",["#UntoldHistory","#AfricanHistory","#Mutapa","#Zimbabwe"],
 "The Portuguese spelled the royal title Monomotapa. Full story: S02 EP09."),
"R2":m(DATE,"R2","Mhondoro: How Dead Kings Still Spoke in the Mutapa Kingdom | S02 EP09",
 "Spirit mediums and royal ancestors in Shona belief.\nDocumented: ethnographic and historical accounts."+"\n\nWould ancestors make better advisers than politicians?",["#UntoldHistory","#AfricanHistory","#Mutapa","#Zimbabwe"],
 "Spirit mediums later played a role in resistance to colonial rule. Full story: S02 EP09."),
"R3":m(DATE,"R3","Kneeling and Clapping: The Royal Etiquette of the Mutapa Court | S02 EP09",
 "How Portuguese visitors described the Mutapa king's court.\nDocumented: sixteenth-century Portuguese accounts."+"\n\nWhat rituals of power still exist today?",["#UntoldHistory","#AfricanHistory","#Mutapa","#RoyalHistory"],
 "Clapping as a respectful greeting is still common in Zimbabwe today. Full story: S02 EP09."),
}
write(D,TAG,"S02E09",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
