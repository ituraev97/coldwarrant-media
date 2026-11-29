RS=[("Caro Quintero","Kah-roh Keen-tair-oh"),("Quintero Arellanes","Keen-tair-oh Ah-reh-yah-nes"),("Camarena","Kah-mah-ray-nah"),("Kiki","Kee-kee"),("Guadalajara","Gwah-dah-lah-hah-rah"),
("Badiraguato","Bah-dee-rah-gwah-toh"),("Sinaloa","Sin-ah-loh-ah"),("Zavala Avelar","Zah-vah-lah Ah-veh-lahr"),("Zavala","Zah-vah-lah"),("Búfalo","Boo-fah-loh"),("Chihuahua","Chee-wah-wah"),
("Félix Gallardo","Fay-leeks Guy-ar-doh"),("Gallardo","Guy-ar-doh"),("Fonseca","Fon-seh-kah"),("Mexicali","Meh-hee-kah-lee"),("Choix","Choyss"),("Mika","Mee-kah"),
("Komatireddy","Koh-mah-tee-red-dee"),("Tarentino","Tah-ren-tee-noh"),("Macedonio","Mah-seh-doh-nee-oh"),("Zuno Arce","Zoo-noh Ar-seh"),("Joaquín El Chapo Guzmán","Hwah-keen El Chah-poh Goos-mahn"),
("Narco of Narcos","Nar-koh of Nar-kohs"),("Miguel Ángel","Mee-gel Ahn-hel"),("Ernesto","Er-ness-toh"),("Francisco Navarro","Fran-sees-koh Nah-vah-roh"),("Saritha","Sah-ree-tah"),("Frederic","Fred-rick"),
("DEA","D-E-A"),("FBI","F-B-I"),("Costa Rica","Kos-tah Ree-kah")]
def respell(t):
    for a,b in RS: t=t.replace(a,b)
    return t
