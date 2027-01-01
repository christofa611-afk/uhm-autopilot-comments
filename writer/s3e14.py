import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from common import *
DATE="2027-02-03"; D="days/"+DATE; TAG="S03 • EP. 14"
PARLIAMENT="British House of Commons debating in 1807, members in coats and wigs"
WILBERFORCE="William Wilberforce, a small man in a dark coat speaking in Parliament, early nineteenth century"
ACT="1807 Act of Parliament document with printed text, close up, candlelight"
NAVYSHIP="Royal Navy West Africa Squadron sailing ship chasing another ship off the African coast, 1820s, distant view"
FREETOWN="Freetown Sierra Leone harbour in the early nineteenth century with houses on green hills"
JAMAICA="Jamaica in 1831 with sugar fields and hills, distant view, smoke on the horizon"
SHARPE="Samuel Sharpe, a Jamaican Baptist deacon preaching to a gathering, 1831"
EMANCIPATION="crowds celebrating at night in the Caribbean in 1838, torches and church bells"
FRANCE="Paris in 1848 with crowds and tricolour flags in a square"
USA="American Civil War era illustration style, Lincoln reading a document, 1863"
BRAZIL="Rio de Janeiro in 1888 with crowds celebrating in the streets"
ISABEL="Princess Isabel of Brazil in a formal dress signing a document, 1888"
CUBA="Cuban sugar mill in the 1880s, distant view, palm trees"
MEMORIAL="Ark of Return memorial at the United Nations in New York, white marble, present day"
MUSEUM="visitors in a modern museum gallery about the Atlantic slave trade, solemn lighting"
SCHOL="historian writing notes at a desk with old books and maps, lamplight"
MAP="map of the Atlantic world with Africa, Europe and the Americas, soft light"
DIASPORA="present day people of African descent at a heritage festival in Ghana, colourful clothing, smiling"
DOOR="the Door of No Return at Cape Coast Castle opening to the sea, Ghana, present day"
EP=[
seg("On the twenty-fifth of March 1807, Britain's Parliament passed an act abolishing the slave trade. It was a victory decades in the making. And it did not free a single person who was already enslaved.",[ACT,PARLIAMENT],"wind",["1807","abolishing","single"]),
seg("Ending the Atlantic slave trade, and then slavery itself, took most of the nineteenth century. It ended in stages, country by country, through campaigns, revolts, wars and laws.",[MAP,SCHOL],"fire",["stages","revolts","laws"]),
seg("This is our Season Three finale. We began in 1444, in the harbour at Lagos. We end with how the system was dismantled, and what it left behind.",[SCHOL,DOOR],"fire",["finale","1444","dismantled"],"ACT ONE • ENDING THE TRADE"),
seg("Denmark-Norway was first among the European powers to pass a law banning its trade, in 1792, effective from 1803. Britain and the United States both banned the trade in 1807, the American ban taking effect in 1808.",[ACT,MAP],"wind",["Denmark","1792","1808"]),
seg("Why did Britain change? Historians point to many forces: the abolition campaign, the testimony of people like Equiano, mass petitions and sugar boycotts, the Haitian Revolution, constant resistance by the enslaved, and shifting economic interests.",[WILBERFORCE,SCHOL],"fire",["campaign","Haitian","economic"]),
seg("Thomas Clarkson travelled thousands of miles gathering evidence from sailors and ports. Quaker activists organised. Women ran local anti-slavery societies and led sugar boycotts, even though they could not vote.",[SCHOL,PARLIAMENT],"wind",["Clarkson","Quaker","women"]),
seg("The leader in Parliament was William Wilberforce, who introduced bills year after year from 1791. They failed again and again, until 1807.",[WILBERFORCE,PARLIAMENT],"wind",["Wilberforce","1791","1807"]),
seg("Britain then used its navy to enforce the ban. The West Africa Squadron patrolled the coast from 1808 to the 1860s, intercepting ships and freeing around one hundred and fifty thousand people, many settled in Freetown, Sierra Leone.",[NAVYSHIP,FREETOWN],"fire",["navy","Squadron","Freetown"]),
seg("But the illegal trade continued for decades, especially to Brazil and Cuba. Over two million more people were carried across the Atlantic after 1807.",[CUBA,MAP],"wind",["illegal","Brazil","million"]),
seg("Ending the trade also changed Africa. Some states that had relied on selling captives shifted to exports like palm oil and groundnuts. And European powers later used anti-slavery as a justification for colonising Africa in the 1880s. History rarely moves in a straight line.",[FREETOWN,MAP],"fire",["palm oil","justification","1880s"]),
seg("Ending the trade did not end slavery. Millions remained enslaved in the Caribbean, the Americas, and elsewhere. Their freedom came through further struggle.",[JAMAICA,SCHOL],"fire",["remained","freedom","struggle"],"ACT TWO • ENDING SLAVERY"),
seg("In Jamaica, at Christmas 1831, a Baptist deacon named Samuel Sharpe led a mass strike that became the largest uprising in British Caribbean history. Some sixty thousand people took part.",[SHARPE,JAMAICA],"wind",["1831","Sharpe","sixty thousand"]),
seg("The uprising was crushed, and Sharpe was put to death in 1832. But it shook Parliament. The next year, in 1833, Britain passed the Slavery Abolition Act, taking effect in 1834.",[JAMAICA,PARLIAMENT],"fire",["crushed","1833","1834"]),
seg("As we saw in Episode Ten, slave owners were compensated, while the formerly enslaved were forced into apprenticeship until 1838. On the first of August 1838, full freedom came. Emancipation Day is still celebrated across the Caribbean.",[EMANCIPATION,JAMAICA],"wind",["compensated","1838","Emancipation"]),
seg("France had abolished slavery during its revolution in 1794, but Napoleon restored it in 1802. It was finally abolished in French colonies in 1848.",[FRANCE,MAP],"fire",["1794","Napoleon","1848"]),
seg("Freedom was won by those who seized it as well. Millions of enslaved people across the Americas pushed for it through escapes, strikes, legal cases and revolts.",[EMANCIPATION,SCHOL],"wind",["seized","escapes","revolts"]),
seg("In the United States, slavery ended through the Civil War. Lincoln's Emancipation Proclamation came in 1863, and the Thirteenth Amendment abolished slavery in 1865.",[USA,MAP],"wind",["Civil War","1863","1865"]),
seg("In the Dutch colonies, slavery ended in 1863, followed by a period of forced labour contracts until 1873. Each empire found ways to delay real freedom.",[MAP,SCHOL],"wind",["Dutch","1863","delay"]),
seg("Spain abolished slavery in Puerto Rico in 1873, and in Cuba in 1886. The last country in the Americas was Brazil, the largest destination of the Atlantic trade.",[CUBA,BRAZIL],"fire",["1873","1886","Brazil"],"ACT THREE • THE LAST"),
seg("Brazil banned the trade in 1850 and passed gradual laws after that. Abolitionist campaigns, mass escapes and the refusal of the army to hunt runaways made slavery impossible to sustain.",[BRAZIL,SCHOL],"wind",["1850","escapes","army"]),
seg("On the thirteenth of May 1888, Princess Isabel signed the Golden Law, abolishing slavery in Brazil. It was four hundred and forty-four years after the ships arrived in Lagos.",[ISABEL,BRAZIL],"fire",["1888","Golden Law","forty-four"]),
seg("What remained? First, the scale. Historians estimate that around twelve and a half million Africans were embarked on ships across the Atlantic. Around ten and a half million survived the crossing.",[MAP,SCHOL],"wind",["scale","twelve","survived"],"ACT FOUR • WHAT REMAINED"),
seg("The voyages are documented in the Slave Voyages database, built by historians from records in many countries. Behind every number is a life we can only partly recover.",[SCHOL,MUSEUM],"fire",["documented","records","life"]),
seg("Second, the diaspora. The descendants of those people built cultures, languages, religions, music and nations across the Americas and Europe. Much of the modern world's culture carries their influence.",[DIASPORA,MAP],"fire",["diaspora","cultures","influence"]),
seg("Third, the inequality. Freedom came without land, capital or compensation. Racism built to justify slavery outlived it, through segregation, colonialism and discrimination.",[SCHOL,MUSEUM],"wind",["inequality","racism","outlived"]),
seg("And fourth, the memory. Forts like Elmina and Cape Coast are memorials now. In 2015, the United Nations unveiled the Ark of Return memorial in New York. Debates about recognition and repair continue today.",[DOOR,MEMORIAL],"fire",["memorials","2015","repair"]),
seg("This season told the story through contracts, treaties and decisions. Each step was taken by people who could have chosen differently. That is the lesson: great injustices are built by ordinary choices, and dismantled by them too.",[SCHOL,ACT],"wind",["choices","injustices","dismantled"]),
seg("Next season, we change direction completely. Season Four is about survival: people at sea and in the Sahara who faced impossible odds, and the decisions that kept them alive.",[MAP,SCHOL],"wind",["survival","Sahara","alive"],"NEXT SEASON • AGAINST THE ODDS"),
seg("For now, one last question. If great injustices are built from ordinary decisions, what ordinary decisions are we making today that history will judge?",[DOOR,SCHOL],"fire",["injustices","decisions","judge"]),
]
H=["#UntoldHistory","#AfricanHistory","#Abolition","#AtlanticHistory","#HistoryDocumentary"]
R1=[
seg("Britain abolished the slave trade in 1807. It freed no one already enslaved.",[ACT,PARLIAMENT],"wind",["1807","freed"]),
seg("The act banned British ships from carrying captives.",[ACT,NAVYSHIP],"fire",["banned","ships"]),
seg("Millions remained enslaved in British colonies.",[JAMAICA,SCHOL],"wind",["millions","colonies"]),
seg("Slavery itself was abolished only in 1833, effective 1834.",[PARLIAMENT,ACT],"fire",["1833","1834"]),
seg("Then came forced apprenticeship until 1838.",[JAMAICA,EMANCIPATION],"wind",["apprenticeship","1838"]),
seg("Full freedom took thirty-one years after the trade ban.",[EMANCIPATION,SCHOL],"fire",["thirty-one","freedom"]),
seg("Ending a trade is not the same as ending injustice.",[SCHOL,MAP],"wind",["ending","injustice"]),
seg("Emancipation Day, 1 August, is still celebrated across the Caribbean.",[EMANCIPATION,JAMAICA],"fire",["Emancipation","celebrated"]),
seg("Illegal voyages to Brazil and Cuba continued for decades.",[NAVYSHIP,CUBA],"wind",["Illegal","decades"]),
seg("Full story in the Season Three finale. Why did freedom take so long?",[EMANCIPATION,ACT],"fire",["freedom","long"]),
]
R2=[
seg("At Christmas 1831, sixty thousand enslaved people in Jamaica stopped work.",[JAMAICA,SHARPE],"wind",["1831","sixty thousand"]),
seg("It began as a strike led by a Baptist deacon, Samuel Sharpe.",[SHARPE,JAMAICA],"fire",["strike","Sharpe"]),
seg("It became the largest uprising in British Caribbean history.",[JAMAICA,MAP],"wind",["largest","uprising"]),
seg("It was crushed, and Sharpe was put to death in 1832.",[JAMAICA,SCHOL],"fire",["crushed","1832"]),
seg("But it shook Parliament. Slavery was abolished the following year.",[PARLIAMENT,ACT],"wind",["Parliament","abolished"]),
seg("Sam Sharpe is now one of Jamaica's National Heroes.",[SHARPE,EMANCIPATION],"fire",["National","Heroes"]),
seg("His face appears on Jamaica's fifty dollar note.",[SHARPE,JAMAICA],"wind",["fifty","note"]),
seg("Historians see the uprising as a turning point.",[SCHOL,JAMAICA],"fire",["turning","point"]),
seg("Full story in the Season Three finale. Did the enslaved free themselves?",[SHARPE,EMANCIPATION],"fire",["free","themselves"]),
]
R3=[
seg("The last country in the Americas to abolish slavery was Brazil, in 1888.",[BRAZIL,ISABEL],"wind",["Brazil","1888"]),
seg("Brazil was the largest destination of the Atlantic slave trade.",[BRAZIL,MAP],"fire",["largest","destination"]),
seg("On 13 May 1888, Princess Isabel signed the Golden Law.",[ISABEL,BRAZIL],"wind",["Isabel","Golden Law"]),
seg("Mass escapes and abolitionist campaigns had made slavery impossible to sustain.",[BRAZIL,SCHOL],"fire",["escapes","campaigns"]),
seg("It came 444 years after the first ships arrived in Lagos, Portugal.",[MAP,SCHOL],"wind",["444","Lagos"]),
seg("Freedom came with no land and no compensation.",[BRAZIL,SCHOL],"fire",["land","compensation"]),
seg("The consequences are still debated in Brazil today.",[SCHOL,BRAZIL],"wind",["consequences","today"]),
seg("Brazil also marks the date each year.",[BRAZIL,SCHOL],"fire",["marks","year"]),
seg("Full story in the Season Three finale. What does freedom without resources mean?",[BRAZIL,ISABEL],"fire",["freedom","resources"]),
]
meta={
"EP":m(DATE,"EP","How the Atlantic Slave Trade Ended, From 1807 to 1888, and What Remained | S03 EP14",
 "From Britain's 1807 ban to Brazil's Golden Law of 1888, the Atlantic slave trade and then slavery ended in stages, through campaigns, revolts, wars and laws. Around 12.5 million Africans were embarked; their descendants shaped the modern world.\n\nThe Contract • Season 3, Episode 14 (Finale): How It Ended, and What Remained.\nDocumented: abolition acts 1807, 1833, 1848, 1865, 1888; the 1831 Jamaica uprising; Slave Voyages estimates.\n\nIf great injustices are built from ordinary decisions, which of ours will history judge?",H,
 "The UN's Ark of Return memorial was unveiled in New York in 2015. Season 4, Against the Odds, starts tomorrow: survival at sea and in the Sahara."),
"R1":m(DATE,"R1","1807: Britain Abolished the Slave Trade and Freed No One Already Enslaved | S03 EP14",
 "Why ending the trade was not the end of slavery.\nDocumented: Abolition of the Slave Trade Act 1807; Slavery Abolition Act 1833."+"\n\nWhy did freedom take so long?",["#UntoldHistory","#Abolition","#BritishHistory","#AfricanHistory"],
 "Full freedom in British colonies came on 1 August 1838. Full story: S03 EP14."),
"R2":m(DATE,"R2","Sam Sharpe's 1831 Christmas Uprising: The Strike That Shook Parliament | S03 EP14",
 "The largest uprising in British Caribbean history.\nDocumented: colonial and parliamentary records."+"\n\nDid the enslaved free themselves?",["#UntoldHistory","#Jamaica","#Abolition","#Resistance"],
 "Sam Sharpe is one of Jamaica's National Heroes. Full story: S03 EP14."),
"R3":m(DATE,"R3","Brazil's Golden Law of 1888: The Last Abolition in the Americas | S03 EP14",
 "How slavery ended in the trade's largest destination.\nDocumented: Lei Áurea, 13 May 1888."+"\n\nWhat does freedom without resources mean?",["#UntoldHistory","#Brazil","#Abolition","#AfricanHistory"],
 "Brazil banned the trade in 1850. Full story: S03 EP14."),
}
write(D,TAG,"S03E14",{"EP":EP,"R1":R1,"R2":R2,"R3":R3},meta)
