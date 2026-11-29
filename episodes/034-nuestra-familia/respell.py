RS = [("Nuestra Familia","Nwes-trah Fa-mee-lee-ah"),("Cervantes","Ser-van-tess"),("Guzman","Goos-mahn"),("Lencho","Len-cho"),("Reyna","Ray-nah"),
 ("Villagrana","Vee-yah-grah-nah"),("Sombras","Som-brahs"),("Muzquiz","Moos-keez"),("Rocha","Ro-chah"),("Solorio","So-lor-ee-oh"),("Guillermo","Gee-yair-mo"),
 ("Guillen","Gee-yen"),("Rubalcaba","Roo-bahl-kah-bah"),("Conejo","Ko-nay-ho"),("Chino","Chee-no"),("Missakian","Miss-ack-ee-an"),
 ("Virmani","Veer-mah-nee"),("Boersch","Borsh"),("Gonzalez Rogers","Gon-zah-less Rogers"),("Gruel","Grool"),("wilas","wee-lahs"),("Norteño","Nor-tay-nyo"),
 ("Schwarzenegger","Shwar-ts-en-egger"),("Monterey","Mon-ter-ray"),("Tulare","Too-lah-ree"),("coup d'etat","coo day-tah"),("Yvonne","Ee-vonn"),
 ("Soledad","So-leh-dad"),("Trinidad","Trin-ih-dad"),("Martinez","Mar-tee-nez"),("Antonio","An-toe-nee-oh"),("Perez","Peh-rez"),
 ("F B I","F-B-I"),("U S Attorney","U-S Attorney"),("U S ","U-S "),("D C","D-C"),("J R Auten","J-R Aw-ten"),("Auten","Aw-ten"),("Sixty Minutes","Sixty Minutes")]
def respell(t):
    for a,b in RS: t=t.replace(a,b)
    return t
