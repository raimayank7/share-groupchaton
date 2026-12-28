# Sponsor card pictures, version 2 (28 Dec 2026, owner: "undetailed and not even mention of brand"): the brand name is the
# headline in the brand's own colours; card offers show a drawn credit card, account / UPI / loan offers a phone screen;
# five points from the owner's own text. Drawn as HTML, taken with headless Chrome at 2x, saved as static/promo/<id>-v2.jpg.
# No logo files: brand names are written as text. Run: python -X utf8 scripts/promo_cards_v2.py
import json, subprocess, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'static' / 'promo'
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

# id: brand, headline offer, sub, points(5), kind(card|phone), colours (bg1, bg2, accent, card1, card2), screen dict, terms
D = {
 'banksathi-join': dict(brand='BankSathi', head='Earn from home', sub='sharing bank offers you trust',
   pts=['Credit cards from top banks', 'Zero balance bank accounts', 'Personal loans & more', 'Share with people you know', 'Join with my referral link'],
   kind='phone', col=('#081a3d', '#1d4ed8', '#ff9f1c', '#1d4ed8', '#ff9f1c'),
   scr=dict(top='My earnings', big='Refer & earn', rows=[('Credit card', 'Share'), ('Savings account', 'Share'), ('Personal loan', 'Share')], btn='Start earning'),
   terms='Earnings as per BankSathi terms'),
 'zero-balance-account': dict(brand='Airtel Payments Bank', head='Zero Balance Account', sub='safe account for daily payments',
   pts=['Lifetime zero balance account', 'Earn 7% interest on savings*', '₹15,000+ discounts on 70+ brands', '₹100 cashback on Myntra*', '₹150 off on your next Swiggy order*'],
   kind='phone', col=('#2a0508', '#c8102e', '#ffd166', '#c8102e', '#ef4444'),
   scr=dict(top='Savings account', big='₹0 minimum', rows=[('Interest', '7% p.a.*'), ('Debit card offers', '70+ brands'), ('UPI payments', 'Free')], btn='Open now'),
   terms='*T&C apply'),
 'kotak-811': dict(brand='Kotak 811', head='Zero Balance Account', sub='unlimited banking',
   pts=['Zero balance savings account', 'Up to ₹6,000 cashback*', 'Premium Platinum debit card', 'Earn 7% interest on savings*', 'Bank smart, earn more'],
   kind='phone', col=('#00204a', '#003874', '#ed1c24', '#003874', '#ed1c24'),
   scr=dict(top='Kotak 811', big='Up to ₹6,000', sub2='cashback on transactions*', rows=[('Balance needed', '₹0'), ('Interest', '7% p.a.*'), ('Debit card', 'Platinum')], btn='Open now'),
   terms='*T&C apply'),
 'sbi-card': dict(brand='SBI Card', head='Get your SBI Credit Card', sub='smarter spending, every day',
   pts=['Easy & secure payments', 'Reward points on every spend', 'Dining, travel & lifestyle offers', 'Cashback & exclusive discounts', 'Apply online in minutes'],
   kind='card', col=('#0b1f5c', '#22409a', '#7dd3fc', '#1e3a8a', '#38bdf8'), terms='Subject to bank approval. T&C apply'),
 'hdfc-card': dict(brand='HDFC Bank', head='Reward-packed Credit Card', sub='choose the card that fits you',
   pts=['Free 1-year Amazon Prime & more*', 'Airport lounge access', 'Exciting gift voucher', 'Discounts on grocery, movies, shopping', 'Cashback on every purchase'],
   kind='card', col=('#00264d', '#004c8f', '#ed232a', '#004c8f', '#ed232a'), terms='Subject to bank approval. T&C apply'),
 'lifetime-free-card': dict(brand='Axis Bank', head='NEO Credit Card', sub='lifetime free: no joining or annual fee',
   pts=['40% off on Zomato*', '10% off BookMyShow, Blinkit & Myntra', 'Min. 15% off at partner restaurants', 'EMI on spends above ₹2,500', 'Up to ₹300 back on first utility bill'],
   kind='card', col=('#2b0617', '#97144d', '#fbbf24', '#7a0f3e', '#c2185b'), terms='Subject to bank approval. T&C apply'),
 'idfc-card': dict(brand='IDFC FIRST Bank', head='Lifetime Free Credit Card', sub='no fees, real rewards',
   pts=['Welcome gift voucher worth ₹500', 'Up to 75% off on movie tickets', 'Flat 25% off on restaurant bills', 'Cashback on EMI transactions', 'Complimentary airport lounge access'],
   kind='card', col=('#3b0a10', '#9c1d26', '#fbbf24', '#7f1d1d', '#e11d48'), terms='Subject to bank approval. T&C apply'),
 'kiwi-rupay': dict(brand='Kiwi', head='UPI RuPay Credit Card', sub='the most rewarding UPI payments',
   pts=['Lifetime free, unlimited cashback', '2% on all scan & pay', '0.5% on all online payments', 'Airport lounge access', '5% on ₹1.5 lakh yearly spends*'],
   kind='card', col=('#04130c', '#065f46', '#a3e635', '#022c22', '#10b981'), terms='Subject to approval. T&C apply'),
 'jio-payments-bank': dict(brand='Jio Payments Bank', head='Smart banking', sub='simple for you',
   pts=['Easy account opening', 'Safe & secure banking', 'Fast UPI payments', 'Digital savings', 'Open from your phone'],
   kind='phone', col=('#071a66', '#0f3cc9', '#38bdf8', '#0f3cc9', '#38bdf8'),
   scr=dict(top='Jio Payments Bank', big='Account ready', rows=[('Account opening', 'Easy'), ('UPI payments', 'Fast'), ('Savings', 'Digital')], btn='Open account'),
   terms='T&C apply'),
 'equitas': dict(brand='Equitas Small Finance Bank', head='7%* interest p.a.', sub='watch your savings sparkle',
   pts=['7%* interest per year', 'Zero maintenance charges', 'Reward points on your debit card', 'Open on the Equitas 2.0 app', 'Just a few taps'],
   kind='phone', col=('#1f1147', '#3b2a8f', '#f59e0b', '#3b2a8f', '#f59e0b'),
   scr=dict(top='Equitas 2.0', big='7% p.a.*', sub2='on your savings', rows=[('Maintenance charges', '₹0'), ('Debit card', 'Rewards'), ('Account opening', 'In the app')], btn='Open account'),
   terms='*T&C apply'),
 'dbs-digibank': dict(brand='DBS digibank', head='Savings Account', sub='smart banking at your fingertips',
   pts=['Up to 5.5% p.a. on savings*', '₹300 welcome cashback', 'Free UPI, IMPS, NEFT & RTGS 24x7', 'Mutual funds with no fees', 'Quick loans & health insurance'],
   kind='phone', col=('#1a0505', '#b91c1c', '#fecaca', '#111827', '#ef4444'),
   scr=dict(top='digibank', big='Up to 5.5%*', sub2='a year on savings', rows=[('Welcome cashback', '₹300'), ('Fund transfers', 'Free'), ('Mutual funds', 'No fees')], btn='Open now'),
   terms='*T&C apply'),
 'supermoney-pay3': dict(brand='super.money', head='Flat ₹50 OFF', sub='on your first Pay in 3 order',
   pts=['Shop what you love', 'Pay in 3 parts, not all upfront', 'Flat ₹50 off on your first order', 'Download the app', 'Use my referral link'],
   kind='phone', col=('#160b3d', '#4f2bd9', '#ffd43b', '#4f2bd9', '#ffd43b'),
   scr=dict(top='Pay in 3', big='₹50 OFF', sub2='first order', rows=[('Today', '1 of 3'), ('Next month', '2 of 3'), ('Month after', '3 of 3')], btn='Shop now'),
   terms='T&C apply'),
 'supermoney-upi': dict(brand='super.money', head='Up to 5% cashback', sub='every time you pay by UPI',
   pts=['Up to 5% cashback every time*', 'Up to ₹100 on your first payment', 'Super smooth UPI payments', 'Money back on payments you make anyway', 'Use my referral link'],
   kind='phone', col=('#160b3d', '#5b21b6', '#a3e635', '#5b21b6', '#a3e635'),
   scr=dict(top='Payment successful', big='₹500 paid', sub2='to Kirana Store', rows=[('Cashback', '+ ₹25*'), ('First payment', 'up to ₹100'), ('Method', 'UPI')], btn='Pay again'),
   terms='*T&C apply. Example amounts'),
 'navi-upi': dict(brand='Navi UPI', head='Daily cashback', sub='on safe & secure UPI payments',
   pts=['Safe & secure UPI payments', 'Daily cashback on payments', 'Up to ₹10 cashback per payment*', 'Simple, fast app', 'Use my referral link'],
   kind='phone', col=('#03221c', '#0b7a5e', '#fde047', '#0b7a5e', '#34d399'),
   scr=dict(top='Payment successful', big='₹250 paid', sub2='to Milk Dairy', rows=[('Cashback', '+ ₹10*'), ('Rewards', 'Daily'), ('Method', 'UPI')], btn='Pay again'),
   terms='*T&C apply. Example amounts'),
 'shriram-one': dict(brand='Shriram One', head='One app', sub='payments, rewards & finances',
   pts=['Easy digital payments', 'Rewards on the go', 'Manage your finances in one place', 'Use referral code ba6iAd', 'Download from my link'],
   kind='phone', col=('#071633', '#1e40af', '#fbbf24', '#1e40af', '#fbbf24'),
   scr=dict(top='Shriram One', big='Code ba6iAd', sub2='enter while registering', rows=[('Payments', 'Digital'), ('Rewards', 'Yes'), ('Finances', 'One place')], btn='Download'),
   terms='Referral code ba6iAd'),
 'kreditbee-upi': dict(brand='KreditBee', head='₹75 cashback', sub='scratch cards on UPI payments',
   pts=['Every UPI payment can unlock a surprise', 'Scratch your reward card', 'I got ₹75 cashback*', 'Pay with KreditBee UPI', 'Use my referral link'],
   kind='phone', col=('#0a1633', '#1d4ed8', '#fb923c', '#1d4ed8', '#fb923c'),
   scr=dict(top='Reward unlocked', big='₹75', sub2='cashback on scratch card*', rows=[('Payment', 'UPI'), ('Reward card', 'Scratched'), ('Next payment', 'New card')], btn='Pay & win'),
   terms='*Rewards vary. T&C apply'),
 'kreditbee-loan': dict(brand='KreditBee', head='Quick personal loan', sub='when you need it',
   pts=['Apply in the app', 'Use code KBFS9K6V', 'Benefits worth ₹75*', 'Check rates and fees first', 'Borrow only what you can repay'],
   kind='phone', col=('#0a1633', '#1e3a8a', '#fb923c', '#1e3a8a', '#fb923c'),
   scr=dict(top='Personal loan', big='Apply now', sub2='referral code KBFS9K6V', rows=[('Benefit', '₹75*'), ('Application', 'In the app'), ('Approval', 'As per checks')], btn='Check offer'),
   terms='Loans subject to approval; check rates and fees'),
}

CSS = '''@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Space+Mono:wght@700&display=block');
*{margin:0;box-sizing:border-box}html,body{width:800px;height:450px;overflow:hidden;background:BG1}
body{font-family:'Plus Jakarta Sans','Segoe UI',sans-serif;color:#fff;background:radial-gradient(120% 140% at 0% 0%,BG2 0%,BG1 60%) BG1;position:relative}
.k-card .l{width:372px}.k-card .head{font-size:34px}.long .head{font-size:34px}
.pat{position:absolute;inset:0;background-image:radial-gradient(#ffffff14 1.2px,transparent 1.2px);background-size:22px 22px}
.glow{position:absolute;right:-80px;top:-60px;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,AC33 0%,transparent 62%)}
.l{position:absolute;left:40px;top:34px;width:430px}
.brand{font-weight:800;font-size:34px;letter-spacing:-.5px;line-height:1.05}
.brand span{display:inline-block;width:12px;height:12px;border-radius:3px;background:AC;margin-right:10px;vertical-align:middle;position:relative;top:-4px}
.head{margin-top:14px;font-weight:800;font-size:40px;line-height:1.05;color:AC;letter-spacing:-.8px}
.sub{margin-top:6px;font-size:18px;font-weight:600;opacity:.92}
.pts{margin-top:16px;display:grid;gap:7px}
.pts div{display:flex;gap:10px;align-items:center;font-size:15px;font-weight:600}
.pts i{flex:none;width:20px;height:20px;border-radius:50%;background:AC;color:BG1;display:grid;place-items:center;font-style:normal;font-size:12px;font-weight:800}
.terms{position:absolute;left:40px;bottom:16px;font-size:11.5px;opacity:.75}
.cta{position:absolute;right:40px;bottom:20px;font-weight:800;font-size:15px;padding:9px 22px;border-radius:999px;background:AC;color:BG1;box-shadow:0 6px 18px #0006}
/* credit card */
.cc{position:absolute;right:46px;top:70px;width:290px;height:182px;border-radius:18px;padding:18px 20px;background:linear-gradient(135deg,C1 0%,C2 130%);
 box-shadow:0 22px 50px #000a, inset 0 0 0 1px #ffffff33;transform:rotate(-7deg)}
.cc2{position:absolute;right:76px;top:110px;width:290px;height:182px;border-radius:18px;background:linear-gradient(135deg,C2,C1);opacity:.55;transform:rotate(5deg);box-shadow:0 18px 40px #0008}
.cc .b{font-weight:800;font-size:17px}.cc .chip{margin-top:22px;width:44px;height:33px;border-radius:7px;background:linear-gradient(135deg,#fde68a,#ca8a04);box-shadow:inset 0 0 0 1px #0003}
.cc .num{margin-top:14px;font-family:'Space Mono',monospace;font-size:17px;letter-spacing:2px;opacity:.95}
.cc .nm{position:absolute;left:20px;bottom:16px;font-size:11px;letter-spacing:1px;opacity:.85}.cc .wv{position:absolute;right:20px;top:20px;font-size:20px;opacity:.9}
.cc .tier{position:absolute;right:20px;bottom:14px;font-weight:800;font-style:italic;font-size:15px;opacity:.95}
/* phone */
.ph{position:absolute;right:58px;top:26px;width:212px;height:398px;border-radius:30px;background:#0b0b0f;padding:9px;box-shadow:0 22px 50px #000b, inset 0 0 0 2px #ffffff22}
.sc{width:100%;height:100%;border-radius:23px;background:#f8fafc;color:#0f172a;overflow:hidden;position:relative}
.nb{height:96px;background:linear-gradient(135deg,C1,C2);color:#fff;padding:28px 14px 0;font-weight:800;font-size:14px}
.nb small{display:flex;align-items:center;font-weight:600;font-size:10.5px;opacity:.95;margin-top:4px}
.bal{margin:-16px 12px 0;background:#fff;border-radius:14px;padding:12px;box-shadow:0 6px 18px #0002;text-align:center}
.bal b{display:block;font-size:24px;font-weight:800;color:C1}.bal span{font-size:10.5px;color:#475569}
.rw{display:flex;justify-content:space-between;margin:9px 14px 0;padding:9px 0 0;border-top:1px solid #e2e8f0;font-size:11.5px}
.rw b{color:#0f172a}.rw span{color:#64748b}
.pb{position:absolute;left:14px;right:14px;bottom:16px;text-align:center;font-weight:800;font-size:13px;padding:10px;border-radius:12px;background:C1;color:#fff}
.lt{display:inline-grid;place-items:center;width:54px;height:54px;border-radius:14px;background:#fff;margin-right:14px;vertical-align:middle;box-shadow:0 6px 16px #0005}
.lt img{max-width:40px;max-height:40px}.lt.wide{width:auto;padding:0 14px}.lt.wide img{width:140px;height:37px;max-width:none;max-height:none}.brand{display:flex;align-items:center}
.cl{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:8px;background:#fff;margin-right:8px;vertical-align:middle}.cl img{max-width:22px;max-height:22px}
.cc .b{display:flex;align-items:center}.cc .net{position:absolute;right:18px;bottom:12px;height:26px;background:#fff;border-radius:5px;padding:3px 6px}
.pl{height:14px;width:14px;background:#fff;border-radius:3px;padding:1px;margin-right:4px;vertical-align:middle}
.notch{position:absolute;left:50%;top:7px;width:60px;height:14px;margin-left:-30px;border-radius:10px;background:#0b0b0f}
'''

# real logos (files from the NSBudget app's logo set: jothachil/FinAssets MIT + Simple Icons CC0); missing ones = text only
LOGOS = Path(r'C:\ClaudeAi-git\nsbudget-auditfix\public\app\logos')
LOGO = {'hdfc-card': 'bank-hdfc', 'idfc-card': 'bank-idfb', 'kotak-811': 'bank-kkbk', 'sbi-card': 'bank-sbin',
        'zero-balance-account': 'bank-airp', 'lifetime-free-card': 'bank-utib',
        'dbs-digibank': '@dbs-digibank.svg', 'equitas': '@equitas-small-finance-bank.svg', 'jio-payments-bank': '@jio-payments-bank.svg',
        'kiwi-rupay': '@kiwi.svg', 'shriram-one': '@shriram-one.svg', 'banksathi-join': '@banksathi.png',
        'kreditbee-upi': '@kreditbee-wide.svg', 'kreditbee-loan': '@kreditbee-wide.svg',
        'supermoney-pay3': 'app-super-money', 'supermoney-upi': 'app-super-money', 'navi-upi': 'app-navi'}
CARDNET = {'kiwi-rupay': 'card-rupay'}
import base64
MINE = Path(__file__).resolve().parent / 'promo-logos'   # downloaded 28 Dec 2026, see promo-logos/SOURCES.txt
WIDE = {'kreditbee-upi', 'kreditbee-loan'}
def uri(name):
    f = MINE / name[1:] if name.startswith('@') else LOGOS / (name + '.svg')
    if not f.exists(): raise SystemExit('logo missing: %s' % f)
    mt = 'image/png' if f.suffix == '.png' else 'image/svg+xml'
    return 'data:%s;base64,%s' % (mt, base64.b64encode(f.read_bytes()).decode())

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;')

def page(x, cid=''):
    bg1, bg2, ac, c1, c2 = x['col']
    css = CSS.replace('BG1', bg1).replace('BG2', bg2).replace('AC', ac).replace('C1', c1).replace('C2', c2)
    pts = ''.join('<div><i>✓</i>%s</div>' % esc(p) for p in x['pts'])
    lg = uri(LOGO[cid]) if cid in LOGO else ''
    tile = ('<b class="lt%s"><img src="%s"></b>' % (' wide' if cid in WIDE else '', lg)) if lg else '<span></span>'
    if cid in WIDE: lg_small = ''
    else: lg_small = lg
    net = uri(CARDNET[cid]) if cid in CARDNET else ''
    if x['kind'] == 'card':
        tier = 'Platinum' if 'Kiwi' not in x['brand'] else 'RuPay'
        bl = ('<span class="cl"><img src="%s"></span>%s' % (lg_small, esc(x['brand']))) if lg_small else esc(x['brand'])
        tr = ('<img class="net" src="%s">' % net) if net else '<div class="tier">%s</div>' % tier
        art = ('<div class="cc2"></div><div class="cc"><div class="b">%s</div><div class="wv">))))</div><div class="chip"></div>'
               '<div class="num">4321 •••• •••• 2026</div><div class="nm">YOUR NAME</div>%s</div>') % (bl, tr)
    else:
        s = x['scr']
        rows = ''.join('<div class="rw"><span>%s</span><b>%s</b></div>' % (esc(a), esc(b)) for a, b in s['rows'])
        art = ('<div class="ph"><div class="sc"><div class="notch"></div><div class="nb">%s<small>%s</small></div><div class="bal"><b>%s</b><span>%s</span></div>%s'
               '<div class="pb">%s</div></div></div>') % (esc(s['top']), (('<img class="pl" src="%s">' % lg_small) if lg_small else '') + esc(x['brand']), esc(s['big']), esc(s.get('sub2', x['sub'])), rows, esc(s['btn']))
    cls = 'k-' + x['kind'] + (' long' if len(x['head']) > 18 else '')
    return ('<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body class="' + cls + '"><div class="pat"></div><div class="glow"></div>'
            '<div class="l"><div class="brand">' + tile + ('' if cid in WIDE else '%s') + '</div><div class="head">%s</div><div class="sub">%s</div><div class="pts">%s</div></div>%s'
            '<div class="terms">%s</div></body></html>') % ((css,) + (() if cid in WIDE else (esc(x['brand']),)) + (esc(x['head']), esc(x['sub']), pts, art, esc(x['terms'])))

def main():
    tmp = Path(tempfile.mkdtemp(prefix='promo2-'))
    for cid, x in D.items():
        f = tmp / (cid + '.html'); f.write_text(page(x, cid), encoding='utf-8'); png = tmp / (cid + '.png')
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2', '--window-size=800,450',
                        '--virtual-time-budget=5000', '--screenshot=' + str(png), f.as_uri()], check=True, capture_output=True, timeout=90)
        Image.open(png).convert('RGB').crop((0, 0, 1600, 900)).save(OUT / (cid + '-v4.jpg'), 'JPEG', quality=84, optimize=True, progressive=True)
        print('made', cid)

if __name__ == '__main__':
    main()
