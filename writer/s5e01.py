import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-18"; D="days/"+DATE; TAG="S05 • EP. 01"
BARKAL="Jebel Barkal sacred mountain in Sudan rising above the desert with temple ruins at its foot"
NAPATA="ancient Kushite city of Napata on the Nile with temples and palm trees, painterly"
PIYE="ancient Kushite king in leopard-skin robe and double-uraeus crown standing on a chariot, painterly"
NILE="the Nile winding through the Sudanese desert, aerial view at sunrise"
FLEET="ancient Nile riverboats with sails carrying soldiers north, painterly"
MEMPHIS="ancient Egyptian city of Memphis with white walls beside the Nile, painterly"
STELA="ancient granite stela carved with hieroglyphs in a museum, soft light"
HORSES="ancient Kushite chariot horses in a royal stable, painterly"
TAHARQA="ancient black granite statue of a Kushite pharaoh, museum lighting"
KARNAK="the great columns of the Karnak temple at Thebes, Egypt"
ASSYRIA="Assyrian army with chariots and banners marching, ancient Near East, distant view"
NURI="the pyramids of Nuri in Sudan at sunset"
KURRU="small steep pyramids at el-Kurru in Sudan"
KERMA="the Western Deffufa mud-brick temple at Kerma, Sudan"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="ancient map of the Nile valley from Egypt to Nubia, candlelight"
EP=[
seg("For almost a century, the rulers of Egypt did not come from Egypt. They came from the south, from a kingdom most people have never heard of. And when they took power, they did not destroy Egypt's traditions. They brought them back to life.",[PIYE,KARNAK],"wind",["south","kingdom","brought them back"]),
seg("This is the story of Kush, the kingdom that ruled Egypt.",[BARKAL,NILE],"fire",["Kush","ruled Egypt"]),
seg("Welcome to Season Five, Kingdoms Forgotten. Last season was about survival. This season is about the great kingdoms of Africa that history books often skip.",[MAP,NAPATA],"fire",["Season Five","Kingdoms Forgotten","skip"],"ACT ONE • THE LAND OF KUSH"),
seg("Our sources include Egyptian inscriptions, the victory stela of King Piye, Assyrian records, the Hebrew Bible, and a century of archaeology in Sudan. Where scholars disagree, we will say so.",[STELA,SCHOL],"wind",["inscriptions","Assyrian","archaeology"]),
seg("Kush lay along the Nile in what is now northern Sudan. The Egyptians knew the region for thousands of years. They traded with it, feared it, and sometimes conquered it.",[NILE,MAP],"fire",["Sudan","traded","conquered"]),
seg("Long before the pharaohs we are about to meet, an earlier kingdom flourished at Kerma, from around 2500 BC. Its huge mud-brick temple, the Western Deffufa, still stands today.",[KERMA,NILE],"wind",["Kerma","2500 BC","Deffufa"]),
seg("Egypt conquered Kush during the New Kingdom and ruled it for centuries, building temples at a sacred mountain called Jebel Barkal. The Egyptians believed their god Amun lived inside it.",[BARKAL,KARNAK],"fire",["New Kingdom","Jebel Barkal","Amun"]),
seg("When Egyptian power faded around 1000 BC, Kush became independent again. A new royal family rose at Napata, near Jebel Barkal, and adopted the worship of Amun as its own.",[NAPATA,BARKAL],"wind",["independent","Napata","Amun"]),
seg("Here is the twist. By the eighth century BC, Egypt itself was divided into rival kingdoms. And the Kushite kings saw themselves as the true protectors of Egypt's gods.",[MEMPHIS,PIYE],"fire",["divided","rival","protectors"],"ACT TWO • THE CONQUEST"),
seg("King Kashta extended Kushite influence into southern Egypt, reaching Thebes. His son Piye would go much further.",[KARNAK,PIYE],"wind",["Kashta","Thebes","Piye"]),
seg("Around 727 BC, a northern ruler named Tefnakht of Sais began expanding his power down the Nile. Piye's allies in Egypt sent word south. Piye decided to act.",[MEMPHIS,MAP],"fire",["727 BC","Tefnakht","act"]),
seg("We know what happened next in remarkable detail, because Piye recorded it on a great granite stela at Jebel Barkal. It is one of the longest royal inscriptions from ancient Egypt.",[STELA,BARKAL],"wind",["granite stela","longest","inscription"]),
seg("According to the stela, Piye told his army to stop at Thebes and honour Amun before fighting. They were to purify themselves in the river and approach the god humbly.",[KARNAK,FLEET],"fire",["Thebes","honour","humbly"]),
seg("His forces sailed north and laid siege to the rival cities one by one. The stela describes rulers coming out to surrender and offering treasure.",[FLEET,MEMPHIS],"wind",["sailed","siege","surrender"]),
seg("There is a famous detail. When Piye entered the stables of a defeated ruler and found the horses hungry, the stela says he was angrier about the horses than about the rebellion.",[HORSES,PIYE],"fire",["stables","horses","angrier"]),
seg("Piye took the great city of Memphis, and the northern rulers, including Tefnakht, submitted. Then, surprisingly, Piye went home to Napata and allowed many local rulers to keep their positions.",[MEMPHIS,NAPATA],"wind",["Memphis","submitted","went home"]),
seg("His successor Shabaka returned and placed all of Egypt under direct Kushite rule. This was the start of what Egyptologists call the Twenty-Fifth Dynasty.",[TAHARQA,KARNAK],"fire",["Shabaka","direct rule","Twenty-Fifth Dynasty"],"ACT THREE • THE BLACK PHARAOHS"),
seg("The Kushite pharaohs did not try to replace Egyptian culture. They restored old temples, revived ancient styles of art and writing, and presented themselves as traditional pharaohs.",[KARNAK,STELA],"wind",["restored","revived","traditional"]),
seg("Shabaka even ordered an old religious text to be copied onto stone because the original was being eaten by worms. That stone, the Shabaka Stone, is now in the British Museum.",[STELA,SCHOL],"fire",["Shabaka Stone","worms","British Museum"]),
seg("Kushite pharaohs also placed members of the royal family in key religious roles at Thebes, such as the powerful office of God's Wife of Amun, which tied southern Egypt closely to the new dynasty.",[KARNAK,TAHARQA],"wind",["royal family","God's Wife of Amun","Thebes"]),
seg("The most famous of these kings was Taharqa, who ruled from about 690 BC. He built across Egypt and Kush, including major works at Karnak, and he appears in the Hebrew Bible as Tirhakah.",[TAHARQA,KARNAK],"wind",["Taharqa","Karnak","Tirhakah"]),
seg("But a powerful new empire was rising in the east. Assyria, the dominant military power of the age, wanted control of Egypt.",[ASSYRIA,MAP],"fire",["Assyria","military","Egypt"],"ACT FOUR • RETREAT AND SURVIVAL"),
seg("In 671 BC, the Assyrian king Esarhaddon invaded and captured Memphis. Taharqa escaped south. For years, Egypt passed back and forth between Kushite and Assyrian control.",[ASSYRIA,MEMPHIS],"wind",["671 BC","Esarhaddon","back and forth"]),
seg("The last Kushite pharaoh of Egypt, Tantamani, tried to reclaim the country. But in 663 BC, the Assyrians sacked Thebes, and Kush withdrew to its homeland for good.",[KARNAK,NAPATA],"fire",["Tantamani","663 BC","withdrew"]),
seg("But here is what many people miss. Losing Egypt did not end Kush. The kingdom survived for another thousand years, ruling from Napata and later from Meroë.",[NILE,NURI],"wind",["did not end","thousand years","Meroë"]),
seg("The Kushite kings kept building pyramids, first at el-Kurru and then at Nuri, where Taharqa's pyramid is the largest. They were buried as pharaohs long after leaving Egypt.",[KURRU,NURI],"fire",["pyramids","el-Kurru","Nuri"]),
seg("Later, around 590 BC, an Egyptian army raided deep into Kush and reached Napata. Over time, the royal centre shifted further south to Meroë.",[NAPATA,NILE],"wind",["590 BC","Napata","Meroë"]),
seg("Why is Kush so often forgotten? Partly because early European scholars refused to believe that an African kingdom south of Egypt could rule Egypt. That bias shaped how the history was taught.",[SCHOL,TAHARQA],"wind",["forgotten","bias","taught"]),
seg("The lesson of Kush is that power and culture travel in more than one direction. The kingdom Egypt once ruled went on to rule Egypt, and to protect its traditions.",[BARKAL,KARNAK],"fire",["power","culture","protect"]),
seg("Next episode, we travel south to Sudan's pyramid fields. Kush built more pyramids than Egypt did. Why so many, and who was buried inside them?",[NURI,KURRU],"wind",["more pyramids","why so many"],"NEXT • MORE PYRAMIDS THAN EGYPT"),
seg("For now, one question. Why do you think the Kushite pharaohs chose to restore Egypt's traditions instead of replacing them?",[PIYE,KARNAK],"fire",["restore","replacing"]),
]
R1=[
seg("For almost a century, Egypt was ruled by kings from Sudan.",[TAHARQA,KARNAK],"wind",["Egypt","Sudan"]),
seg("They came from Kush, a kingdom south of Egypt along the Nile.",[NILE,BARKAL],"fire",["Kush","Nile"]),
seg("Around 727 BC, King Piye sailed north and took Memphis.",[FLEET,MEMPHIS],"wind",["Piye","Memphis"]),
seg("His successors became the Twenty-Fifth Dynasty of Egypt.",[TAHARQA,STELA],"fire",["Twenty-Fifth Dynasty"]),
seg("They restored old temples and revived ancient art.",[KARNAK,STELA],"wind",["restored","revived"]),
seg("One of them, Taharqa, even appears in the Bible.",[TAHARQA,SCHOL],"fire",["Taharqa","Bible"]),
seg("Yet most people have never heard of them.",[SCHOL,MAP],"wind",["never heard"]),
seg("They are often called the Black Pharaohs.",[PIYE,KARNAK],"fire",["Black Pharaohs"]),
seg("Full story in Season Five, Episode One. Were you ever taught about the kingdom that ruled Egypt?",[BARKAL,NILE],"fire",["taught","ruled Egypt"]),
]
R2=[
seg("When King Piye of Kush conquered Egypt, he recorded it on a granite stela.",[STELA,BARKAL],"wind",["Piye","stela"]),
seg("It is one of the longest royal inscriptions from ancient Egypt.",[STELA,SCHOL],"fire",["longest"]),
seg("It describes cities surrendering one by one.",[FLEET,MEMPHIS],"wind",["surrendering"]),
seg("But one detail stands out.",[PIYE,HORSES],"fire",["detail"]),
seg("Entering a defeated ruler's stables, Piye found the horses hungry.",[HORSES,PIYE],"wind",["stables","hungry"]),
seg("The stela says he was angrier about the horses than about the rebellion.",[HORSES,STELA],"fire",["horses","rebellion"]),
seg("Kushite kings loved horses so much that some were buried near the royal tombs.",[KURRU,HORSES],"wind",["horses","buried"]),
seg("Full story in Season Five, Episode One. What does this tell you about the king?",[PIYE,STELA],"fire",["tell you"]),
]
R3=[
seg("In 663 BC, the Assyrians sacked Thebes, and Kush lost Egypt for good.",[ASSYRIA,KARNAK],"wind",["663 BC","Thebes"]),
seg("Most stories end there. This one does not.",[NILE,MAP],"fire",["does not"]),
seg("The kingdom of Kush survived for another thousand years.",[NAPATA,NILE],"wind",["thousand years"]),
seg("Its kings kept ruling from Napata, and later from Meroë.",[NAPATA,NURI],"fire",["Napata","Meroë"]),
seg("They kept building pyramids long after leaving Egypt.",[NURI,KURRU],"wind",["pyramids"]),
seg("Taharqa's pyramid at Nuri is the largest of them.",[NURI,TAHARQA],"fire",["Taharqa","Nuri"]),
seg("Losing an empire did not mean losing a civilisation.",[BARKAL,NURI],"wind",["empire","civilisation"]),
seg("Their story is still being uncovered by archaeologists today.",[KURRU,SCHOL],"fire",["archaeologists"]),
seg("Full story in Season Five, Episode One. How does a kingdom survive losing its greatest prize?",[NURI,NILE],"fire",["survive","prize"]),
]
H=["#UntoldHistory","#AfricanHistory","#AncientAfrica","#Kush","#HistoryDocumentary"]
meta={
"EP":m(DATE,"EP","Kush: The African Kingdom That Ruled Ancient Egypt for Almost a Century | S05 EP01",
 "Around 727 BC, King Piye of Kush sailed north and took Memphis. His successors ruled Egypt as the 25th Dynasty, restored its temples, and fought Assyria. Then Kush survived another thousand years.\n\nKingdoms Forgotten • Season 5, Episode 1: The Kingdom That Ruled Egypt.\nDocumented: Piye's victory stela, Assyrian records, the Shabaka Stone, archaeology at Napata and Nuri.\n\nWhy do you think the Kushite pharaohs restored Egypt's traditions instead of replacing them?",H,
 "Taharqa's pyramid at Nuri is the largest in the Kushite royal cemeteries. Episode 2: More Pyramids Than Egypt."),
"R1":m(DATE,"R1","The Black Pharaohs: When Kings From Sudan Ruled Ancient Egypt | S05 EP01",
 "Kush and the 25th Dynasty.\nDocumented: Egyptian and Assyrian inscriptions."+"\n\nWere you ever taught about the kingdom that ruled Egypt?",["#UntoldHistory","#AfricanHistory","#AncientEgypt","#Kush"],
 "Piye recorded his conquest on a granite stela at Jebel Barkal. Full story: S05 EP01."),
"R2":m(DATE,"R2","King Piye's Victory Stela: The Pharaoh Who Cared More About Horses | S05 EP01",
 "A remarkable detail from one of Egypt's longest royal inscriptions.\nDocumented: the Piye stela."+"\n\nWhat does this tell you about the king?",["#UntoldHistory","#AncientEgypt","#Kush","#AfricanHistory"],
 "The stela is now in the Egyptian Museum in Cairo. Full story: S05 EP01."),
"R3":m(DATE,"R3","After Egypt: How the Kingdom of Kush Survived Another Thousand Years | S05 EP01",
 "Napata, Nuri and the road to Meroë.\nDocumented: archaeology in Sudan."+"\n\nHow does a kingdom survive losing its greatest prize?",["#UntoldHistory","#AfricanHistory","#Sudan","#Kush"],
 "Kushite kings were buried in pyramids at el-Kurru and Nuri. Full story: S05 EP01."),
}
write(D,TAG,"S05E01",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
