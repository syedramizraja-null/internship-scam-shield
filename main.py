training_data = [
    ("pay registration fee and get guaranteed certificate", "scam"),
    ("deposit money first no interview needed", "scam"),
    ("remote python internship stipend interview on google meet", "genuine"),
    ("apply on company website selection after assignment", "genuine"),
    ("urgent payment required training charge certificate guaranteed", "scam"),
    ("send deposit on whatsapp limited seats apply immediately", "scam"),
    ("guaranteed job placement pay security amount today", "scam"),
    ("selected without interview share bank details registration charges", "scam"),
    ("python intern mentorship weekly tasks stipend monthly duration three months", "genuine"),
    ("official email offer letter after technical interview assignment", "genuine"),
    ("apply through careers page selection process mentor guidance", "genuine"),
    ("remote internship project work team meetings certificate after completion", "genuine"),
    ("pay training fee before joining whatsapp only", "scam"),
    ("registration charges refundable after certificate completion", "scam"),
    ("selected directly send aadhaar bank account details", "scam"),
    ("earn 50000 monthly no experience pay security deposit", "scam"),
    ("limited offer pay now job guaranteed telegram contact", "scam"),
    ("python intern team mentor code review monthly stipend", "genuine"),
    ("internship fee 2999 certificate without work", "scam"),
    ("unpaid internship no fee mentor project portfolio", "genuine"),
    ("stipend 8000 remote python tasks weekly review", "genuine"),
    ("apply careers page interview assignment offer letter", "genuine"),
    ("three months internship certificate after project completion", "genuine"),
    ("official company email hr interview schedule", "genuine"),
    ("congratulations onboarding amount refundable pay today", "scam"),
    ("processing charges required before joining letter", "scam"),
    ("laptop deposit refundable direct joining no assessment", "scam"),
    ("send otp aadhaar pan bank account verification urgent", "scam"),
    ("typing work earn daily telegram registration amount", "scam"),
    ("hr gmail selected without test pay joining amount", "scam"),
    ("certificate program fee guaranteed placement limited seats", "scam"),
    ("refundable security amount whatsapp hr urgent payment", "scam"),
    ("simple copy paste work salary 60000 pay registration", "scam"),
    ("training kit charges compulsory certificate without project", "scam"),
    ("offer confirmed pay onboarding charges immediately", "scam"),
    ("direct selection deposit first offer letter later", "scam"),
    ("apply portal assessment panel interview written offer", "genuine"),
    ("learning plan supervisor weekly feedback project internship", "genuine"),
    ("company domain email technical round selection assignment", "genuine"),
    ("stipend paid monthly mentor code review remote intern", "genuine"),
    ("unpaid research internship supervisor meeting no amount payable", "genuine"),
    ("careers page application interview schedule hr official email", "genuine"),
    ("three month internship project completion certificate supervisor feedback", "genuine"),
    ("python intern team standup mentor tasks monthly stipend", "genuine"),
    ("selection process assignment interview offer letter no charges", "genuine"),
    ("remote internship learning outcomes mentor guidance weekly review", "genuine"),
    ("official website apply eligibility duration stipend clearly mentioned", "genuine"),
    ("internship project portfolio mentor no fee no deposit", "genuine"),
]

test_data = [
    ("internship seat blocked after verification charges payment link shared", "scam"),
    ("selected candidate must purchase training material before joining", "scam"),
    ("earn weekly income simple form filling enrolment amount required", "scam"),
    ("offer released after document charges paid through personal account", "scam"),
    ("direct placement assistance charge applicable before company interview", "scam"),
    ("official portal application aptitude test interview monthly stipend", "genuine"),
    ("unpaid internship mentor project certificate completion no registration fee", "genuine"),
    ("remote python intern code review weekly tasks offer letter", "genuine"),
    ("company email assignment evaluation technical discussion selection process", "genuine"),
    ("learning internship supervisor guidance portfolio project no deposit", "genuine"),

]
stop_words = {"and", "on", "after", "through", "for", "the", "a", "an", "to", "of", "in"}

def clean_words(text):
    text = text.lower()
    for symbol in ".,!?;:()[]{}'\"-_/":
        text = text.replace(symbol, " ")
    return text.split()

danger_phrases = {
    "pay fee": 6,
    "registration fee": 6,
    "security deposit": 8,
    "training charges": 6,
    "guaranteed certificate": 5,
    "no interview": 5,
    "without interview": 5,
    "bank details": 5,
    "whatsapp only": 4,
    "telegram only": 4,
    "pay now": 5,
    "onboarding amount": 12,
    "onboarding charges": 12,
    "processing amount": 10,
    "laptop deposit": 10,
    "refundable amount": 8,
    "certificate is guaranteed": 8,
    "certificate guaranteed": 8,
    "pay refundable": 8,
    "confirmation charges": 10,
    "upi screenshot": 8,
    "security amount": 10,
    "amount transfer": 8,
    "caution money": 10,
    "activation amount": 10,
    "admission amount": 10,
    "verification charges": 10,
    "payment link": 8,
    "placement assistance charge": 10,
    "assistance charge": 8,
    "document charges": 10,
    "enrolment amount": 10,
    "purchase training material": 8,
}

good_phrases = {
    "no fee": 6,
    "no charges": 6,
    "no deposit": 6,
    "no payment required": 6,
    "official email": 4,
    "offer letter": 4,
    "careers page": 4,
    "selection process": 4,
    "mentor guidance": 3,
    "monthly stipend": 3,
    "no registration fee": 8,
}

def phrase_scores(text):
    text = text.lower()
    scam_bonus = 0
    genuine_bonus = 0
    danger_found = []
    good_found = []

    for phrase, points in danger_phrases.items():
        if phrase in text:
            scam_bonus += points
            danger_found.append(phrase)

    for phrase, points in good_phrases.items():
        if phrase in text:
            genuine_bonus += points
            good_found.append(phrase)

    return scam_bonus, genuine_bonus, danger_found, good_found

# Train word counters
scam_words = {}
genuine_words = {}

for offer, label in training_data:
    for word in clean_words(offer):
        if word in stop_words:
            continue

        if label == "scam":
            scam_words[word] = scam_words.get(word, 0) + 1
        else:
            genuine_words[word] = genuine_words.get(word, 0) + 1

print("Training examples:", len(training_data))
print("Test examples:", len(test_data))

# Accuracy test
correct = 0

for offer, label in test_data:
    test_scam_score = 0
    test_genuine_score = 0

    for word in clean_words(offer):
        if word in stop_words:
            continue
        test_scam_score += scam_words.get(word, 0)
        test_genuine_score += genuine_words.get(word, 0)

    phrase_scam, phrase_genuine, _, _ = phrase_scores(offer)
    test_scam_score += phrase_scam
    test_genuine_score += phrase_genuine

    if test_scam_score > test_genuine_score:
        prediction = "scam"
    elif test_genuine_score > test_scam_score:
        prediction = "genuine"
    else:
        prediction = "medium"

    if prediction == label:
        correct += 1
    else:
        print("WRONG | real:", label, "| predicted:", prediction, "|", offer)

accuracy = correct / len(test_data) * 100
print("Accuracy:", correct, "/", len(test_data), "=", accuracy, "%")

def check_offer(new_offer):
    scam_score = 0
    genuine_score = 0
    danger_signs = []
    good_signs = []

    for word in clean_words(new_offer):
        if word in stop_words:
            continue

        scam_count = scam_words.get(word, 0)
        genuine_count = genuine_words.get(word, 0)

        scam_score += scam_count
        genuine_score += genuine_count

        if scam_count > genuine_count:
            danger_signs.append(word)
        elif genuine_count > scam_count:
            good_signs.append(word)

    phrase_scam, phrase_genuine, danger_phrases_found, good_phrases_found = phrase_scores(new_offer)
    scam_score += phrase_scam
    genuine_score += phrase_genuine
    danger_signs.extend(danger_phrases_found)
    good_signs.extend(good_phrases_found)

    safe_phrase_words = {
        "no fee": ["no", "fee"],
        "no charges": ["no", "charges"],
        "no deposit": ["no", "deposit"],
        "no payment required": ["no", "payment", "required"],
    }

    for safe_phrase, words_to_remove in safe_phrase_words.items():
        if safe_phrase in good_signs:
            for word in words_to_remove:
                if word in danger_signs:
                    danger_signs.remove(word)

    if "no interview" in danger_signs:
        for word in ["no", "interview"]:
            if word in good_signs:
                good_signs.remove(word)

    danger_signs = list(dict.fromkeys(danger_signs))
    good_signs = list(dict.fromkeys(good_signs))

    if "no" in good_signs and "no fee" in good_signs:
        good_signs.remove("no")

    total_score = scam_score + genuine_score

    if total_score == 0:
        scam_percent = 0
        genuine_percent = 0
        confidence = 0
    else:
        scam_percent = round(scam_score / total_score * 100, 1)
        genuine_percent = round(genuine_score / total_score * 100, 1)
        confidence = max(scam_percent, genuine_percent)

    print("New offer:", new_offer)
    print("Scam score:", scam_score)
    print("Genuine score:", genuine_score)
    print("Scam chance:", scam_percent, "%")
    print("Genuine chance:", genuine_percent, "%")
    print("Confidence:", confidence, "%")

    if scam_score > genuine_score:
        print("Prediction: HIGH RISK - possible scam")
        print("Advice: Do not pay any fee or deposit. Verify the company on its official website and official email first.")
    elif genuine_score > scam_score:
        print("Prediction: LOW RISK - looks genuine")
        print("Advice: Looks safer, but still verify the company, role, stipend, and offer letter before sharing personal documents.")
    else:
        print("Prediction: MEDIUM RISK - not sure, verify carefully")
        print("Advice: Not enough clear signs. Check the official website, company email, selection process, and never pay to get selected.")

    print("Danger signs:", danger_signs)
    print("Good signs:", good_signs)
    print()

while True:
    new_offer = input("Paste internship offer (or type quit): ").lower()

    if new_offer == "quit":
        print("Bye. Stay safe from scam internships.")
        break

    if new_offer.strip() == "":
        print("Please paste an offer or type quit.")
        continue

    check_offer(new_offer)