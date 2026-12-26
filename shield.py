url = input("Paste the link: ")
score = 0
words = ["bankak", "free", "prize", "login", "verify", ".xyz", ".top","مجانا","اربح","جائزة","هدية"]

for word in words:
    if word in url:
        score = score + 25
        print("Found:")
        print(word)
if "@" in url:
    score = score + 50
    print("Found: @ trick")
if not url.startswith("https://"):
   score = score + 25
   print("Found: no https")
print("Danger score:")
print(score)
if score >= 50:
    print("RESULT: DANGEROUS, do not open")
elif score >= 25:
    print("RESULT: Be careful")
else:
    print("RESULT: No clear danger signs")