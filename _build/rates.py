"""Savings, time deposit, bond and MP2 rates for /tools/savings-rates/.

Every rate must come from the linked page. Recheck them all monthly, then update CHECKED.
Remove a row if its rate can't be confirmed.
"""

CHECKED = "2026-12-26"
CHECKED_LABEL = "December 26, 2026"
TAX = 0.20

# bands: (from this balance, % per year before tax), lowest first. A balance below the first band earns nothing.
# marginal: each band's rate applies only to the part of the balance inside it, not to the whole balance.
# max: the most you can place. tax_free: no 20% final tax.
# (id, tab label, heading, note, rows)
RATE_GROUPS = [
    ("digital", "Digital", "Digital bank savings",
     "Withdraw anytime. These are the regular rates, without promos or missions.", [
        {"id": "uno", "name": "UNO Bank #UNOready", "bands": [(0, 3.0), (5000, 3.5), (5000000, 1.0)],
         "note": "3.5% on balances from ₱5,000 to below ₱5 million. 3% below that, 1% from ₱5 million.",
         "url": "https://www.uno.bank/savings-account/"},
        {"id": "maribank", "name": "MariBank savings", "bands": [(0, 3.25), (1000000, 3.75)], "marginal": True,
         "note": "3.25% on the first ₱1 million, 3.75% on the part above it.",
         "url": "https://www.maribank.ph/fees-rates"},
        {"id": "tonik", "name": "Tonik Solo Stash", "bands": [(0, 3.25)],
         "note": "The main Tonik Account earns only 0.1%, so move savings into a Stash.",
         "url": "https://tonikbank.com/deposit-interest-rates"},
        {"id": "maya", "name": "Maya Savings", "bands": [(0, 3.0)],
         "note": "Base rate. The advertised \"up to 15%\" needs monthly spending or other conditions.",
         "url": "https://www.mayabank.ph/highinterestsavings/"},
        {"id": "gotyme", "name": "GoTyme GoalSave", "bands": [(0, 3.0)],
         "note": "Up to 5 GoalSaves, with no missions or minimum balance.",
         "url": "https://www.gotyme.com.ph/save-and-invest"},
        {"id": "cimb", "name": "CIMB UpSave and GSave", "bands": [(0, 2.3)],
         "note": "Base rate. Promos can add to it.",
         "url": "https://www.cimbbank.com.ph/en/promotions/promotions/earn-more-promo.html"},
    ]),
    ("traditional", "Traditional", "Traditional bank savings",
     "Withdraw anytime, with branches and more ATMs. Falling below the required balance can mean a fee.", [
        {"id": "bdo", "name": "BDO Passbook Savings", "bands": [(10000, 0.0625)],
         "note": "Needs ₱10,000 to earn interest.",
         "url": "https://www.bdo.com.ph/personal/accounts/savings/peso-savings/passbook-savings"},
        {"id": "bpi", "name": "BPI Regular Savings", "bands": [(5000, 0.0625)],
         "note": "Needs ₱5,000 to earn interest.",
         "url": "https://www.bpi.com.ph/personal/bank/savings-accounts/regular-savings"},
        {"id": "metrobank", "name": "Metrobank eSavings", "bands": [(10000, 0.0625)],
         "note": "Needs ₱10,000 to earn interest. No maintaining balance.",
         "url": "https://www.metrobank.com.ph/articles/deposit-rates-and-fees"},
        {"id": "landbank", "name": "Landbank savings with ATM", "bands": [(2000, 0.05)],
         "note": "Needs ₱2,000 to earn interest. Rate sheet as of August 1, 2026.",
         "url": "https://www.landbank.com/storage/uploads/files/library/dai-a4-poster-fa080426/dai-a4-poster-fa080426-2026-08-04-45aadac2.pdf"},
    ]),
    ("time-deposits", "Time deposit", "Time deposits",
     "Your money is locked for the term. Withdrawing early means a fee or lower interest.", [
        {"id": "mayaTd", "name": "Maya Time Deposit Plus", "term": "12 months", "bands": [(0, 5.75)], "max": 5000000,
         "note": "Only after you reach the target amount you set. Until then it earns 3.5%. 3 months: 5.5%, 6 months: 6%. Up to ₱1 million in each of 5 accounts.",
         "url": "https://www.mayabank.ph/time-deposit-plus/"},
        {"id": "metrobankTd", "name": "Metrobank Online Time Deposit", "term": "6 to 12 months",
         "bands": [(10000, 4.25), (200000, 4.5), (1000000, 4.75), (10000000, 5.0)],
         "note": "For 180 to 364 days. Minimum ₱10,000. The rate depends on the amount. Rates effective May 15, 2026.",
         "url": "https://www.metrobank.com.ph/articles/online-time-deposit-up-to-5-percent-per-annum"},
        {"id": "tonikTd", "name": "Tonik Time Deposit", "term": "12 months", "bands": [(5000, 3.5)], "max": 500000,
         "note": "₱5,000 to ₱100,000 in each of 5 deposits. Adds 1% at payout if you keep a ₱10,000 average daily balance in your Tonik savings every month. 6 months: 4%.",
         "url": "https://tonikbank.com/deposit-interest-rates"},
        {"id": "landbankTd", "name": "Landbank GreenGrowth", "term": "1 year",
         "bands": [(50000, 2.0), (500000, 3.0), (5000000, 4.0)],
         "note": "Minimum ₱50,000. The rate depends on the amount. Rate sheet as of August 1, 2026.",
         "url": "https://www.landbank.com/storage/uploads/files/library/dai-a4-poster-fa080426/dai-a4-poster-fa080426-2026-08-04-45aadac2.pdf"},
        {"id": "bdoTd", "name": "BDO Peso Time Deposit", "term": "360 days", "bands": [(1000, 0.125), (100000, 0.25)], "max": 999999,
         "note": "Minimum ₱1,000. Shown for amounts below ₱1 million; ask BDO about larger placements.",
         "url": "https://www.bdo.com.ph/personal/accounts/time-deposit/peso-time-deposit"},
    ]),
    ("government", "Bonds, MP2", "Bonds and Pag-IBIG MP2",
     "Not bank deposits, so not PDIC-insured. They are backed by the government.", [
        {"id": "mp2", "name": "Pag-IBIG MP2", "term": "5 years", "bands": [(500, 7.12)], "tax_free": True,
         "note": "Dividend declared for 2025. It changes every year and isn't guaranteed. 5-year term, minimum ₱500, tax-free.",
         "url": "https://www.gmanetwork.com/news/topstories/nation/978147/pag-ibig-announces-record-64-34b-dividend-for-2025-regular-savings-earn-6-62-m-2-yields-7-12/story",
         "source": "GMA News"},
        {"id": "rtb", "name": "Retail Treasury Bond (RTB 32)", "term": "offer closed", "bands": [(5000, 6.875)],
         "note": "The offer closed in October 2026, so this is a guide for the next one. 2.5-year term, minimum ₱5,000.",
         "url": "https://context.ph/2026/09/29/treasury-sets-6-875-coupon-for-new-retail-bonds/", "source": "Context.ph"},
        {"id": "tbill", "name": "Treasury bill", "term": "364 days", "bands": [(0, 6.861)],
         "note": "Average rate at the December 14, 2026 auction. Each auction sets a new rate. Ask your bank about its minimum and fees.",
         "url": "https://bworldonline.com/banking-finance/2026/12/14/800917/t-bill-yields-drop-as-market-sees-small-bsp-hike/",
         "source": "BusinessWorld"},
    ]),
]
