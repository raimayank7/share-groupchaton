# Sponsor cards added 28 Dec 2026 (owner's referral links): data for promos.json + pictures (800x450, drawn as HTML and
# taken with headless Chrome into static/promo/<id>.jpg). Run: python -X utf8 scripts/promo_cards_1228.py
# Wording, numbers and links are the owner's. No bank or company logos: names in text only.
import json, os, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'static' / 'promo'
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

# id, brand line, big words, small under big, 3 points, colours (from, to, accent), href, card title, line, cta, small
C = [
 ('banksathi-join', 'BankSathi', 'Earn from home', 'by sharing bank offers',
  ['Credit cards, accounts, loans', 'Share with people you know', 'Join with my referral link'],
  ('#0b2a5b', '#1e5bb8', '#ffc83d'), 'https://leads.banksathi.com/referral?user_code=141016567',
  'Earn with BankSathi', 'Join BankSathi with my referral link and earn by sharing credit card, bank account and loan offers with people you know.', 'Join BankSathi', 'Earnings as per BankSathi terms'),
 ('zero-balance-account', 'Savings account', 'Zero balance', 'safe account for daily payments',
  ['Earn 7% interest on savings*', 'Safe & cashless payments', '₹15,000+ discounts on 70+ brands'],
  ('#073b3a', '#0f766e', '#fcd34d'), 'https://leads.banksathi.com/?h=WnBOakJaOU9MbEl3Wld0RW9HRWJpUT09',
  'Open a zero balance account', 'Safe, cashless payments, 7% interest on your savings and ₹15,000+ in discounts on 70+ brands with your debit card.', 'Open now', '*T&C apply'),
 ('kotak-811', 'Kotak 811', 'Zero balance', 'savings account',
  ['Up to ₹6,000 cashback*', 'Platinum debit card', 'Earn 7% interest on savings*'],
  ('#3b0a14', '#b91c1c', '#fde68a'), 'https://leads.banksathi.com/?h=UExlTm1aRlk1U2JSOEpsaHF0V0RkUT09',
  'Kotak 811 zero balance account', 'Up to ₹6,000 cashback on transactions, a Platinum debit card and 7% interest on your savings.', 'Open now', '*T&C apply'),
 ('sbi-card', 'SBI Credit Card', 'Smarter spending', 'rewards on every spend',
  ['Reward points on every spend', 'Dining, travel & lifestyle offers', 'Cashback & discounts'],
  ('#0a1f4d', '#2563eb', '#93c5fd'), 'https://leads.banksathi.com/?h=b3JxUXNYSUVHNVVtZnd6REZkQU04Zz09',
  'Get your SBI Credit Card', 'Reward points on every spend, dining, travel and lifestyle offers, cashback and exclusive discounts.', 'Apply now', 'Subject to bank approval. T&C apply'),
 ('hdfc-card', 'HDFC Credit Card', 'Reward-packed', 'choose your card',
  ['1 year Amazon Prime & more*', 'Airport lounge access', 'Cashback on every purchase'],
  ('#0b1d3a', '#1d4ed8', '#f87171'), 'https://leads.banksathi.com/?h=bXhCYVNidG52U3hYMERFMXVNbXp1Zz09',
  'Reward-packed HDFC Credit Card', 'Free 1-year Amazon Prime membership and more, airport lounges, gift voucher, grocery and movie discounts, cashback on every purchase.', 'Apply now', 'Subject to bank approval. T&C apply'),
 ('lifetime-free-card', 'Lifetime free', 'Credit card', 'rewards on every purchase',
  ['40% off on Zomato*', '10% off BookMyShow, Blinkit, Myntra', '15%+ off at partner restaurants'],
  ('#2e1065', '#7c3aed', '#fbbf24'), 'https://leads.banksathi.com/?h=Tmw5NFZTT1ZjaFhGZ0ozc0VsTDVtQT09',
  'Lifetime free credit card', '40% off on Zomato, 10% off on BookMyShow, Blinkit and Myntra, dining offers, EMI above ₹2,500 and up to ₹300 back on your first utility bill.', 'Apply now', 'Subject to approval. T&C apply'),
 ('idfc-card', 'IDFC FIRST Bank', 'Lifetime free', 'credit card',
  ['₹500 welcome gift voucher', 'Up to 75% off movie tickets', 'Airport lounge access'],
  ('#3f0d12', '#9f1239', '#fda4af'), 'https://leads.banksathi.com/?h=ekNmNk9IQ2dEK2M1SytSNmlYRlRwQT09',
  'Lifetime free IDFC credit card', 'Welcome gift voucher worth ₹500, up to 75% off on movie tickets, 25% off restaurant bills, cashback on EMI and airport lounges.', 'Apply now', 'Subject to bank approval. T&C apply'),
 ('kiwi-rupay', 'Kiwi UPI RuPay card', 'Cashback on UPI', 'lifetime free',
  ['2% on scan & pay*', '0.5% on online payments', 'Airport lounge access'],
  ('#052e16', '#15803d', '#bef264'), 'https://leads.banksathi.com/?h=NU9uUTVoNjh6YjJIZnowNnRuUktiUT09',
  'Kiwi UPI RuPay credit card', 'Lifetime free with unlimited cashback: 2% on scan and pay, 0.5% online, airport lounges and 5% on reaching ₹1.5 lakh a year.', 'Apply now', 'Subject to approval. T&C apply'),
 ('jio-payments-bank', 'Jio Payments Bank', 'Smart banking', 'simple for you',
  ['Easy account opening', 'Safe & secure banking', 'Fast UPI payments'],
  ('#0c1445', '#1e40af', '#38bdf8'), 'https://leads.banksathi.com/?h=a3EvSDhNNXFYbWpudjRNdnpoVTlhdz09',
  'Jio Payments Bank account', 'Convenient digital banking: easy account opening, safe and secure, fast UPI payments and digital savings.', 'Open your account', 'T&C apply'),
 ('equitas', 'Equitas 2.0 app', '7%* interest', 'per year on savings',
  ['Zero maintenance charges', 'Reward points on debit card', 'Open in a few taps'],
  ('#3b1f05', '#c2410c', '#fde047'), 'https://leads.banksathi.com/?h=VFFNZUwrU3RldGt1UElCYUUrQmkydz09',
  'Watch your savings sparkle', '7% interest a year, zero maintenance charges and reward points on your debit card. A few taps on the Equitas 2.0 app.', 'Open your account', '*T&C apply'),
 ('dbs-digibank', 'DBS digibank', 'Up to 5.5%', 'a year on savings*',
  ['₹300 welcome cashback', 'Free UPI, IMPS, NEFT, RTGS', 'Mutual funds with no fees'],
  ('#2b0a0a', '#dc2626', '#fecaca'), 'https://leads.banksathi.com/?h=T3gyVHhpYzVxTlZYQThIN3BpRjZldz09',
  'DBS digibank savings account', 'Up to 5.5% a year on savings, ₹300 welcome cashback, free transfers 24x7 and mutual funds with no fees.', 'Open now', '*T&C apply'),
 ('supermoney-pay3', 'super.money', '₹50 off', 'your first Pay in 3 order',
  ['Shop now, pay in 3 parts', 'Use my referral link', 'Download the app'],
  ('#1e1b4b', '#4338ca', '#facc15'), 'https://link.super.money/O45Mc6WlRUb',
  'Flat ₹50 off on Pay in 3', 'Get flat ₹50 off on your first Pay in 3 order on super.money: shop what you love without paying it all upfront.', 'Get super.money', 'T&C apply'),
 ('supermoney-upi', 'super.money UPI', 'Up to 5%', 'cashback every time',
  ['Up to ₹100 on first payment*', 'Smooth UPI payments', 'Use my referral link'],
  ('#172554', '#6d28d9', '#a3e635'), 'https://link.super.money/O45Mc6WlRUb',
  'Cashback on every UPI payment', 'Up to 5% cashback every time you pay with super.money UPI, and up to ₹100 back on your very first payment.', 'Try super.money', '*T&C apply'),
 ('navi-upi', 'Navi UPI', 'Daily cashback', 'on your UPI payments',
  ['Up to ₹10 cashback*', 'Safe & secure payments', 'Use my referral link'],
  ('#042f2e', '#0d9488', '#fde68a'), 'https://r.navi.com/ub1AAH',
  'Daily cashback with Navi UPI', 'Safe and secure UPI payments with daily cashback: get up to ₹10 back when you pay with Navi UPI.', 'Get Navi', '*T&C apply'),
 ('shriram-one', 'Shriram One', 'One app', 'payments, rewards, finances',
  ['Easy digital payments', 'Rewards', 'Referral code ba6iAd'],
  ('#1c1917', '#0369a1', '#facc15'), 'https://shrm.co.in/ba6iAd',
  'Join Shriram One', 'Easy digital payments, rewards and your finances in one place. Use referral code ba6iAd while registering.', 'Download Shriram One', 'Referral code ba6iAd'),
 ('kreditbee-upi', 'KreditBee UPI', '₹75 cashback', 'scratch card on UPI*',
  ['Every UPI payment can surprise', 'Scratch your reward card', 'Use my referral link'],
  ('#3b0764', '#a21caf', '#fcd34d'), 'https://www.kreditbee.in/dl?kb=referrer&id=KBFS9K6V&share_action=upi_share_reward',
  'Reward cards on KreditBee UPI', 'Every UPI payment on KreditBee can unlock a reward card: I scratched mine and got ₹75 cashback.', 'Try KreditBee', '*Rewards vary. T&C apply'),
 ('kreditbee-loan', 'KreditBee', 'Quick loan', 'when you need it',
  ['Referral code KBFS9K6V', 'Benefits worth ₹75*', 'Apply in the app'],
  ('#2e1065', '#9333ea', '#fde047'), 'https://www.kreditbee.in/dl?kb=referrer&id=KBFS9K6V',
  'Need a quick loan? Try KreditBee', 'Use my referral link or code KBFS9K6V to get benefits of ₹75. Borrow only what you can repay.', 'Try KreditBee', 'Loans subject to approval; check rates and fees'),
]

HTML = '''<!doctype html><html><head><meta charset="utf-8"><style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&display=block');
*{margin:0;box-sizing:border-box}html,body{width:800px;height:450px;overflow:hidden}
body{font-family:'Plus Jakarta Sans','Segoe UI',sans-serif;color:#fff;background:linear-gradient(130deg,%(a)s 0%%,%(b)s 100%%);position:relative}
.glow{position:absolute;right:-120px;top:-120px;width:420px;height:420px;border-radius:50%%;background:radial-gradient(circle,%(c)s55 0%%,transparent 65%%)}
.l{position:absolute;left:44px;top:40px;width:420px}
.tag{display:inline-block;font-weight:700;font-size:17px;padding:7px 16px;border-radius:999px;background:#ffffff22;border:1.5px solid #ffffff55}
.big{margin-top:26px;font-weight:800;font-size:62px;line-height:1.02;color:%(c)s;letter-spacing:-1px}
.sub{margin-top:8px;font-size:25px;font-weight:700}
.r{position:absolute;right:40px;top:62px;width:300px;background:#ffffffee;border-radius:22px;padding:22px 22px 18px;color:#0f172a;box-shadow:0 18px 40px #0005}
.r li{list-style:none;display:flex;gap:12px;align-items:center;font-weight:700;font-size:17px;line-height:1.25;padding:10px 0;border-bottom:1px solid #e2e8f0}
.r li:last-child{border:0}.ck{flex:none;width:26px;height:26px;border-radius:50%%;background:%(b)s;color:#fff;display:grid;place-items:center;font-size:15px}
.btn{margin-top:12px;text-align:center;font-weight:800;font-size:18px;padding:11px;border-radius:999px;background:%(c)s;color:#0f172a}
.f{position:absolute;left:44px;bottom:26px;font-size:14px;opacity:.85}
</style></head><body><div class="glow"></div><div class="l"><span class="tag">%(brand)s</span>
<div class="big">%(big)s</div><div class="sub">%(sub)s</div></div>
<ul class="r">%(pts)s<div class="btn">%(cta)s</div></ul><div class="f">%(small)s</div></body></html>'''

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;')

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix='promo-'))
    items = []
    for (cid, brand, big, sub, pts, col, href, title, line, cta, small) in C:
        h = HTML % dict(a=col[0], b=col[1], c=col[2], brand=esc(brand), big=esc(big), sub=esc(sub), cta=esc(cta), small=esc(small),
                        pts=''.join('<li><span class="ck">✓</span>%s</li>' % esc(p) for p in pts))
        f = tmp / (cid + '.html'); f.write_text(h, encoding='utf-8')
        png = tmp / (cid + '.png')
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                        '--window-size=800,450', '--virtual-time-budget=4000', '--screenshot=' + str(png), f.as_uri()],
                       check=True, capture_output=True, timeout=90)
        from PIL import Image
        Image.open(png).convert('RGB').crop((0, 0, 800, 450)).save(OUT / (cid + '.jpg'), 'JPEG', quality=86, optimize=True, progressive=True)
        items.append({'href': href, 'imgs': ['https://share.groupchaton.com/promo/%s.jpg' % cid], 'title': title, 'line': line,
                      'cta': cta, 'small': small, 'india': True})
        print('made', cid)
    (tmp / 'items.json').write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding='utf-8')
    print('items:', tmp / 'items.json')

if __name__ == '__main__':
    main()
