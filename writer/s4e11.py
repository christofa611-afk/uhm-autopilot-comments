import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-14"; D="days/"+DATE; TAG="S04 • EP. 11"
IDRIS="sixteenth century king of Bornu in white robes and turban seated with courtiers, Lake Chad region"
CHAD="Lake Chad with reeds and fishing boats at sunset, aerial view"
CARAVAN="royal pilgrim caravan with camels and horses crossing the Sahara, banners, sixteenth century"
MECCA="sixteenth century Mecca with the Kaaba surrounded by pilgrims, historical illustration style"
CAIRO="sixteenth century Cairo with minarets and bustling markets, Nile"
MUSKET="Ottoman musketeers in tall hats with matchlock guns, sixteenth century"
CAVALRY="armoured Bornu cavalry with quilted horse armour and lances, sixteenth century, distant view"
FURTU="sixteenth century African scholar writing a chronicle in Arabic, Bornu, candlelight"
MOSQUE="brick mosque in a Sahelian town, sixteenth century, Kanem-Bornu"
FEZZAN="Fezzan region of Libya with oases and desert, caravan route"
DESERT="Sahara desert with a long caravan trail and a lone well, harsh light"
PILGRIMS="West African pilgrims walking across the Sahel with bundles, sixteenth century, distant view"
HOSTEL="pilgrim hostel with courtyard in Mecca built for travellers from Bornu, historical style"
COURT="royal court of Kanem-Bornu with officials and scholars, sixteenth century"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="old map showing routes from Lake Chad across the Sahara to Egypt and Mecca, candlelight"
CAMP="caravan camp in the Sahara at dusk, pilgrims praying beside camels"
EP=[
seg("In the 1570s, a king from the shores of Lake Chad set out on a journey of more than four thousand kilometres to Mecca. Many pilgrims on that road never returned. He came back, with new ideas, new laws, and men who knew how to use firearms.",[IDRIS,CARAVAN],"wind",["1570s","four thousand","firearms"]),
seg("His name was Idris Alooma, ruler of the Kanem-Bornu Empire. His pilgrimage was an act of faith, and a calculated risk that reshaped his kingdom.",[IDRIS,MECCA],"fire",["Idris Alooma","Kanem-Bornu","risk"]),
seg("Last episode, Agadez stood at the crossroads of Saharan routes, including the road of pilgrims. Now we follow one of them all the way to Mecca.",[CARAVAN,MAP],"fire",["Agadez","pilgrims","Mecca"],"ACT ONE • THE KINGDOM"),
seg("Kanem-Bornu was one of the longest-lasting states in African history. Its ruling dynasty, the Sayfawa, traced its rule back to around the ninth century, and lasted, with changes, until the nineteenth.",[COURT,CHAD],"wind",["longest-lasting","Sayfawa","nineteenth"]),
seg("Originally centred on Kanem, northeast of Lake Chad, the dynasty moved west to Bornu in the fourteenth century after wars and rebellions. There it rebuilt its power.",[CHAD,MAP],"fire",["Kanem","Bornu","rebuilt"]),
seg("Bornu grew rich from trade across the Sahara with North Africa, especially through the Fezzan in present-day Libya. It exported goods including, sadly, enslaved captives, and imported horses, cloth, metal and weapons.",[FEZZAN,COURT],"wind",["trade","Fezzan","horses"]),
seg("Its rulers, called Mai, were Muslim from around the eleventh century. Making the pilgrimage to Mecca was a mark of piety and prestige.",[IDRIS,MOSQUE],"wind",["Mai","Muslim","pilgrimage"]),
seg("Idris Alooma came to power around 1564 or 1571, sources differ. Our main source is his own court historian, the imam Ahmad ibn Furtu, who wrote detailed chronicles of his campaigns.",[FURTU,IDRIS],"fire",["1571","ibn Furtu","chronicles"]),
seg("Ibn Furtu wrote to praise his king, so he must be read carefully. But his chronicle is one of the most detailed African accounts of a ruler from this period.",[FURTU,SCHOL],"wind",["praise","carefully","detailed"]),
seg("Idris inherited a kingdom under pressure, with rivals around Lake Chad and rebellious groups within. Leaving was a serious gamble.",[IDRIS,CHAD],"fire",["inherited","rivals","gamble"]),
seg("Early in his reign, Idris made the pilgrimage to Mecca. Think about what that meant. Leaving your kingdom for months or years, with rivals at home and dangers on the road.",[IDRIS,CARAVAN],"fire",["early","months","dangers"],"ACT TWO • THE ROAD"),
seg("Pilgrims from the Lake Chad region could travel north across the Sahara through the Fezzan to Egypt, or east through the Sahel to the Nile and the Red Sea. Both routes were long and dangerous.",[FEZZAN,MAP],"wind",["Fezzan","Egypt","Red Sea"]),
seg("The dangers were the ones we have met all season: thirst, heat, getting lost, raiders, illness, and exhaustion. Many ordinary pilgrims walked the whole way, working as they went, a journey that could take years.",[PILGRIMS,DESERT],"fire",["thirst","raiders","years"]),
seg("Survival on the road depended on the same tools we have seen all season: experienced guides, known wells, alliances with the peoples along the route, and timing the journey to avoid the worst heat.",[CAMP,DESERT],"wind",["guides","wells","timing"]),
seg("A king travelled differently, with soldiers, servants, camels and gifts. But he faced the same desert, and a long absence from his throne.",[CARAVAN,CAMP],"wind",["king","soldiers","absence"]),
seg("In Mecca, Idris is said to have bought land and built a hostel for pilgrims from Bornu, so that his subjects would have a place to stay. It was a lasting act of care for future travellers.",[HOSTEL,MECCA],"fire",["Mecca","hostel","care"],"ACT THREE • WHAT HE BROUGHT BACK"),
seg("He also travelled through lands of the Ottoman Empire, then the great power of the Islamic world. He saw Ottoman armies and their firearms.",[CAIRO,MUSKET],"wind",["Ottoman","armies","firearms"]),
seg("Ibn Furtu records that Idris brought back firearms and Turkish musketeers, or hired them. Bornu became one of the first states in sub-Saharan Africa to use firearms in warfare on a significant scale.",[MUSKET,CAVALRY],"fire",["muskets","Turkish","first"]),
seg("Firearms in this period were slow to load and unreliable. Their power was partly psychological, the noise and smoke frightening horses and soldiers who had never faced them.",[MUSKET,CAVALRY],"fire",["slow","psychological","horses"]),
seg("He combined them with Bornu's heavy cavalry, horsemen in quilted armour, and with new tactics, including fortified camps. His campaigns expanded Bornu's power around Lake Chad.",[CAVALRY,CAMP],"wind",["cavalry","quilted","campaigns"]),
seg("Idris also reformed law and religion at home. Ibn Furtu says he promoted Islamic law in courts, built mosques of brick, and encouraged scholars.",[MOSQUE,COURT],"fire",["reformed","brick","scholars"]),
seg("He also exchanged embassies with the Ottoman sultan in Istanbul and the ruler of Morocco, placing Bornu on the diplomatic map of the Islamic world.",[COURT,MAP],"wind",["embassies","Istanbul","Morocco"]),
seg("Historians debate how much of this reform was new, and how much ibn Furtu exaggerated to glorify his king. But Bornu's strength in this period is not in doubt.",[SCHOL,FURTU],"wind",["debate","exaggerated","strength"]),
seg("So was the journey worth the risk? For Idris, yes. He returned stronger, with prestige, alliances and new military technology. Faith and strategy travelled together.",[IDRIS,CAVALRY],"fire",["worth","prestige","strategy"],"ACT FOUR • FAITH VERSUS RISK"),
seg("For thousands of ordinary pilgrims, the road to Mecca was a lifetime's dream and a lifetime's danger. Some settled along the way, founding communities of West African origin in Sudan and the Red Sea region that still exist today.",[PILGRIMS,DESERT],"wind",["dream","settled","today"]),
seg("The pilgrim routes also carried books, scholars and news, linking the Lake Chad region to Cairo, Mecca and the wider Islamic world. The desert was a barrier, but also a bridge.",[MAP,CARAVAN],"fire",["books","Cairo","bridge"]),
seg("Idris Alooma died around the end of the sixteenth century, possibly on campaign. He is remembered as one of Bornu's greatest rulers.",[IDRIS,COURT],"fire",["died","campaign","greatest"]),
seg("His reign is often called a golden age of Bornu, thanks largely to the chronicler who travelled beside him.",[IDRIS,FURTU],"wind",["golden age","chronicler"]),
seg("Next episode, a mystery that puzzled geographers for over two thousand years: where does the Niger River actually go? Its answer cost many explorers their lives.",[CHAD,MAP],"wind",["Niger","geographers","explorers"],"NEXT • THE NIGER'S END"),
seg("For now, one question. Would you leave your kingdom for years to fulfil your faith, knowing your enemies might strike while you were gone?",[IDRIS,CARAVAN],"fire",["leave","faith","enemies"]),
]
H=["#UntoldHistory","#AfricanHistory","#KanemBornu","#LakeChad","#HistoryDocumentary"]
R1=[
seg("In the 1570s, a king from Lake Chad crossed thousands of kilometres to Mecca.",[IDRIS,CARAVAN],"wind",["Lake Chad","Mecca"]),
seg("Idris Alooma of Kanem-Bornu made the pilgrimage early in his reign.",[IDRIS,MECCA],"fire",["Idris Alooma","pilgrimage"]),
seg("He travelled through the Ottoman world and saw its armies.",[CAIRO,MUSKET],"wind",["Ottoman","armies"]),
seg("His court historian says he brought back firearms and Turkish musketeers.",[MUSKET,FURTU],"fire",["firearms","musketeers"]),
seg("Bornu became an early user of firearms south of the Sahara.",[CAVALRY,MUSKET],"wind",["early","firearms"]),
seg("He also built a hostel in Mecca for pilgrims from his kingdom.",[HOSTEL,MECCA],"fire",["hostel","pilgrims"]),
seg("Faith and strategy, in one journey.",[IDRIS,DESERT],"wind",["faith","strategy"]),
seg("Full story in Season Four, Episode Eleven. Was the journey worth the risk?",[IDRIS,CARAVAN],"fire",["journey","risk"]),
]
R2=[
seg("One African dynasty ruled for around a thousand years.",[COURT,CHAD],"wind",["dynasty","thousand"]),
seg("The Sayfawa of Kanem-Bornu traced their rule to around the ninth century.",[COURT,IDRIS],"fire",["Sayfawa","ninth"]),
seg("They lasted, with changes, until the nineteenth century.",[MAP,COURT],"wind",["lasted","nineteenth"]),
seg("They moved their capital from Kanem to Bornu after wars in the 1300s.",[CHAD,MAP],"fire",["Kanem","Bornu"]),
seg("Few dynasties anywhere in the world lasted so long.",[SCHOL,COURT],"wind",["few","long"]),
seg("Yet most people have never heard of it.",[CHAD,SCHOL],"fire",["never","heard"]),
seg("Its heartland lies around Lake Chad today.",[CHAD,MAP],"wind",["heartland","Lake Chad"]),
seg("Its royal chronicles survive in Arabic.",[FURTU,COURT],"fire",["chronicles","Arabic"]),
seg("They list ruler after ruler for centuries.",[FURTU,SCHOL],"wind",["ruler","centuries"]),
seg("Full story in Season Four, Episode Eleven. Why are Africa's longest dynasties so little known?",[COURT,SCHOL],"fire",["dynasties","known"]),
]
R3=[
seg("For many West African pilgrims, the road to Mecca took years.",[PILGRIMS,DESERT],"wind",["pilgrims","years"]),
seg("Many walked the whole way, working along the route to pay for food.",[PILGRIMS,CAMP],"fire",["walked","working"]),
seg("They faced thirst, heat, raiders and illness.",[DESERT,PILGRIMS],"wind",["thirst","raiders"]),
seg("Some never made it home.",[DESERT,CAMP],"fire",["never","home"]),
seg("Others settled along the way, in Sudan and near the Red Sea.",[PILGRIMS,MAP],"wind",["settled","Sudan"]),
seg("Communities of West African origin still live there today.",[PILGRIMS,SCHOL],"fire",["communities","today"]),
seg("A pilgrimage that became a migration.",[PILGRIMS,DESERT],"wind",["pilgrimage","migration"]),
seg("Their journeys linked West Africa to the wider Islamic world.",[MAP,PILGRIMS],"wind",["linked","world"]),
seg("Faith moved people, and people moved cultures.",[PILGRIMS,MECCA],"fire",["faith","cultures"]),
seg("Full story in Season Four, Episode Eleven. What journey would you spend years on?",[PILGRIMS,CARAVAN],"fire",["journey","years"]),
]
meta={
"EP":m(DATE,"EP","Idris Alooma of Bornu: The King Who Crossed the Sahara to Mecca | S04 EP11",
 "In the 1570s Idris Alooma of Kanem-Bornu left Lake Chad for Mecca. He built a pilgrim hostel there, saw Ottoman armies, and returned with firearms and Turkish musketeers, legal reforms and new alliances.\n\nAgainst the Odds • Season 4, Episode 11: The Long Road to Mecca from Bornu.\nDocumented: chronicles of Ahmad ibn Furtu. Debated: dates of his reign and pilgrimage.\n\nWould you leave your kingdom for years to fulfil your faith, knowing enemies might strike?",H,
 "The Sayfawa dynasty of Kanem-Bornu ruled for about a thousand years. Episode 12: Finding the Niger's End."),
"R1":m(DATE,"R1","Idris Alooma's Pilgrimage: How Bornu Got Firearms in the 1570s | S04 EP11",
 "Faith, strategy and Ottoman military technology.\nDocumented: ibn Furtu's chronicles."+"\n\nWas the journey worth the risk?",["#UntoldHistory","#AfricanHistory","#KanemBornu","#Hajj"],
 "Idris is said to have built a hostel in Mecca for Bornu's pilgrims. Full story: S04 EP11."),
"R2":m(DATE,"R2","The Sayfawa of Kanem-Bornu: An African Dynasty That Lasted 1,000 Years | S04 EP11",
 "One of the longest-ruling dynasties in world history.\nDocumented: Bornu chronicles and Arabic sources."+"\n\nWhy are Africa's longest dynasties so little known?",["#UntoldHistory","#AfricanHistory","#KanemBornu","#LakeChad"],
 "The dynasty moved from Kanem to Bornu in the 14th century. Full story: S04 EP11."),
"R3":m(DATE,"R3","The Years-Long Walk to Mecca: West African Pilgrims Across the Sahara | S04 EP11",
 "Pilgrimage, danger and the communities it created.\nDocumented: historical and ethnographic studies."+"\n\nWhat journey would you spend years on?",["#UntoldHistory","#AfricanHistory","#Hajj","#Sahara"],
 "West African communities in Sudan trace roots to pilgrims. Full story: S04 EP11."),
}
write(D,TAG,"S04E11",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
