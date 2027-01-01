# SudanShield
A simple tool that helps Sudanese users detect suspicious and phishing links.
## What it does
Paste a link, and SudanShield gives it a danger score.
It checks for:
- Missing https
- Suspicious words like "free", "prize", "login"
- Shortened links like bit.ly
- IP addresses instead of a domain name
- The @ trick, like facebook.com@evil.com
- Arabic suspicious words like اربح and مجانا
-  Fake brand names like bankofkhartoum-secure.com
- Punycode (xn--), very long links, and endings like .xyz

## How to run
python shield2.py
## Example
Paste link: http://free-prize-login.bit.ly/win
Danger score: 75
RESULT: DANGEROUS, do not open
## بالعربي
أداة بسيطة بتساعد السودانيين يعرفوا الروابط المشبوهة والمزيفة قبل ما يفتحوها.
