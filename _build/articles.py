"""Money Tips articles. Bodies are HTML fragments; FAQ answers are plain text.

General information only. Keep figures conservative and point to official sources for anything
that changes (rates, limits, rules).
"""

TOPICS = [
    ("budgeting", "Budgeting", "Plan your sweldo so the money lasts until the next payday."),
    ("saving", "Saving", "Build your ipon, an emergency fund and a home for your savings."),
    ("debt", "Debt", "Get out of utang with a plan that fits your income."),
    ("investing", "Net worth and investing", "See your whole picture and take your first steps in investing."),
]

SOURCES = {
    "bsp": ("Bangko Sentral ng Pilipinas", "https://www.bsp.gov.ph"),
    "pdic": ("Philippine Deposit Insurance Corporation (PDIC)", "https://www.pdic.gov.ph"),
    "pagibig": ("Pag-IBIG Fund", "https://www.pagibigfund.gov.ph"),
    "dole": ("Department of Labor and Employment (DOLE)", "https://www.dole.gov.ph"),
    "bir": ("Bureau of Internal Revenue (BIR)", "https://www.bir.gov.ph"),
    "pse": ("Philippine Stock Exchange (PSE)", "https://www.pse.com.ph"),
    "sec": ("Securities and Exchange Commission (SEC)", "https://www.sec.gov.ph"),
}

ARTICLES = [
    # ---------------- Budgeting ----------------
    {
        "slug": "budget-15th-30th-payday",
        "updated": "2026-12-26",
        "topic": "budgeting",
        "old": "budget-kinsenas-katapusan.html",
        "title": "How to Budget a 15th and 30th Payday (Kinsenas at Katapusan)",
        "h1": "How to budget a 15th and 30th payday",
        "desc": "How to budget a semi-monthly salary in the Philippines: which bills go on the 15th, which on the 30th, and how much to save from each.",
        "summary": "Split your bills across both paydays, save first and stop running out before the next sweldo.",
        "sources": ["dole", "bir"],
        "tools": ["budget-calculator"],
        "cta": "Schedule your paydays and bills on the Schedules tab, set monthly limits per category in Plans, and see what's left before the next sweldo.",
        "body": """
<p>Many employers in the Philippines pay twice a month, on the 15th and the 30th: kinsenas at katapusan. Each payday is only half your monthly pay, but your bills don't arrive in equal halves. So the payday that covers rent feels short, and the other one feels like extra money.</p>
<p>Budget each payday on its own, covering only the bills due before the next one.</p>

<h2>1. Start from your take-home pay</h2>
<p>Use the amount that actually lands in your account, after SSS, PhilHealth, Pag-IBIG and withholding tax. If your payslip varies, use your lowest normal payday so the plan still works on a tight month.</p>

<h2>2. List every bill and its due date</h2>
<p>Write down everything you pay in a month and when it's due: rent, Meralco, water, internet, mobile load or postpaid, loan and credit card payments, tuition, padala to family and subscriptions.</p>

<h2>3. Assign each bill to a payday</h2>
<p>Bills due from the 15th to the 29th come out of the 15th payday. Bills due from the 30th to the 14th come out of the 30th payday. Try to balance the two halves. If rent eats most of one payday, put more of the smaller bills on the other.</p>
<div class="table-wrap"><table>
<thead><tr><th>15th payday</th><th>30th payday</th></tr></thead>
<tbody>
<tr><td>Meralco and water</td><td>Rent</td></tr>
<tr><td>Internet</td><td>Credit card</td></tr>
<tr><td>Padala to family</td><td>Loan payment</td></tr>
<tr><td>Savings transfer</td><td>Savings transfer</td></tr>
<tr><td>Food and transport for 2 weeks</td><td>Food and transport for 2 weeks</td></tr>
</tbody></table></div>

<h2>4. Pay yourself first</h2>
<p>Move your savings on payday, before you spend. Even a small fixed amount each payday adds up to 24 transfers a year. Put it in a separate account so it's not mixed with spending money. See <a href="/learn/how-to-start-saving/">how to start saving</a>.</p>

<h2>5. Give the rest a daily limit</h2>
<p>What is left after bills and savings is for food, transport and everything else until the next payday. Divide it by the days until then. That number is your daily limit, and it's easier to follow than a monthly total.</p>
<p>Paid weekly, or prefer to budget by the week? Use the same steps: cover the bills due before your next payday, save first, then divide what's left by 7.</p>

<h2>6. Plan for the 13th month and bonuses</h2>
<p>Your <a href="/learn/13th-month-pay/">13th month pay</a> arrives by December 24. Decide before it lands how much goes to savings or debt, and how much to Christmas spending.</p>

<h2>7. Review every payday</h2>
<p>Each payday, check last period: which categories went over, and which bills you forgot. Adjust the next plan. After two or three months the budget fits your real life.</p>
""",
        "faq": [
            ("Paano i-budget ang sweldo kung kinsenas at katapusan?", "Budget each payday separately. Assign every bill to the payday before it's due, move your savings first, then divide what's left by the days until the next payday to get a daily spending limit."),
            ("What if one payday has more bills than the other?", "Move smaller bills to the lighter payday, or set aside part of the lighter payday for the big bill that falls on the next one."),
            ("Should I budget from gross or net pay?", "From net pay, the amount that reaches your account after mandatory deductions and tax."),
            ("How do I budget ₱1,000 a week?", "Set aside any bill or savings that has to come out of it first, then divide what's left by 7. If the full ₱1,000 is for daily spending, that is about ₱142 a day."),
        ],
    },
    {
        "slug": "50-30-20-budget-rule",
        "topic": "budgeting",
        "title": "The 50/30/20 Budget Rule in Pesos (With Examples)",
        "h1": "The 50/30/20 budget rule in pesos",
        "desc": "How the 50/30/20 budget rule works in the Philippines, with peso examples for different salaries and how to adjust it when 50% isn't enough for needs.",
        "summary": "Split your take-home pay into needs, wants and savings, with peso examples and when to adjust the split.",
        "sources": ["bsp"],
        "tools": ["budget-calculator"],
        "cta": "Set a monthly limit for each category in Plans and EveryPeso shows how much of your needs, wants and savings you've used.",
        "body": """
<p>The 50/30/20 rule splits your take-home pay into three parts:</p>
<ul>
<li><strong>50% for needs:</strong> rent, utilities, food at home, transport, insurance, minimum loan payments and support for family.</li>
<li><strong>30% for wants:</strong> eating out, shopping, streaming, travel and hobbies.</li>
<li><strong>20% for savings and debt:</strong> your emergency fund, investments and anything above minimum payments on debt.</li>
</ul>

<h2>Peso examples</h2>
<div class="table-wrap"><table>
<thead><tr><th>Take-home pay</th><th>Needs (50%)</th><th>Wants (30%)</th><th>Savings (20%)</th></tr></thead>
<tbody>
<tr><td>₱20,000</td><td>₱10,000</td><td>₱6,000</td><td>₱4,000</td></tr>
<tr><td>₱30,000</td><td>₱15,000</td><td>₱9,000</td><td>₱6,000</td></tr>
<tr><td>₱50,000</td><td>₱25,000</td><td>₱15,000</td><td>₱10,000</td></tr>
</tbody></table></div>
<p>Use the <a href="/tools/budget-calculator/">budget calculator</a> to split your own pay.</p>

<h2>When 50% isn't enough for needs</h2>
<p>In Metro Manila, rent and transport alone can take more than half of an entry-level salary. If your needs are above 50%, change the split instead of giving up on the budget. A 60/20/20 or 70/10/20 split still works, as long as savings stay protected.</p>
<p>If even that is impossible, start with 5 or 10% savings and raise it each time your pay increases.</p>

<h2>Needs vs wants</h2>
<p>A phone plan is a need. The newest phone is a want. Groceries are a need. Food delivery three times a week is a want. When you're unsure, ask: would I still pay for this if my income dropped by half?</p>

<h2>Make it automatic</h2>
<ol>
<li>On payday, move the savings part to a separate account first.</li>
<li>Pay bills from the needs part.</li>
<li>Spend the wants part on whatever you like. When it runs out, wait for the next payday.</li>
</ol>
<p>If you're paid twice a month, split each payday the same way. See <a href="/learn/budget-15th-30th-payday/">how to budget a 15th and 30th payday</a>.</p>
""",
        "faq": [
            ("Is 50/30/20 realistic in the Philippines?", "It's a starting point. Many people need a bigger share for needs, especially with high rent or a long commute. Adjust the split, but keep some savings every payday."),
            ("Do loan payments count as needs?", "Minimum payments are needs. Extra payments to clear the debt faster come from the savings and debt part."),
            ("Saan ilalagay ang padala sa pamilya?", "If your family depends on it, treat regular padala as a need. Extra gifts belong in wants."),
        ],
    },
    {
        "slug": "family-budget",
        "topic": "budgeting",
        "title": "How to Budget for Your Family as a Breadwinner",
        "h1": "How to budget for your family as a breadwinner",
        "desc": "Budgeting tips for Filipino breadwinners: set a fixed padala, talk money with family, plan for emergencies and still save for yourself.",
        "summary": "Support your family without losing your own savings: a fixed padala, clear limits and a shared emergency plan.",
        "sources": ["pdic"],
        "tools": ["emergency-fund-calculator"],
        "cta": "Schedule your padala as a recurring expense and track it against your budget, so you see exactly how much goes to family each month.",
        "body": """
<p>Many Filipinos support parents, siblings or their own kids, sometimes all at once. Without a plan, the breadwinner often ends up with no savings of their own.</p>

<h2>1. Set a fixed padala</h2>
<p>Decide on an amount you can send every month and keep it predictable. A fixed amount lets your family plan their own budget, and lets you plan yours. Schedule it on payday like any other bill.</p>

<h2>2. Talk about money openly</h2>
<p>Share roughly what you earn, what your own bills are, and what you can afford to send. Many requests for extra money come from not knowing your limits.</p>

<h2>3. Separate needs from requests</h2>
<p>Tuition, medicine and utilities at home are needs. Gadgets, parties and lending to relatives are requests. Cover needs from your fixed padala, and handle requests case by case from your wants budget, not your savings.</p>

<h2>4. Build a family emergency fund</h2>
<p>Hospital bills are the most common reason breadwinners fall into debt. Keep an <a href="/learn/emergency-fund/">emergency fund</a> that covers your own essentials plus a buffer for family emergencies. Make sure parents have PhilHealth, and check whether health insurance or an HMO through work can cover dependents.</p>

<h2>5. Save for yourself too</h2>
<p>If you don't save now, you may need your family's support later. Keep a fixed savings transfer every payday, even a small one.</p>

<h2>6. Share the load</h2>
<p>If siblings work, agree on who covers what: one handles electricity, another tuition. Write it down so it's clear.</p>
""",
        "faq": [
            ("Magkano ang dapat ibigay sa pamilya?", "There's no fixed rule. Start with what you can send every month without skipping your own bills and savings, then adjust as your income changes."),
            ("How do I say no to extra requests?", "Point to your budget: you have a fixed amount for family each month. Offer what fits your wants budget instead of using your savings or borrowing."),
            ("Should I lend money to relatives?", "Only lend what you can afford to lose. If you need the money back to pay your own bills, don't lend it."),
        ],
    },
    {
        "slug": "where-does-my-salary-go",
        "topic": "budgeting",
        "title": "Where Does My Salary Go? How to Track Your Spending",
        "h1": "Where does my salary go?",
        "desc": "Saan napupunta ang sweldo? Track your spending for 30 days, find the small leaks and subscriptions, and build a budget from what you actually spend.",
        "summary": "Track 30 days of spending to find out where your sweldo really goes, then fix the biggest leaks.",
        "sources": ["bsp"],
        "tools": ["budget-calculator"],
        "cta": "Log each expense in seconds or scan the receipt, and EveryPeso's charts and Money Flow show where your money went.",
        "body": """
<p>If your salary is gone a few days after payday, the cause is usually many small expenses rather than one big one. A month of tracking shows which ones.</p>

<h2>1. Track everything for 30 days</h2>
<p>For one month, record every peso you spend: cash, GCash, cards and bank transfers. Include the small things like coffee, jeepney fare and load. Don't change your habits yet, or the numbers won't reflect a normal month.</p>

<h2>2. Group it into categories</h2>
<p>At the end of the month, total your spending by category: food at home, eating out, transport, bills, shopping, family, subscriptions and others.</p>

<h2>3. Look for the usual leaks</h2>
<ul>
<li><strong>Food delivery and coffee.</strong> ₱150 a day is about ₱4,500 a month.</li>
<li><strong>Subscriptions you forgot.</strong> Streaming, apps and cloud storage renew quietly.</li>
<li><strong>Online shopping.</strong> Sale days and free shipping make small buys add up.</li>
<li><strong>Convenience fees.</strong> Cash-in fees, transfer fees and late payment charges.</li>
</ul>

<h2>4. Fix the biggest one first</h2>
<p>Don't cut everything at once. Pick the category that surprised you most and set a limit for next month.</p>

<h2>5. Turn it into a budget</h2>
<p>Set next month's limits from what you actually spent. The <a href="/learn/50-30-20-budget-rule/">50/30/20 rule</a> is a good guide for how much should go to needs, wants and savings.</p>
""",
        "faq": [
            ("Saan napupunta ang sweldo ko?", "Usually into many small, regular expenses: food, transport, subscriptions and online shopping. Track every expense for 30 days to see your own pattern."),
            ("What's the easiest way to track expenses?", "Record each expense right after you pay, in an app or notebook. Scanning receipts and logging e-wallet payments the same day keeps it accurate."),
            ("How long should I track before budgeting?", "One full month covers most bills and habits. Two months gives a better average if your spending varies."),
        ],
    },
    # ---------------- Saving ----------------
    {
        "slug": "emergency-fund",
        "topic": "saving",
        "old": "emergency-fund-philippines.html",
        "title": "How to Build an Emergency Fund in the Philippines",
        "h1": "How to build an emergency fund",
        "desc": "How much emergency fund you need in the Philippines, where to keep it and how to build it from a regular salary, step by step.",
        "summary": "How much to save, where to keep it and how to build it from a regular salary.",
        "sources": ["pdic", "bsp"],
        "tools": ["emergency-fund-calculator"],
        "cta": "Create an Emergency Fund goal, link it to the savings account that holds it, and watch the progress update on its own.",
        "body": """
<p>An emergency fund is money set aside only for surprises: losing your job, a hospital bill, urgent home or phone repairs, or a family emergency. It keeps one bad month from turning into credit card debt or loans from friends.</p>

<h2>How much do you need?</h2>
<p>A common target is <strong>3 to 6 months of essential expenses</strong>. Essentials are what you must pay even in a crisis: rent, utilities, food, transport, loan payments and support for family.</p>
<ul>
<li><strong>Closer to 3 months:</strong> stable job, no dependents, another earner at home.</li>
<li><strong>Closer to 6 months or more:</strong> freelancer or commission-based income, breadwinner for your family, or a single income in the household.</li>
</ul>
<div class="callout"><p><strong>Example:</strong> essentials of ₱25,000 a month means a target of ₱75,000 (3 months) to ₱150,000 (6 months). Try the <a href="/tools/emergency-fund-calculator/">emergency fund calculator</a>.</p></div>

<h2>Where to keep it</h2>
<p>An emergency fund should be safe and quick to withdraw. It's not meant to earn the most. See <a href="/learn/where-to-keep-savings/">where to keep your savings</a> for the options.</p>
<ul>
<li><strong>A separate savings account,</strong> so you don't spend it by accident.</li>
<li><strong>Deposit insurance.</strong> Bank deposits are insured by PDIC up to a limit per depositor, per bank. Check the current limit at <a href="https://www.pdic.gov.ph">pdic.gov.ph</a>.</li>
<li><strong>Not locked up.</strong> Stocks, UITFs and long time deposits can lose value or charge you to withdraw early. Build those after your emergency fund.</li>
</ul>

<h2>How to build it</h2>
<ol>
<li><strong>Start with one month.</strong> One month of essentials is the first milestone.</li>
<li><strong>Save every payday.</strong> Transfer a fixed amount on the 15th and 30th, before spending.</li>
<li><strong>Add windfalls.</strong> Put part of your 13th month pay and bonuses straight into the fund.</li>
<li><strong>Cut one expense.</strong> Redirect one subscription or habit to the fund.</li>
<li><strong>Refill after you use it.</strong> Then rebuild it before saving for other goals.</li>
</ol>

<h2>What counts as an emergency?</h2>
<p>Ask: is it urgent, necessary and unexpected? A hospital bill is. A sale, a trip or a new phone because the old one is slow is not. Save for those with a separate goal.</p>
""",
        "faq": [
            ("Magkano ang dapat na emergency fund?", "A common target is 3 to 6 months of essential expenses. Breadwinners and freelancers should aim for the higher end."),
            ("Where should I keep my emergency fund?", "In a separate, PDIC-insured savings account you can withdraw from quickly. Avoid stocks and long time deposits for this money."),
            ("Should I pay off debt or build an emergency fund first?", "Build a starter fund of about one month of essentials first, so a surprise doesn't add new debt. Then focus on high-interest debt, then finish the fund."),
        ],
    },
    {
        "slug": "how-to-start-saving",
        "updated": "2026-12-28",
        "topic": "saving",
        "title": "Paano Mag-ipon: How to Start Saving Money From Your Salary",
        "h1": "How to start saving money (paano mag-ipon)",
        "desc": "Paano mag-ipon kahit maliit ang sweldo? How to start saving: pay yourself first, use a separate account, try an ipon challenge and save windfalls.",
        "summary": "How to start your ipon from a small salary and keep adding to it.",
        "sources": ["pdic"],
        "tools": ["emergency-fund-calculator"],
        "cta": "Create savings goals in Plans, link them to your accounts and see your ipon grow toward each target.",
        "body": """
<p>Saving works best when it happens on payday, before you spend anything. That holds on a small salary too.</p>

<h2>1. Pay yourself first</h2>
<p>On payday, move your savings out before you pay for anything else. If you wait to save what's left at the end of the month, there usually isn't anything left.</p>

<h2>2. Start small, then raise it</h2>
<p>Begin with an amount that doesn't hurt: ₱500 or 5% of each payday. Raise it every time you get a raise or finish paying a loan.</p>

<h2>3. Use a separate account</h2>
<p>Keep savings in a different bank or account from your spending money, ideally one without a debit card. See <a href="/learn/where-to-keep-savings/">where to keep your savings</a>.</p>

<h2>4. Give every peso a goal</h2>
<p>Name each target with an amount, such as "Emergency fund: ₱60,000" or "Japan trip: ₱80,000 by October". A named target is easier to measure. Start with an <a href="/learn/emergency-fund/">emergency fund</a>, then add goals for big plans.</p>
<h3>Paano mag-ipon ng ₱100,000 in a year</h3>
<p>To reach ₱100,000 in 12 months, save about ₱8,334 a month, ₱4,167 every 15th and 30th, or ₱1,924 a week. If that is too much, give it two years: about ₱4,167 a month. These amounts do not count any interest.</p>

<h2>5. Try an ipon challenge</h2>
<ul>
<li><strong>52-week challenge:</strong> save ₱50 in week 1, ₱100 in week 2, and so on. You'll have ₱68,900 after a year.</li>
<li><strong>₱50 bill challenge:</strong> every ₱50 bill you receive goes into a jar.</li>
<li><strong>No-spend days:</strong> pick days each week where you spend nothing except fixed bills.</li>
</ul>

<h2>6. Save your windfalls</h2>
<p>Put at least half of every bonus, <a href="/learn/13th-month-pay/">13th month pay</a> or cash gift into savings before you plan how to spend the rest.</p>

<h2>7. Protect it</h2>
<p>Don't use savings for wants. If you have to, write down the amount and pay yourself back over the next paydays.</p>
""",
        "faq": [
            ("Paano mag-ipon kahit maliit ang sweldo?", "Start with a small fixed amount every payday, move it to a separate account first, and raise it whenever your income goes up."),
            ("How much should I save from my salary?", "Aim for 20% of take-home pay if you can. If not, start with 5 to 10% and increase it over time."),
            ("How much do you save in the 52-week challenge?", "Saving ₱50 more each week for 52 weeks adds up to ₱68,900."),
            ("How do I save ₱100,000 in a year?", "Save about ₱4,167 on each of your 24 paydays, or ₱8,334 a month. Move it to a separate account on payday, before you spend."),
        ],
    },
    {
        "slug": "13th-month-pay",
        "topic": "saving",
        "title": "13th Month Pay in the Philippines: How It Works and How to Use It",
        "h1": "13th month pay: how it works and how to use it",
        "desc": "Who gets 13th month pay in the Philippines, how it's computed, when it's paid, how it's taxed and how to split it.",
        "summary": "Who gets it, how it's computed, when it's paid and how to split it.",
        "sources": ["dole", "bir"],
        "tools": ["emergency-fund-calculator"],
        "cta": "Add your 13th month pay as a scheduled income and plan where it goes before December.",
        "body": """
<p>The 13th month pay is required by law for rank-and-file employees in the private sector. For many employees it's the largest single payment of the year.</p>

<h2>Who gets it</h2>
<p>Rank-and-file employees in the private sector who worked at least one month during the calendar year are entitled to it, regardless of how they're paid. Check DOLE's rules for your situation, especially if you're a new hire, resigned or work on commission.</p>

<h2>How it's computed</h2>
<p>The minimum is <strong>total basic salary earned during the year ÷ 12</strong>. Basic salary usually excludes overtime, night differential and most allowances.</p>
<div class="callout"><p><strong>Example:</strong> a basic salary of ₱25,000 a month for 12 months is ₱300,000 a year, so the 13th month pay is ₱25,000. If you worked 6 months, it's ₱150,000 ÷ 12 = ₱12,500.</p></div>

<h2>When it's paid</h2>
<p>It must be paid on or before December 24. Some employers split it, paying half in May or June and half in December.</p>

<h2>Is it taxed?</h2>
<p>The 13th month pay and other benefits are tax-exempt up to a ceiling. Under current BIR rules the ceiling is ₱90,000 combined. Anything above it is taxable. Check <a href="https://www.bir.gov.ph">bir.gov.ph</a> for the latest rules.</p>

<h2>How to split it</h2>
<ol>
<li><strong>Debt first:</strong> pay off or pay down high-interest debt like credit cards. See <a href="/learn/how-to-pay-off-debt/">how to pay off debt</a>.</li>
<li><strong>Emergency fund:</strong> top it up if it's below 3 months of essentials.</li>
<li><strong>Goals:</strong> put some toward a savings goal or investment.</li>
<li><strong>Enjoy part of it:</strong> set a fixed amount for gifts and Noche Buena, and stick to it.</li>
</ol>
<p>Decide the split before December, when holiday spending starts.</p>
""",
        "faq": [
            ("Paano kinukuwenta ang 13th month pay?", "Add up the basic salary you earned during the year and divide by 12. Overtime and most allowances aren't included."),
            ("When is the deadline for 13th month pay?", "On or before December 24 each year."),
            ("Is 13th month pay taxable?", "It's tax-exempt up to a ceiling, combined with other benefits. Under current BIR rules that ceiling is ₱90,000. Check the BIR for updates."),
        ],
    },
    {
        "slug": "where-to-keep-savings",
        "updated": "2026-12-26",
        "topic": "saving",
        "title": "Where to Keep Your Savings: Digital Banks vs Traditional Banks",
        "h1": "Where to keep your savings",
        "desc": "Digital banks vs traditional banks in the Philippines: interest, safety, PDIC insurance, access and fees, and where to keep your emergency fund and goals.",
        "summary": "Digital banks, traditional banks and time deposits compared: interest, safety and access.",
        "sources": ["bsp", "pdic"],
        "tools": ["savings-rates", "emergency-fund-calculator"],
        "cta": "Add every bank and digital bank account to EveryPeso and see all your savings, and the interest they earn, in one place.",
        "body": """
<p>Savings should be safe, quick to withdraw when you need them and earning some interest. The main options compare like this. For actual rates, see our <a href="/tools/savings-rates/">savings rates comparison</a>.</p>

<h2>Traditional banks</h2>
<ul>
<li><strong>Pros:</strong> branches, ATMs everywhere, easy for salary and bills.</li>
<li><strong>Cons:</strong> low interest on regular savings, maintaining balance requirements and fees if you fall below them.</li>
<li><strong>Good for:</strong> your payroll and spending account.</li>
</ul>

<h2>Digital banks</h2>
<ul>
<li><strong>Pros:</strong> usually higher interest on savings, often no maintaining balance, open from your phone.</li>
<li><strong>Cons:</strong> no branches, rates can change, and some higher rates come with conditions.</li>
<li><strong>Good for:</strong> your emergency fund and savings goals.</li>
</ul>
<p>Only use banks licensed by the Bangko Sentral ng Pilipinas. Check the BSP's list of supervised institutions at <a href="https://www.bsp.gov.ph">bsp.gov.ph</a>.</p>

<h2>Time deposits</h2>
<p>You lock money for a fixed term, such as 3, 6 or 12 months, for a higher rate. Withdrawing early usually means a penalty or lower interest. Good for money you won't need for a while, not for your emergency fund.</p>

<h2>Is my money safe?</h2>
<p>Deposits in PDIC member banks, traditional and digital, are insured up to a limit per depositor, per bank. Check the current limit at <a href="https://www.pdic.gov.ph">pdic.gov.ph</a>. If your savings are above the limit, spread them across banks.</p>
<p>E-wallet balances, UITFs, stocks and crypto are <strong>not</strong> PDIC deposits.</p>

<h2>Don't forget the tax</h2>
<p>Interest on peso bank deposits is subject to a 20% final withholding tax, deducted automatically. The rate a bank advertises is usually before this tax.</p>

<h2>One setup that works</h2>
<ol>
<li>A traditional bank for salary and bills.</li>
<li>A digital bank savings account for your <a href="/learn/emergency-fund/">emergency fund</a>.</li>
<li>Separate digital bank pockets or accounts for each savings goal.</li>
</ol>
""",
        "faq": [
            ("Safe ba ang digital banks?", "BSP-licensed digital banks that are PDIC members insure deposits up to the same limit as traditional banks. Check that the bank is licensed and a PDIC member."),
            ("Is the interest on savings taxed?", "Yes. Interest on peso bank deposits has a 20% final withholding tax, usually deducted before it reaches your account."),
            ("Are e-wallets covered by PDIC?", "No. E-wallet balances aren't bank deposits, so they're not PDIC-insured. Keep long-term savings in a bank."),
        ],
    },
    # ---------------- Debt ----------------
    {
        "slug": "how-to-pay-off-debt",
        "topic": "debt",
        "title": "Utang: How to Start Paying Off Debt",
        "h1": "How to start paying off debt",
        "desc": "Paano magbayad ng utang? How to list your debts, stop adding new ones, choose snowball or avalanche and pay them off one at a time.",
        "summary": "List your utang, stop adding new debt and pay it off one debt at a time.",
        "sources": ["bsp"],
        "tools": ["budget-calculator"],
        "cta": "Add each loan and credit card as an account in EveryPeso and watch your liabilities shrink and your net worth grow as you pay them down.",
        "body": """
<p>Paying off debt starts with a full list of what you owe. Then you pay it down one debt at a time.</p>

<h2>1. List every debt</h2>
<p>Write down every utang: credit cards, personal and salary loans, car or home loans, buy now, pay later installments, and money owed to family or friends. For each one, note:</p>
<ul>
<li>The total balance</li>
<li>The interest rate</li>
<li>The minimum monthly payment</li>
<li>The due date</li>
</ul>

<h2>2. Stop adding new debt</h2>
<p>Pause new installments and keep credit cards for emergencies only, or put them away. A <a href="/learn/emergency-fund/">starter emergency fund</a> of one month's essentials helps here, so a surprise bill doesn't go on the card.</p>

<h2>3. Pay every minimum, on time</h2>
<p>Late fees and penalty interest make debt grow faster. Schedule every minimum payment on payday.</p>

<h2>4. Put extra money on one debt</h2>
<p>Choose one debt to attack with every extra peso while paying minimums on the rest. There are two ways to choose. See <a href="/learn/debt-snowball-vs-avalanche/">debt snowball vs avalanche</a>.</p>

<h2>5. Find the extra money</h2>
<ul>
<li>Your 13th month pay and bonuses</li>
<li>Cutting one or two wants for a few months</li>
<li>Selling things you no longer use</li>
<li>Side income</li>
</ul>

<h2>6. Ask for better terms</h2>
<p>Call your bank. Many offer restructuring or lower-rate installment conversions for credit card balances, especially if you ask before you miss payments.</p>

<h2>7. Roll payments forward</h2>
<p>When one debt is paid off, add its payment to the next one. Each debt goes faster than the last.</p>
""",
        "faq": [
            ("Paano magsimulang magbayad ng utang?", "List every debt with its balance, interest rate and minimum payment. Pay all minimums on time, then put every extra peso on one debt at a time."),
            ("Should I save or pay debt first?", "Build a small emergency fund of about one month of essentials, then focus on high-interest debt like credit cards."),
            ("What if I can't pay the minimum?", "Call the lender before you miss a payment and ask about restructuring or a payment plan."),
        ],
    },
    {
        "slug": "debt-snowball-vs-avalanche",
        "topic": "debt",
        "title": "Debt Snowball vs Debt Avalanche: Which Should You Use?",
        "h1": "Debt snowball vs debt avalanche",
        "desc": "Debt snowball vs avalanche explained with a peso example: which pays off debt faster, which keeps you motivated, and how to choose.",
        "summary": "Two ways to choose which debt to pay first, with a peso example and how to choose.",
        "sources": ["bsp"],
        "tools": ["budget-calculator"],
        "cta": "Track each debt as an account in EveryPeso and see your total liabilities drop month by month.",
        "body": """
<p>Once you pay the minimum on every debt, you need to decide where the extra money goes. The two most popular methods are the snowball and the avalanche.</p>

<h2>Debt snowball: smallest balance first</h2>
<p>Put all extra money on the debt with the <strong>smallest balance</strong>. When it's gone, move to the next smallest.</p>
<ul>
<li><strong>Pros:</strong> quick wins keep you motivated.</li>
<li><strong>Cons:</strong> you may pay more interest overall.</li>
</ul>

<h2>Debt avalanche: highest interest first</h2>
<p>Put all extra money on the debt with the <strong>highest interest rate</strong>. When it's gone, move to the next highest.</p>
<ul>
<li><strong>Pros:</strong> you pay the least interest and usually finish sooner.</li>
<li><strong>Cons:</strong> the first payoff can take a long time if that debt is big.</li>
</ul>

<h2>A peso example</h2>
<div class="table-wrap"><table>
<thead><tr><th>Debt</th><th>Balance</th><th>Interest</th></tr></thead>
<tbody>
<tr><td>Buy now, pay later</td><td>₱8,000</td><td>Low</td></tr>
<tr><td>Salary loan</td><td>₱40,000</td><td>Medium</td></tr>
<tr><td>Credit card</td><td>₱60,000</td><td>Highest</td></tr>
</tbody></table></div>
<ul>
<li><strong>Snowball order:</strong> buy now, pay later → salary loan → credit card.</li>
<li><strong>Avalanche order:</strong> credit card → salary loan → buy now, pay later.</li>
</ul>

<h2>Which should you choose?</h2>
<ul>
<li><strong>Choose the avalanche</strong> if you're disciplined and want to pay the least interest, especially with credit card debt.</li>
<li><strong>Choose the snowball</strong> if you've struggled to stick with a plan and need early wins.</li>
</ul>
<p>Either method costs less than paying only the minimums. See <a href="/learn/credit-card-minimum-payment/">why minimum payments keep you in debt</a>.</p>
""",
        "faq": [
            ("Which is faster, snowball or avalanche?", "The avalanche usually pays off debt sooner and costs less interest. The snowball gives quicker wins, which helps some people stay on track."),
            ("Can I combine both methods?", "Yes. Some people clear one or two tiny debts first for motivation, then switch to highest interest first."),
            ("Do I still pay minimums on the other debts?", "Yes. Always pay every minimum on time, and put only the extra money on the target debt."),
        ],
    },
    {
        "slug": "credit-card-minimum-payment",
        "topic": "debt",
        "title": "Why Paying Only the Credit Card Minimum Keeps You in Debt",
        "h1": "Why paying only the minimum keeps you in debt",
        "desc": "How credit card interest and minimum payments work in the Philippines, why minimums barely reduce your balance, and how to get out faster.",
        "summary": "How credit card interest works, why minimums barely move your balance and how to get out faster.",
        "sources": ["bsp"],
        "tools": ["budget-calculator"],
        "cta": "Add your credit cards as accounts in EveryPeso, schedule each due date and watch the balance fall.",
        "body": """
<p>If you pay only the minimum amount due on your credit card, most of the payment goes to interest and the balance barely drops.</p>

<h2>How credit card interest works</h2>
<p>If you pay your full statement balance by the due date, you usually pay no interest. If you pay less, interest is charged on the unpaid balance, and often on new purchases too. Credit card interest is charged monthly. The Bangko Sentral ng Pilipinas sets a ceiling on credit card interest; check the current cap at <a href="https://www.bsp.gov.ph">bsp.gov.ph</a>.</p>

<h2>A peso example</h2>
<div class="callout"><p>A ₱50,000 balance at 3% interest a month costs about <strong>₱1,500 in interest every month</strong>. If you pay ₱2,000, only about ₱500 reduces what you owe. At that pace it takes years to clear, and you pay far more than ₱50,000 in total.</p></div>

<h2>How to get out faster</h2>
<ol>
<li><strong>Stop using the card</strong> until the balance is paid.</li>
<li><strong>Pay as much above the minimum as you can,</strong> every month, on time.</li>
<li><strong>Ask your bank about a balance conversion</strong> to a fixed installment at a lower rate.</li>
<li><strong>Use the avalanche method</strong> if you have several debts. See <a href="/learn/debt-snowball-vs-avalanche/">snowball vs avalanche</a>.</li>
<li><strong>Use your 13th month pay or bonus</strong> to pay a big part of it.</li>
</ol>

<h2>How to use a credit card without paying interest</h2>
<ul>
<li>Pay the full statement balance every month.</li>
<li>Only charge what you already have the cash for.</li>
<li>Set the due date as a reminder a few days early.</li>
</ul>
""",
        "faq": [
            ("Okay lang ba magbayad ng minimum lang?", "It keeps your account in good standing, but most of the payment goes to interest. Pay as much above the minimum as you can."),
            ("How do I avoid credit card interest?", "Pay the full statement balance by the due date every month."),
            ("What is a balance conversion?", "Many banks let you convert a credit card balance into fixed monthly installments, often at a lower rate. Ask your bank for the terms."),
        ],
    },
    # ---------------- Net worth and investing ----------------
    {
        "slug": "net-worth",
        "topic": "investing",
        "old": "how-to-compute-net-worth.html",
        "title": "How to Compute Your Net Worth (With a Peso Example)",
        "h1": "How to compute your net worth",
        "desc": "What net worth means, how to compute it from your assets and liabilities with a peso example, and why tracking it monthly beats tracking only savings.",
        "summary": "What counts as an asset or liability, a peso example, and why to track it every month.",
        "sources": ["pdic"],
        "tools": ["net-worth-calculator"],
        "cta": "Add your bank, e-wallet, investment and loan accounts once. EveryPeso computes your net worth and charts how it changes over time.",
        "body": """
<p>Your net worth is everything you own minus everything you owe.</p>
<div class="callout"><p><strong>Net worth = assets − liabilities.</strong> Try the <a href="/tools/net-worth-calculator/">net worth calculator</a>.</p></div>

<h2>Assets: what you own</h2>
<ul>
<li>Cash on hand and money in e-wallets like GCash and Maya.</li>
<li>Bank accounts: savings, checking, digital banks and time deposits.</li>
<li>Investments: stocks, mutual funds, UITFs, bonds, Pag-IBIG MP2 and crypto, at today's value.</li>
<li>Property and vehicles, at a realistic selling price, not what you paid.</li>
</ul>

<h2>Liabilities: what you owe</h2>
<ul>
<li>Credit card balances.</li>
<li>Personal, salary, car, home and student loans: the remaining balance, not the monthly payment.</li>
<li>Money owed to family or friends.</li>
<li>Unpaid buy now, pay later installments.</li>
</ul>

<h2>A peso example</h2>
<div class="table-wrap"><table>
<thead><tr><th>Assets</th><th>Amount</th><th>Liabilities</th><th>Amount</th></tr></thead>
<tbody>
<tr><td>Savings account</td><td>₱60,000</td><td>Credit card</td><td>₱18,000</td></tr>
<tr><td>GCash</td><td>₱5,000</td><td>Car loan balance</td><td>₱320,000</td></tr>
<tr><td>Time deposit</td><td>₱100,000</td><td></td><td></td></tr>
<tr><td>UITF</td><td>₱45,000</td><td></td><td></td></tr>
<tr><td>Car (resale value)</td><td>₱450,000</td><td></td><td></td></tr>
<tr><td><strong>Total</strong></td><td><strong>₱660,000</strong></td><td><strong>Total</strong></td><td><strong>₱338,000</strong></td></tr>
</tbody></table></div>
<p>Net worth = ₱660,000 − ₱338,000 = <strong>₱322,000</strong>.</p>

<h2>Negative net worth is common</h2>
<p>If you're early in your career or just took a loan, your net worth may be below zero. Watch whether it rises from month to month.</p>

<h2>Why track it every month</h2>
<ul>
<li><strong>It catches what savings miss.</strong> Paying down a loan raises your net worth even when your savings balance stays the same.</li>
<li><strong>It shows if big purchases were worth it.</strong> A new car adds an asset, but also a loan, and it loses value every year.</li>
<li><strong>It shows progress.</strong> A line that rises month after month means your saving and debt payments are working.</li>
</ul>
<p>Update it on the same day each month, such as payday, so the numbers are comparable.</p>
""",
        "faq": [
            ("Paano kinukuwenta ang net worth?", "Add up everything you own (cash, bank accounts, investments, property at resale value), then subtract everything you owe (credit cards and loan balances)."),
            ("Is it bad to have a negative net worth?", "It's common early in a career or after a big loan. Focus on making it rise each month by paying down debt and saving."),
            ("Should I include my house and car?", "Yes, at a realistic resale value, and include the loans on them as liabilities."),
        ],
    },
    {
        "slug": "what-is-uitf",
        "topic": "investing",
        "title": "What Is a UITF? How Unit Investment Trust Funds Work",
        "h1": "What is a UITF?",
        "desc": "UITFs explained for beginners: how unit investment trust funds work, NAVPU, types of funds, fees, risks, and how they compare to savings accounts.",
        "summary": "How unit investment trust funds work, the main types, NAVPU, fees and risks.",
        "sources": ["bsp"],
        "tools": ["net-worth-calculator"],
        "cta": "Link a mutual fund account to a UITF in EveryPeso to track its NAVPU and see your investment's value alongside the rest of your money.",
        "body": """
<p>A Unit Investment Trust Fund (UITF) is a pooled fund offered by the trust department of a bank. Many investors put money in, and professional fund managers invest the pool in deposits, bonds, stocks or a mix.</p>

<h2>How it works</h2>
<p>When you invest, you buy <strong>units</strong> of the fund. Each unit has a price called the <strong>NAVPU</strong> (net asset value per unit), which changes every business day based on the fund's investments.</p>
<div class="callout"><p><strong>Example:</strong> you invest ₱10,000 when the NAVPU is ₱2.00, so you get 5,000 units. If the NAVPU rises to ₱2.20, your units are worth ₱11,000. If it falls to ₱1.80, they're worth ₱9,000.</p></div>

<h2>Main types of UITFs</h2>
<ul>
<li><strong>Money market funds:</strong> short-term deposits and securities. Lowest risk, lowest expected return.</li>
<li><strong>Bond funds:</strong> government and corporate bonds. Moderate risk.</li>
<li><strong>Balanced funds:</strong> a mix of bonds and stocks.</li>
<li><strong>Equity funds:</strong> stocks. Highest risk, highest expected return over many years.</li>
</ul>

<h2>Fees and rules</h2>
<ul>
<li><strong>Trust fees</strong> are deducted from the fund, so the NAVPU already reflects them.</li>
<li><strong>Minimum holding periods</strong> may apply, with a fee if you redeem early.</li>
<li><strong>Minimum investment</strong> varies by bank and fund.</li>
</ul>

<h2>Risks</h2>
<p>UITFs are <strong>not bank deposits and are not insured by PDIC</strong>. Their value can go down. Past returns don't guarantee future returns. Read each fund's Key Information and Investment Disclosure Statement before investing.</p>

<h2>Who UITFs are for</h2>
<p>UITFs suit people who want a professionally managed fund and can leave the money invested for the fund's recommended time. Build your <a href="/learn/emergency-fund/">emergency fund</a> first, and match the fund type to how long you can stay invested.</p>
""",
        "faq": [
            ("Ano ang NAVPU?", "Net asset value per unit: the price of one unit of the UITF. It changes every business day based on the fund's investments."),
            ("Are UITFs insured by PDIC?", "No. UITFs aren't deposits, so they're not PDIC-insured and their value can go down."),
            ("UITF or mutual fund, what's the difference?", "Both are pooled funds. UITFs are offered by bank trust departments and regulated by the BSP. Mutual funds are investment companies regulated by the SEC."),
        ],
    },
    {
        "slug": "pag-ibig-mp2",
        "topic": "investing",
        "title": "Pag-IBIG MP2 Explained: How the Modified Pag-IBIG 2 Savings Works",
        "h1": "Pag-IBIG MP2 explained",
        "desc": "How Pag-IBIG MP2 works: who can join, minimum savings, the 5-year term, dividends, payout options and how it compares to a bank savings account.",
        "summary": "Who can join, how much to save, the 5-year term, dividends and payout options.",
        "sources": ["pagibig"],
        "tools": ["net-worth-calculator"],
        "cta": "Track your MP2 savings as an investment account in EveryPeso and log each dividend payout as income.",
        "body": """
<p>The Modified Pag-IBIG 2 (MP2) Savings Program is a voluntary savings program from Pag-IBIG Fund. It's separate from the regular Pag-IBIG contributions deducted from your salary, and it's popular for its dividends and government guarantee.</p>

<h2>Who can join</h2>
<p>Active Pag-IBIG members can open MP2 accounts. Some former members, such as pensioners, may also qualify. Check the current eligibility rules at <a href="https://www.pagibigfund.gov.ph">pagibigfund.gov.ph</a>.</p>

<h2>How it works</h2>
<ul>
<li><strong>Term:</strong> each MP2 account matures after 5 years.</li>
<li><strong>Minimum savings:</strong> a small minimum per remittance, currently ₱500. You can save monthly, whenever you can, or as a lump sum.</li>
<li><strong>Dividends:</strong> declared each year based on Pag-IBIG Fund's earnings, so the rate changes every year.</li>
<li><strong>Payout options:</strong> receive dividends yearly, or let them compound and receive everything at maturity.</li>
<li><strong>Tax:</strong> MP2 dividends are tax-free.</li>
<li><strong>Safety:</strong> MP2 savings are government-guaranteed.</li>
</ul>

<h2>Early withdrawal</h2>
<p>MP2 is meant for 5-year money. Withdrawing early is only allowed for specific reasons, and the dividends may be reduced. Check the current conditions with Pag-IBIG before you join.</p>

<h2>MP2 vs a bank savings account</h2>
<div class="table-wrap"><table>
<thead><tr><th></th><th>MP2</th><th>Bank savings</th></tr></thead>
<tbody>
<tr><td>Access to money</td><td>Locked for 5 years, with limited exceptions</td><td>Anytime</td></tr>
<tr><td>Return</td><td>Dividend declared yearly</td><td>Interest rate set by the bank</td></tr>
<tr><td>Tax on earnings</td><td>Tax-free</td><td>20% final tax on interest</td></tr>
<tr><td>Protection</td><td>Government-guaranteed</td><td>PDIC-insured up to a limit</td></tr>
</tbody></table></div>

<h2>Is MP2 right for you?</h2>
<p>MP2 suits money you won't need for 5 years. It's not a place for your <a href="/learn/emergency-fund/">emergency fund</a>, which needs to be available anytime.</p>
""",
        "faq": [
            ("Magkano ang minimum sa MP2?", "The minimum per remittance is currently ₱500. Check Pag-IBIG Fund for the latest rules."),
            ("Can I withdraw MP2 before 5 years?", "Only for specific reasons set by Pag-IBIG, and dividends may be reduced. Treat it as 5-year money."),
            ("Are MP2 dividends taxed?", "No. MP2 dividends are tax-free."),
        ],
    },
    {
        "slug": "how-to-buy-stocks-philippines",
        "topic": "investing",
        "title": "How to Buy Stocks in the Philippines (PSE)",
        "h1": "How to buy stocks in the Philippines",
        "desc": "How to start investing in PSE stocks: opening an online broker account, board lots, fees, dividends, risks and how to start small.",
        "summary": "Open a broker account, understand board lots and fees, and start investing in PSE stocks.",
        "sources": ["pse", "sec"],
        "tools": ["net-worth-calculator"],
        "cta": "Add your PSE stocks in EveryPeso to follow their market prices, log dividends and see your portfolio next to the rest of your money.",
        "body": """
<p>Buying stocks makes you a part-owner of a company listed on the Philippine Stock Exchange (PSE). Over many years, stocks have the potential to grow more than savings, but their prices go up and down, sometimes a lot.</p>

<h2>Before you start</h2>
<ul>
<li>Have an <a href="/learn/emergency-fund/">emergency fund</a> first.</li>
<li>Pay off high-interest debt like credit cards.</li>
<li>Only invest money you won't need for at least 5 years.</li>
</ul>

<h2>1. Open a broker account</h2>
<p>You buy stocks through a stockbroker that is a PSE trading participant. Most beginners use an online broker. You'll usually need a valid ID and your TIN, and you can open the account online. Check that the broker is listed on the PSE website.</p>

<h2>2. Fund your account</h2>
<p>Transfer money from your bank to the broker. Many brokers have low minimums for opening an account.</p>

<h2>3. Understand board lots</h2>
<p>Stocks are bought in minimum quantities called <strong>board lots</strong>, which depend on the share price. A cheaper stock may require more shares per lot. Your broker's order screen shows the board lot for each stock.</p>

<h2>4. Know the fees</h2>
<p>Each trade has a broker commission plus small exchange and clearing fees. Selling also has a stock transaction tax. Fees matter most on small trades, so avoid buying and selling too often.</p>

<h2>5. Earn dividends</h2>
<p>Some companies pay part of their profits as cash dividends. For individuals, cash dividends from Philippine companies have a final tax that's withheld before you receive them.</p>

<h2>Start simple</h2>
<ul>
<li>Invest a fixed amount regularly, such as every payday, instead of guessing the best time.</li>
<li>Spread your money across several companies or consider an index fund or UITF. See <a href="/learn/what-is-uitf/">what is a UITF</a>.</li>
<li>Learn about a company before buying: what it does, how it earns and its debt.</li>
</ul>

<h2>Risks</h2>
<p>Stock prices can fall and stay down for a long time. Stocks are not insured. Never invest borrowed money or your emergency fund.</p>
""",
        "faq": [
            ("Magkano ang kailangan para mag-invest sa stocks?", "Many online brokers have low minimums to open an account. The cost of your first purchase depends on the stock's price and board lot."),
            ("What is a board lot?", "The minimum number of shares you can buy for a stock. It depends on the share price."),
            ("Are dividends taxed?", "Yes. Cash dividends from Philippine companies have a final tax for individuals, withheld before you receive them."),
        ],
    },
]

TOOLS = [
    {
        "slug": "emergency-fund-calculator",
        "title": "Emergency Fund Calculator (Philippines)",
        "h1": "Emergency fund calculator",
        "desc": "Free emergency fund calculator in pesos: find out how much you need for 3 to 6 months of expenses and how long it takes to save it.",
        "summary": "How much you need for 3 to 6 months of expenses, and how long it takes to get there.",
        "learn": ["emergency-fund", "where-to-keep-savings", "how-to-start-saving"],
    },
    {
        "slug": "net-worth-calculator",
        "title": "Net Worth Calculator (Philippines)",
        "h1": "Net worth calculator",
        "desc": "Free net worth calculator in pesos: add your cash, bank accounts, investments and property, subtract your loans and credit cards, and see your net worth.",
        "summary": "Add what you own, subtract what you owe, and see your net worth in pesos.",
        "learn": ["net-worth", "what-is-uitf", "how-to-pay-off-debt"],
    },
    {
        "slug": "budget-calculator",
        "title": "50/30/20 Budget Calculator (Philippines)",
        "h1": "50/30/20 budget calculator",
        "desc": "Free 50/30/20 budget calculator in pesos: split your take-home pay into needs, wants and savings, per month and per payday.",
        "summary": "Split your take-home pay into needs, wants and savings, per month and per payday.",
        "learn": ["50-30-20-budget-rule", "budget-15th-30th-payday", "where-does-my-salary-go"],
    },
    {
        "slug": "savings-rates",
        "title": "Savings Interest Rates in the Philippines: Banks, Bonds and MP2",
        "h1": "Savings rates in the Philippines",
        "desc": "Compare interest rates in the Philippines: digital banks, traditional banks, time deposits, Treasury bonds and Pag-IBIG MP2, before and after tax.",
        "summary": "What you'd earn in a year, after tax.",
        "learn": ["where-to-keep-savings", "pag-ibig-mp2", "emergency-fund"],
        "updated": "2026-12-26",
    },
]
