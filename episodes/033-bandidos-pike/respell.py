RS = [("Benesh","Ben-ish"),("Portillo","Por-tee-yo"),("Negrete","Neh-gray-tay"),("Wegers","Weg-ers"),("Fuchs","Fyooks"),("DeGuerin","Duh-Gair-in"),
 ("Atascosa","At-uh-sko-suh"),("KSAT","K-S-A-T"),("Click2Houston","Click Two Houston"),("San Leon","San Lee-on"),("Palo Pinto","Pah-lo Pin-toe"),
 ("Aransas","Uh-ran-zus"),("Conroe","Kahn-roe"),("Schaffer","Shaf-er"),("Barger","Bar-jer"),("Romo","Roh-moh"),("FBI","F-B-I"),("DEA","D-E-A"),
 ("U.S. Attorney","U-S Attorney"),("U.S. Marshals","U-S Marshals"),("Cossacks","Kossacks"),("Higginson","Higg-in-son"),("Ezra","Ez-ruh")]
def respell(t):
    for a,b in RS: t=t.replace(a,b)
    return t
