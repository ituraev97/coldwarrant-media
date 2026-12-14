import json
HD=lambda s:"CASE FILE 047 · "+s
G=[]
def add(key,type,**k): G.append(dict(key=key,type=type,**k))
add("title","title",title="EL MENCHO",sub="CASE FILE 047 · CJNG · KILLED FEB. 22, 2026 · THE U.S. RECORD")
add("end","title",title="WHO IS NEXT?",sub="CASE FILE 047 · $25 MILLION REWARD · CHARGED, NOT CONVICTED")
add("num15","num",kicker="DEC. 2024 · U.S. STATE DEPARTMENT",text="$15 MILLION",sub="REWARD FOR EL MENCHO",sub2="Raised from $10 million in 2018",source="SOURCES: STATE DEPARTMENT · DEA, DEC. 2024",fs=210,color="#F2B134")
add("num25g","num",kicker="FEB. 23, 2026 · SECURITY SECRETARY GARCIA HARFUCH",text="25 GUARDSMEN",sub="KILLED IN SIX ATTACKS IN JALISCO",sub2="Mexican government count",source="SOURCES: MEXICAN GOVERNMENT, VIA CBS NEWS · PBS",fs=190,color="#D3212D")
add("num85","num",kicker="FEB. 22, 2026 · TWO OFFICIAL COUNTS",text="85 BLOCKADES",sub="ON FEDERAL HIGHWAYS IN 11 STATES",sub2="The president said 250+ roadblocks in 20 states had been cleared",source="SOURCES: MEXICAN GOVERNMENT · AL JAZEERA · PBS",fs=200,color="#2FD0C0")
add("num25m","num",kicker="AUG. 5, 2026 · U.S. DEPARTMENT OF JUSTICE",text="$25 MILLION",sub="REWARD FOR JUAN CARLOS VALENCIA GONZALEZ",sub2="Charged in Washington, presumed innocent",source="SOURCE: DOJ RELEASE · AUG. 5, 2026",fs=210,color="#F2B134")
add("num6b","num",kicker="MARCH 7, 2025 · EL MENCHITO SENTENCED",text="$6 BILLION",sub="ORDERED FORFEITED",sub2="Plus life in prison and thirty years",source="SOURCE: DOJ RELEASE · MARCH 7, 2025",fs=220,color="#F2B134")
add("doc_counts","doc",kicker="THE WASHINGTON INDICTMENT",header=HD("U.S. v. OSEGUERA-CERVANTES · D.D.C."),title="Three counts",lines=["Continuing criminal enterprise","Conspiracy to import cocaine and methamphetamine","Firearm use in drug trafficking"],hl=0,stamp="ALLEGATIONS",source="SOURCE: SUPERSEDING INDICTMENT, CASE 1:14-CR-51-2",tfs=96,fs=34)
add("doc_family","doc",kicker="THE FAMILY IN U.S. COURTS",header=HD("SENTENCES"),title="Four relatives, four sentences",lines=["Son: life plus 30 years (Mar. 2025)","Brother-in-law: 30 years (Jun. 2025)","Son-in-law: 140 months (Dec. 2025)","Brother Tony Montana: 22.5 years (Nov. 2026)"],hl=3,stamp="PER DOJ · DEA · AP",source="SOURCES: DOJ · DEA · ASSOCIATED PRESS",tfs=76,fs=32)
add("q_cole","quote",kicker="AUG. 5, 2026 · DEA ADMINISTRATOR",q="El Mencho's demise did not end CJNG.",who="Terrance Cole, DEA Administrator",source="SOURCE: DEA, REMARKS AT THE ANNOUNCEMENT",fs=104,top=280)
add("q_embassy","quote",kicker="FEB. 2026 · U.S. EMBASSY IN MEXICO",q="Complementary intelligence.",who="U.S. Embassy statement on the operation",source="SOURCE: U.S. EMBASSY, AS REPORTED BY PBS AND CBS",fs=120,top=290)
add("tl_case","timeline",kicker="THE HUNT, STEP BY STEP",title="FROM A SAN FRANCISCO BAR TO TAPALPA",source="SOURCES: DOJ · STATE DEPT · AP · INSIGHTCRIME · MEXICAN GOVERNMENT",events=[dict(y="1990S",t="Heroin conviction, California"),dict(y="APR 2015",t="Kingpin Act designation"),dict(y="2018",t="Reward raised to $10M"),dict(y="DEC 2024",t="Reward raised to $15M"),dict(y="FEB 2026",t="Killed near Tapalpa",hot=True),dict(y="AUG 2026",t="$25M for the next leader")])
json.dump(G,open("gspec.json","w"),indent=1); print(len(G),"scenes")
