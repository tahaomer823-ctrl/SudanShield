url = input("Paste the link: ")
score = 0
words = ["bankak", "free", "prize", "login", "verify", ".xyz", ".top"]

for word in words:
    if word in url:
        score = score + 25
        print("Found:")
        print(word)

print("Danger score:")
print(score)
if score >= 50:
    print("RESULT: DANGEROUS, do not open")
elif score >= 25:
    print("RESULT: Be careful")
else:
    print("RESULT: No clear danger signs")