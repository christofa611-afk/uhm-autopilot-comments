import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-12"; D="days/"+DATE; TAG="S04 • EP. 09"
WELL="ancient stone-lined desert well in the Sahara with leather buckets and camels waiting"
TUAREG="Tuareg men in indigo robes watering camels at a desert well, dawn"
TENT="Tuareg leather tent in the Sahara with a family offering tea to a traveller"
TEA="three glasses of sweet mint tea being poured from a height in the desert, close up"
CARAVAN="camel caravan arriving at a desert well at sunset, Sahara"
OASIS="palm oasis with irrigated gardens and channels in the Sahara"
FOGGARA="underground foggara water channel opening in an Algerian oasis, ancient"
DUNES="Sahara sand dunes under a hot sun, empty"
HERDERS="Sahelian herders with cattle and goats gathering around a deep well, dust"
ELDERS="Saharan elders meeting under an acacia tree to settle a dispute, robes and turbans"
QURAN="Arabic manuscript of Islamic law on water rights, close up, candlelight"
TRAVELLER="lone exhausted traveller approaching a desert camp, Sahara, heat haze"
DRY="dry cracked well in the Sahara with an empty bucket, harsh sun"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
CISTERN="ancient stone cistern collecting rainwater in North Africa"
GUELTA="guelta rock pool of water in a Saharan mountain gorge, Ennedi, Chad"
PUMP="modern solar water pump at a Sahel village well, present day"
EP=[
seg("In the Sahara, a stranger could walk up to a desert camp, ask for water, and receive it, even from an enemy. Refusing water to a thirsty traveller was one of the worst things a person could do. That unwritten law saved countless lives.",[TRAVELLER,TENT],"wind",["stranger","water","law"]),
seg("But wells were also fought over, owned, and guarded. So who had the right to water in the desert, and who had to share?",[WELL,HERDERS],"fire",["fought","owned","share"]),
seg("Last episode, Fernão Lopes survived alone on an island with fresh streams. In the desert, water was never free. This episode is about the laws that governed it.",[OASIS,WELL],"fire",["Lopes","never","laws"],"ACT ONE • WATER IS LIFE"),
seg("In the Sahara, water comes from a few sources: deep wells reaching underground aquifers, oasis springs, rock pools called gueltas in the mountains, and rare rainfall.",[WELL,GUELTA],"wind",["wells","aquifers","gueltas"]),
seg("Some desert wells are extremely deep. Wells in parts of the Sahel and Sahara can reach fifty metres or more, and drawing water by hand, or with camels pulling a rope, could take hours for a large herd.",[WELL,TUAREG],"wind",["deep","fifty metres","hours"]),
seg("Digging a well in the desert could take enormous effort, sometimes tens of metres down through sand and rock. Maintaining it, clearing sand, and lining it with stone took constant work.",[WELL,HERDERS],"fire",["effort","metres","maintaining"]),
seg("So the people who dug and maintained a well had strong rights to it. In many Saharan societies, wells belonged to a family, clan or community.",[ELDERS,WELL],"wind",["rights","family","community"]),
seg("Our sources include traditional customary law recorded by anthropologists, Islamic legal texts, and traveller accounts going back to Ibn Battuta and earlier.",[QURAN,SCHOL],"fire",["customary","Islamic","Ibn Battuta"]),
seg("Here is the key principle. Islamic law, followed across most of the Sahara, distinguishes between the owner's right to use water first, and the duty to share surplus water with those in need.",[QURAN,ELDERS],"wind",["principle","owner","surplus"],"ACT TWO • THE RIGHT OF THIRST"),
seg("This is often called the right of thirst. A thirsty person, and their animals, had the right to drink. Withholding surplus water from someone in mortal need was considered a grave wrong.",[TRAVELLER,WELL],"fire",["right of thirst","drink","grave"]),
seg("A saying attributed to the Prophet Muhammad, widely cited in Islamic law, holds that people are partners in three things: water, pasture and fire.",[QURAN,TENT],"wind",["partners","water","fire"]),
seg("So the law balanced two needs: rewarding those who did the work of building wells, and protecting the lives of strangers.",[ELDERS,WELL],"fire",["balanced","rewarding","protecting"]),
seg("In practice, a caravan arriving at a well would negotiate with its owners. Travellers drinking was usually allowed. Watering hundreds of camels might require permission and payment.",[CARAVAN,WELL],"wind",["negotiate","allowed","payment"]),
seg("Wells on major caravan routes were often treated as more public. Rulers and religious leaders sometimes paid to dig or restore them, gaining prestige and spiritual merit, and helping trade.",[CARAVAN,ELDERS],"fire",["public","prestige","trade"]),
seg("Alongside the law of water was the code of hospitality. Among the Tuareg and other Saharan peoples, welcoming a guest was a sacred duty and a matter of honour.",[TENT,TUAREG],"fire",["hospitality","sacred","honour"],"ACT THREE • THE GUEST"),
seg("A traveller arriving at a camp would be offered water, then food, then shelter, often tea in later centuries, before anyone asked his business.",[TEA,TENT],"wind",["water","tea","business"]),
seg("The Tuareg tea ceremony, with three glasses of increasingly sweet tea, is a modern symbol of this hospitality, though tea itself spread widely only from the eighteenth and nineteenth centuries.",[TEA,TUAREG],"fire",["three glasses","sweet","nineteenth"]),
seg("Ibn Battuta describes being welcomed by desert peoples on his travels, offered milk and dates, even by strangers who had little themselves. Hospitality was a common thread across thousands of kilometres.",[TENT,TRAVELLER],"wind",["Ibn Battuta","milk","thread"]),
seg("Why such generosity in such a harsh place? Because everyone knew that one day they might be the stranger at the well. Hospitality was a kind of insurance, shared across the whole desert.",[TRAVELLER,DUNES],"wind",["generosity","stranger","insurance"]),
seg("And it worked both ways. A guest had duties too: to respect the host, not to overstay, and not to bring danger. A host was responsible for a guest's safety for a set time, often said to be three days.",[TENT,ELDERS],"fire",["duties","safety","three days"]),
seg("But the system had limits. In droughts, when wells ran dry, competition became fierce. Conflicts between herders over wells and pasture are a recurring part of Sahelian history, and still happen today.",[DRY,HERDERS],"wind",["droughts","fierce","today"],"ACT FOUR • SHARE OR HOARD"),
seg("Climate change and population growth have made these tensions worse in parts of the Sahel today, as pasture shrinks and wells become crowded. Old water laws are being tested again.",[HERDERS,DRY],"fire",["climate","pasture","tested"]),
seg("Disputes were often settled by elders and religious judges, who drew on customary rules and Islamic law to divide access fairly.",[ELDERS,QURAN],"fire",["disputes","elders","fairly"]),
seg("In oases, water distribution was organised in remarkable detail. In Algerian oases, underground channels called foggaras brought water from far away, and its flow was divided among families using measuring devices and time-sharing.",[FOGGARA,OASIS],"wind",["oases","foggaras","time-sharing"]),
seg("The lesson of the desert water laws is surprisingly modern. They balance private effort with shared survival. They recognise that some needs are too basic to sell.",[WELL,SCHOL],"fire",["modern","balance","basic"]),
seg("Covering a well to hide it, or poisoning it, was among the most serious crimes in desert law. It threatened not just one person, but every traveller who might come after.",[WELL,ELDERS],"wind",["covering","crimes","traveller"]),
seg("Today, solar pumps and deep boreholes have changed water access in parts of the Sahara and Sahel. But the old codes of the right of thirst and hospitality survive.",[PUMP,TENT],"wind",["solar","boreholes","survive"]),
seg("In the desert, sharing water was not charity. It was survival.",[WELL,CARAVAN],"fire",["sharing","survival"]),
seg("Next episode, we go to a desert city built at a crossroads: Agadez, in the Aïr Mountains of Niger, where caravans, Tuareg sultans and traders met for centuries.",[CARAVAN,DUNES],"wind",["Agadez","Aïr","sultans"],"NEXT • AGADEZ"),
seg("For now, one question. If you dug a well with your own hands in the desert, would you share it with a stranger, even an enemy?",[WELL,TRAVELLER],"fire",["dug","share","enemy"]),
]
H=["#UntoldHistory","#AfricanHistory","#Sahara","#Survival","#HistoryDocumentary"]
R1=[
seg("In the Sahara, refusing water to a thirsty stranger was one of the worst wrongs.",[TRAVELLER,WELL],"wind",["refusing","stranger"]),
seg("Islamic law across the desert recognised the right of thirst.",[QURAN,WELL],"fire",["right of thirst"]),
seg("Well owners could use water first, but had to share surplus with those in need.",[WELL,HERDERS],"wind",["owners","surplus"]),
seg("A saying widely cited in law calls people partners in water, pasture and fire.",[QURAN,TENT],"fire",["partners","water"]),
seg("Everyone knew they might one day be the stranger at the well.",[TRAVELLER,DUNES],"wind",["stranger","well"]),
seg("Sharing was a kind of insurance.",[TENT,ELDERS],"fire",["insurance"]),
seg("It saved countless lives.",[CARAVAN,WELL],"wind",["countless","lives"]),
seg("Full story in Season Four, Episode Nine. Would you share your well with an enemy?",[WELL,TRAVELLER],"fire",["share","enemy"]),
]
R2=[
seg("Among the Tuareg, a guest was offered water, food and shelter before being asked anything.",[TENT,TUAREG],"wind",["guest","shelter"]),
seg("Hospitality was a sacred duty and a matter of honour.",[TENT,TEA],"fire",["sacred","honour"]),
seg("A host was responsible for a guest's safety, often said to be for three days.",[TENT,ELDERS],"wind",["safety","three days"]),
seg("Guests had duties too: respect, and not to overstay.",[TENT,TRAVELLER],"fire",["respect","overstay"]),
seg("Today, three glasses of increasingly sweet tea symbolise this welcome.",[TEA,TUAREG],"wind",["three glasses","welcome"]),
seg("Tea itself spread widely in the Sahara only in the last two or three centuries.",[TEA,SCHOL],"fire",["spread","centuries"]),
seg("The hospitality is far older.",[TENT,DUNES],"wind",["hospitality","older"]),
seg("Full story in Season Four, Episode Nine. Why are the harshest places often the most generous?",[TENT,DUNES],"fire",["harshest","generous"]),
]
R3=[
seg("In Algerian oases, water was shared by the clock.",[FOGGARA,OASIS],"wind",["oases","clock"]),
seg("Underground channels called foggaras carried water from distant aquifers.",[FOGGARA,FOGGARA],"fire",["foggaras","aquifers"]),
seg("At the oasis, the flow was split among families with measuring devices.",[OASIS,ELDERS],"wind",["split","measuring"]),
seg("Each family's share depended on the work they had contributed to the channels.",[FOGGARA,ELDERS],"fire",["share","contributed"]),
seg("Some foggaras are centuries old and still in use.",[FOGGARA,OASIS],"wind",["centuries","still"]),
seg("Similar systems exist from Iran to Morocco.",[OASIS,SCHOL],"fire",["Iran","Morocco"]),
seg("Engineering and fairness, flowing together.",[FOGGARA,WELL],"wind",["engineering","fairness"]),
seg("Their water flows by gravity, with no pumps.",[FOGGARA,OASIS],"wind",["gravity","pumps"]),
seg("Their keepers know every channel by heart.",[ELDERS,FOGGARA],"fire",["keepers","heart"]),
seg("Full story in Season Four, Episode Nine. How would you divide water fairly?",[OASIS,FOGGARA],"fire",["divide","fairly"]),
]
meta={
"EP":m(DATE,"EP","Water Law of the Sahara: The Right of Thirst and the Duty to Strangers | S04 EP09",
 "In the Sahara, wells were owned by those who dug them, but Islamic and customary law protected the right of thirst: no one in mortal need could be refused surplus water. Hospitality to strangers was a sacred duty, a shared insurance against the desert.\n\nAgainst the Odds • Season 4, Episode 9: Water Law of the Desert.\nDocumented: Islamic legal tradition; anthropological records of customary law; foggara systems.\n\nIf you dug a well with your own hands, would you share it with a stranger, even an enemy?",H,
 "Algerian foggaras divide oasis water among families. Episode 10: Agadez and the Crossroads."),
"R1":m(DATE,"R1","The Right of Thirst: The Desert Law That Protected Every Stranger | S04 EP09",
 "Water rights and duties in the Sahara.\nDocumented: Islamic legal tradition."+"\n\nWould you share your well with an enemy?",["#UntoldHistory","#Sahara","#Survival","#IslamicHistory"],
 "People are partners in water, pasture and fire, as a widely cited saying holds. Full story: S04 EP09."),
"R2":m(DATE,"R2","Tuareg Hospitality: Why Guests Were Fed Before Being Asked Anything | S04 EP09",
 "The sacred duty of welcome in the desert.\nDocumented: anthropological accounts."+"\n\nWhy are the harshest places often the most generous?",["#UntoldHistory","#Tuareg","#Sahara","#Culture"],
 "The three-glass tea ceremony is a modern symbol of an older code. Full story: S04 EP09."),
"R3":m(DATE,"R3","Foggaras: How Sahara Oases Shared Water Fairly by Measure and Time | S04 EP09",
 "Underground channels and water-sharing in Algeria.\nDocumented: engineering and anthropological studies."+"\n\nHow would you divide water fairly?",["#UntoldHistory","#Sahara","#Algeria","#Engineering"],
 "Some foggaras are centuries old and still flowing. Full story: S04 EP09."),
}
write(D,TAG,"S04E09",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
