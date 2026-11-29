# CASE FILE 034 - David "DC" Cervantes / Nuestra Familia. Real spellings; pre.py -> episode.py (respelled for Kokoro).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lines_c import T
SHOTS = {}
try:
    from shots_c import SHOTS
except Exception as e:
    print("no shots", e)
LINES = [(t, SHOTS.get(i, []), {"gap": g, "speed": min(sp, 1.0), "id": i}) for i, t, g, sp in T]
_NUM = [("one hundred twenty months","120 months"),("One hundred twenty months","120 months"),("one hundred seventy-five months","175 months"),("One hundred seventy-five months","175 months"),
 ("One hundred seventy-five.","175."),("one hundred forty-four and one hundred seventy-five months","144 and 175 months"),
 ("October twenty twenty-four","October 2024"),("June seventeenth, twenty twenty-five","June 17, 2025"),("On October second, twenty twenty-four","On October 2, 2024"),
 ("August twenty-fifth, twenty twenty-one","August 25, 2021"),("September sixteenth","September 16"),("June seventh","June 7"),("In May twenty twenty-four","In May 2024"),
 ("April twenty thirteen and July twenty nineteen","April 2013 and July 2019"),("In June twenty nineteen","In June 2019"),
 ("twenty twenty-two","2022"),("twenty twenty-three","2023"),("twenty twenty-four","2024"),("twenty twenty-five","2025"),("twenty twenty-one","2021"),("Two thousand eight","2008"),("two thousand eight","2008"),
 ("Two thousand four","2004"),("two thousand four","2004"),("two thousand five","2005"),("two thousand seven","2007"),("end of two thousand three","end of 2003"),("In two thousand eight","In 2008"),
 ("twenty fifteen","2015"),("twenty sixteen","2016"),("twenty nineteen","2019"),("nineteen sixty-five","1965"),("nineteen sixties","1960s"),("nineteen eighty-nine","1989"),("nineteen nineties","1990s"),
 ("seventy-six years old","76 years old"),("Seventy-three","73"),("Seventy-six","76"),("seventy-six","76"),("seventy","70"),("fifty-nine","59"),("forty-five","45"),("twenty-eight to seventy-three","28 to 73"),
 ("twenty-two","22"),("Twenty-two and a half hours","22.5 hours"),("twenty-eight","28"),("forty feet","40 feet"),("sixteen years","16 years"),("forty gang","40 gang"),
 ("fourteen people","14 people"),("six state prisons","6 state prisons"),("Seven men","7 men"),("zero three four","034"),("zero two nine","029"),("Ten years","10 years"),("ten of them","10 of them"),
 ("more than fifty","more than 50"),("Seventeen","17"),("seventeen","17"),("Sixty Minutes","60 Minutes")]
_BACK = [(b, a) for a, b in __import__("respell").RS] + [("D C", "DC"), ("F B I", "FBI"), ("U S Attorney", "U.S. Attorney"), ("J R Auten", "J.R. Auten")]
DISPLAY = _BACK + _NUM
META = {"case": "034", "label": "ONE HUNDRED TWENTY MONTHS", "title": "Inside Nuestra Familia: The General of Its 'Justice Department'",
 "imgs": {}, "mute_nat": [],
 "credit": "Archive footage: California State Archives (public domain), labeled FILE FOOTAGE. Photos: Wikimedia Commons (see description). Appearance of U.S. government visual information does not imply or constitute endorsement.",
 "reveals": ["c7", "h8", "i4"], "chap": {"a1": ("I", "THE OFFICE"), "b1": ("II", "OUR FAMILY"), "d1": ("III", "THE FIRST COLLAPSE"), "e1": ("IV", "THE ONLY GENERAL"), "f1": ("V", "FIVE FINDINGS"), "g1": ("VI", "FIVE YEARS OF LISTENING"), "h1": ("VII", "THE TRIAL"), "i1": ("VIII", "TEN YEARS"), "j1": ("IX", "THE DATES")}, "amb": {}, "shorts": []}
