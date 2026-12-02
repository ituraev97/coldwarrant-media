import json
HD=lambda s:"CASE FILE 036 · "+s
DJ="SOURCE: U.S. DEPARTMENT OF JUSTICE · JULY 20, 2026"
G=[]
def add(key,type,**k): G.append(dict(key=key,type=type,**k))
add("title","title",title="EL MAYO: THE FLIGHT",sub="CASE FILE 036 · CONVICTED · LIFE IN PRISON")
add("end","title",title="LIFE WITHOUT PAROLE",sub="ISMAEL ZAMBADA GARCIA · CASE FILE 036")
add("num15b","num",kicker="DOJ · FORFEITURE MONEY JUDGMENT",text="$15 BILLION",sub="FORFEITURE ORDERED",sub2="A court judgment, not cash seized",source=DJ,fs=270,color="#F2B134")
add("num35","num",kicker="CONTINUING CRIMINAL ENTERPRISE COUNT",text="35 YEARS",sub="JAN. 1989 – JAN. 2024",sub2="One charge, as written in the indictment",source="SOURCE: DOJ PLEA RELEASE · AUG. 25, 2025",fs=300,color="#FF7A4D")
add("num15m","num",kicker="REWARD · RAISED IN 2021",text="$15 MILLION",sub="FOR HIS CAPTURE",sub2="Indicted 2009 and 2012",source="SOURCE: ASSOCIATED PRESS · JULY 26, 2024",fs=250,color="#F2B134")
add("num1m","num",kicker="ADMITTED IN HIS PLEA · PER AP",text="1.5 MILLION KG",sub="OF COCAINE, AT LEAST",sub2="Plus heroin and fentanyl",source="SOURCE: ASSOCIATED PRESS · JULY 20, 2026",fs=200,color="#FF7A4D")
add("q_nocella","quote",kicker="JULY 20, 2026 · U.S. ATTORNEY, E.D.N.Y.",q="Today, that chapter closes for good.",who="Joseph Nocella Jr.",source=DJ,fs=100,top=280)
add("q_zam","quote",kicker="JULY 20, 2026 · IN COURT · PER AP",q="I recognize the grave harm that illegal drugs have done to the people of the United States, of Mexico and elsewhere.",who="Ismael Zambada Garcia",source="SOURCE: ASSOCIATED PRESS",fs=64,top=240)
add("q_cole","quote",kicker="JULY 20, 2026 · DEA ADMINISTRATOR",q="No matter how powerful you become or how long you evade justice, DEA will not stop pursuing you.",who="Terrance Cole",source=DJ,fs=70,top=240)
add("q_wray","quote",kicker="JULY 26, 2024 · FBI DIRECTOR",q="Eluded law enforcement for decades.",who="Christopher Wray",source="SOURCE: ASSOCIATED PRESS · JULY 26, 2024",fs=100,top=280)
add("doc_counts","doc",kicker="GUILTY PLEA · AUG. 25, 2025 · BROOKLYN",header=HD("DOJ RELEASE · SUMMARY"),title="Two counts",lines=["Principal leader of a continuing criminal enterprise","Racketeering (RICO)","Mandatory life sentence","$15 billion forfeiture"],hl=-1,stamp="CONVICTED",source="SOURCE: DOJ PLEA RELEASE · AUG. 25, 2025",tfs=90,fs=36)
add("doc_how","doc",kicker="HOW PROSECUTORS DESCRIBE THE MACHINE",header=HD("DOJ RELEASE · SUMMARY"),title="Four moving parts",lines=["Cocaine bought at wholesale prices","Fentanyl made from Chinese precursors","Billions in proceeds laundered back","Bribes to officials who protected shipments"],hl=-1,stamp="PER DOJ",source=DJ,tfs=90,fs=34)
add("doc_two","doc",kicker="TWO VERSIONS OF THE FLIGHT",header=HD("REPORTS · JULY 2024"),title="What we know and don't",lines=["U.S. official: he thought he was inspecting property","His lawyer: he was kidnapped and flown to the U.S.","Mexico: took no part in the arrest","Court record: no ruling on how he got there"],hl=-1,stamp="DISPUTED",source="SOURCES: ASSOCIATED PRESS · REUTERS · MEXICAN GOVERNMENT",tfs=90,fs=32)
add("tl_wanted","timeline",kicker="THE WANTED YEARS",title="FROM INDICTMENT TO ARREST",source="SOURCES: ASSOCIATED PRESS (JULY 26, 2024) · DOJ",events=[dict(y="2009",t="Indicted, northern Illinois"),dict(y="APR 2012",t="Indicted in Texas: murder, conspiracy"),dict(y="2016-17",t="Chapo arrested, extradited"),dict(y="2021",t="Reward raised to $15 million"),dict(y="FEB 2024",t="Fentanyl conspiracy charge"),dict(y="JUL 25, 2024",t="Arrested near El Paso",hot=True)])
add("tl_court","timeline",kicker="THE COURT RECORD",title="PLEA TO SENTENCE",source="SOURCES: DOJ RELEASES · ASSOCIATED PRESS · REUTERS",events=[dict(y="AUG 25, 2025",t="Pleads guilty, Brooklyn"),dict(y="DEC 1, 2025",t="Guzman Lopez pleads guilty, Chicago"),dict(y="JAN 13, 2026",t="Sentencing first set"),dict(y="JUL 20, 2026",t="Life without parole",hot=True)])
 
add("q_memo","quote",kicker="SENTENCING MEMO · PROSECUTORS · PER AP",q="It would be difficult to overstate the magnitude of the defendant's crimes.",who="U.S. prosecutors",source="SOURCE: ASSOCIATED PRESS · JULY 20, 2026",fs=78,top=260)
add("q_sec","quote",kicker="SENTENCING MEMO · PER AP",q="Serious security concerns.",who="U.S. prosecutors, on Zambada",source="SOURCE: ASSOCIATED PRESS · JULY 20, 2026",fs=110,top=290)
add("q_oc","quote",kicker="OCCRP · JULY 2026",q="Massive internal succession battle.",who="OCCRP, on the cartel after the sentence",source="SOURCE: OCCRP",fs=100,top=290)
add("doc_gl","doc",kicker="GUZMAN LOPEZ · PLEA · DEC. 1, 2025 · CHICAGO",header=HD("DOJ RELEASE · SUMMARY"),title="What he admitted",lines=["Drug conspiracy","Continuing criminal enterprise","Stipulated international kidnapping offense","No cooperation credit for it"],hl=2,stamp="PLEADED GUILTY",source="SOURCE: DOJ RELEASE · DEC. 2, 2025",tfs=90,fs=36)
add("doc_bros","doc",kicker="THE CHAPITOS · PER DOJ",header=HD("DOJ RELEASE · SUMMARY"),title="His brothers",lines=["Ovidio: pleaded guilty, July 2025","Ivan Archivaldo: fugitive, charged","Jesus Alfredo: fugitive, charged","State Dept. rewards: up to $10 million"],hl=-1,stamp="ALLEGATIONS",source="SOURCE: DOJ RELEASE · DEC. 2, 2025",tfs=90,fs=34)
json.dump(G,open("gspec.json","w"),indent=1); print(len(G),"scenes")
