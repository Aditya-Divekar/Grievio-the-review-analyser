import csv, random
random.seed(42)
M = {"B":"booking/payment","R":"refund/cancellation","O":"operator service",
     "C":"customer support","A":"app bug","P":"praise/other"}
# each phrase: "text" ; a trailing * means high priority
CORE = {
("B","english"): """money got deducted but no ticket*|payment failed and the amount is gone from my account*|i was charged twice for one seat*|booking shows failed but my bank shows debit*|no confirmation after paying*|upi payment keeps failing|my card gets declined at checkout|coupon code is not applying|fare increased on the payment screen|extra charges were added at the last step|netbanking option is missing|not able to book two seats together|seat could not be locked during booking|the invoice amount is wrong|offer discount was not given|passenger details cannot be edited while booking|wallet balance cannot be used""",
("B","hinglish"): """paise kat gaye par ticket nahi mila*|payment fail hua lekin account se amount gaya*|ek seat ke do baar paise kat gaye*|booking failed dikha raha hai par paisa debit ho gaya*|payment ke baad confirmation nahi aaya*|upi se payment nahi ho raha|card baar baar decline ho raha hai|coupon apply nahi ho raha|last me fare badh gaya|extra charge jod diya checkout pe|netbanking ka option nahi dikh raha|do seat ek saath book nahi ho rahi|seat select hoke bhi book nahi hui|invoice me galat amount hai|offer wala discount nahi mila|passenger ka naam edit nahi hota|wallet ka balance use nahi ho raha""",
("R","english"): """my refund has not arrived*|still waiting for my money back*|refund is pending for two weeks*|only half the refund came*|ticket was cancelled but no refund*|refund status says done but bank has nothing*|how can i cancel my ticket|cancellation charge is too high|i want to cancel one seat only|cancel option is hard to find|i booked the wrong date and want to cancel|refund went to wallet instead of bank|cancellation policy is not clear|please return my cancellation amount*|i want my fare refunded*|can i cancel without charges|refund takes too many days""",
("R","hinglish"): """mera refund abhi tak nahi aaya*|paisa wapas milne ka wait kar raha hu*|do hafte se refund atka hai*|aadha hi refund mila*|ticket cancel ki par paisa wapas nahi aaya*|refund ho gaya likha hai par bank me kuch nahi*|ticket cancel kaise kare|cancellation charge bahut zyada hai|sirf ek seat cancel karni hai|cancel ka button nahi mil raha|galat date book ho gayi, cancel karna hai|refund wallet me daal diya, bank me chahiye|cancel karne ka niyam samajh nahi aata|mera cancellation ka paisa lautao*|mujhe pura fare wapas chahiye*|bina charge ke cancel ho sakta hai kya|refund me bahut din lagte hai""",
("O","english"): """the bus never came*|bus is very late and we are still waiting*|the driver was driving dangerously*|we were dropped far from our stop at midnight*|the driver looked sleepy*|staff behaviour made us feel unsafe*|the bus broke down in the middle of the highway*|boarding point was changed without notice*|the ac did not work|seats were dirty|the bus was late by two hours|charging point was dead|blanket was smelly|the seat given was different from the one booked|the conductor was rude|there was no toilet break|loud music played the whole way""",
("O","hinglish"): """bus aayi hi nahi*|bus bahut late hai aur hum abhi wait kar rahe hai*|driver khatarnak tarike se chala raha tha*|aadhi raat ko stop se door utaar diya*|driver ko neend aa rahi thi*|staff ke behaviour se unsafe laga*|bus highway ke beech me kharab ho gayi*|boarding point bina bataye badal diya*|ac band tha|seat bahut gandi thi|bus do ghante late thi|charging point kaam nahi kar raha tha|kambal se badbu aa rahi thi|booked seat ki jagah dusri seat di|conductor bahut rude tha|toilet ke liye bus nahi roki|pura raasta tez gaane bajaye""",
("C","english"): """nobody answers the helpline|support has not replied to my mail|the support agent was rude|chat bot keeps repeating the same lines|customer care cut my call|support closed my complaint without solving it|i was on hold for forty minutes|they promised a callback and never called|there is no way to reach a real person|support gives a new date every time|the help section is useless|the agent did not understand my issue|my ticket with support is open for a week|they only send copy paste replies|support kept transferring my call|no one from the help team responds|customer care has no solution""",
("C","hinglish"): """helpline koi uthata hi nahi|support ne mail ka jawab nahi diya|support agent badtameez tha|chat bot ek hi baat bolta rehta hai|customer care ne call kaat diya|bina solve kiye complaint band kar di|chalis minute hold pe rakha|callback bolke phone hi nahi kiya|kisi insaan se baat karne ka tarika nahi hai|support har baar nayi date deta hai|help section kisi kaam ka nahi|agent ko meri problem samajh hi nahi aayi|support ticket ek hafte se open hai|bas copy paste reply bhejte hai|call ek se dusre ko transfer karte rahe|help team se koi respond nahi karta|customer care ke paas koi solution nahi""",
("A","english"): """the app crashes on opening|the app freezes on the seat map|otp never arrives for login|the app keeps logging me out|search button does nothing|selected date changes by itself|live tracking shows the wrong location|the screen goes blank on my tickets*|the app is very slow after the update|filters reset again and again|notifications come very late|text gets cut off on my phone|the page keeps reloading|the app will not install the update|the map does not load|the app drains my battery|saved passengers disappear from the app""",
("A","hinglish"): """app khulte hi band ho jata hai|seat map pe app atak jata hai|login ka otp aata hi nahi|app baar baar logout kar deta hai|search button kaam nahi karta|date apne aap badal jati hai|live tracking galat jagah dikhata hai|ticket wala screen blank ho jata hai*|update ke baad app bahut slow hai|filter baar baar reset hota hai|notification bahut late aata hai|mere phone me text kat jata hai|page baar baar reload hota hai|app update install nahi ho raha|map load hi nahi hota|app battery bahut khata hai|saved passenger app se gayab ho jate hai""",
("P","english"): """very easy to book|the journey was comfortable|bus reached on time|staff was helpful|clean bus and good seats|great experience overall|the app is simple to use|booking took two minutes|driver drove safely|good offers|nice service|it was okay, nothing special|please add dark mode|please add more buses on weekends|i would like a hindi option|first time using it and liked it|value for money""",
("P","hinglish"): """booking bahut aasan hai|safar aaramdayak tha|bus time pe pahunchi|staff ne acchi madad ki|bus saaf thi aur seat badhiya|overall mast experience|app use karna simple hai|do minute me ticket ho gayi|driver ne dhyan se chalaya|offers acche hai|service acchi hai|theek thaak tha, kuch khas nahi|dark mode add karo|weekend pe aur bus chalao|hindi option chahiye|pehli baar use kiya, pasand aaya|paisa vasool""",
}
CORE = {k: v.split("|") for k, v in CORE.items()}
OPEN = {"english": ["", "", "", "hello,", "honestly,", "just saying,", "update:", "so basically", "sir", "FYI"],
        "hinglish": ["", "", "", "bhai", "yaar", "sir", "suno,", "kya bataun,", "dekho,", "hello,"]}
END = {"english": ["", "", "", "please check", "not expected this", "kindly look into it", "very disappointed", "pls fix", "this happened with me", "!!"],
       "hinglish": ["", "", "", "please dekho", "ye umeed nahi thi", "jaldi theek karo", "bahut bura laga", "mere saath aisa hua", "check karo", "!!"]}
PEND = {"english": ["", "", "", "thanks", "will use again", "keep it up", "just my view", ":)"],
        "hinglish": ["", "", "", "dhanyavad", "phir use karunga", "aise hi chalte raho", "bas itna hi", ":)"]}
JOIN = {"english": [" and ", ". also ", ", plus ", ". on top of that "],
        "hinglish": [" aur ", ". upar se ", ", saath me ", ". aur haan "]}

def typo(text):
    if random.random() < 0.25 and len(text) > 12:
        i = random.randrange(2, len(text) - 2)
        if text[i].isalpha():
            text = text[:i] + text[i + 1:]
    return text

plan = [("P",)] * 130
for x in "BROCA":
    plan += [(x,)] * 90
pairs = ["BR","BO","BC","BA","RO","RC","RA","OC","OA","CA"]
for p in pairs:
    plan += [tuple(p)] * 22
random.shuffle(plan)

rows, seen = [], set()
for i, labels in enumerate(plan):
    lang = ["english", "hinglish"][i % 2]
    while True:
        picks = [random.choice(CORE[(x, lang)]) for x in labels]
        high = any(p.endswith("*") for p in picks)
        body = random.choice(JOIN[lang]).join(p.rstrip("*") for p in picks)
        end = random.choice(PEND[lang] if labels == ("P",) else END[lang])
        text = " ".join(s for s in [random.choice(OPEN[lang]), body, end] if s)
        key = "".join(c for c in text.lower() if c.isalnum())
        if key not in seen:
            seen.add(key)
            break
    rows.append([typo(text), ";".join(M[x] for x in labels), "high" if high else "normal", lang])

with open("data/batches/batch_04_generated.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["review_text", "labels", "priority", "language"])
    w.writerows(rows)
print("Rows written:", len(rows))
