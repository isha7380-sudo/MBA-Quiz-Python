import time

questions = [
    {
        "question": "Which pricing strategy involves setting a high price initially and lowering it over time?",
        "options": ["A) Penetration Pricing", "B) Price Skimming", "C) Competitive Pricing", "D) Bundle Pricing"],
        "answer": "B"
    },
    {
        "question": "In Porter's Five Forces, which force refers to the threat of substitute products?",
        "options": ["A) Bargaining power of suppliers", "B) Industry rivalry", "C) Threat of substitutes", "D) Bargaining power of buyers"],
        "answer": "C"
    },
    {
        "question": "What does EBITDA stand for?",
        "options": ["A) Earnings Before Interest, Tax, Depreciation and Amortization", "B) Estimated Business Income Tax and Dividend Analysis", "C) Equity Based Investment Tax Deduction Account", "D) Earnings Before Internal Trade and Direct Assets"],
        "answer": "A"
    },
    {
        "question": "Which of the following best describes 'Market Segmentation'?",
        "options": ["A) Selling products in multiple countries", "B) Dividing a market into distinct groups with common needs", "C) Reducing the price for bulk buyers", "D) Launching a product in a new market"],
        "answer": "B"
    },
    {
        "question": "A company has a Current Ratio of 0.6. What does this indicate?",
        "options": ["A) Strong liquidity position", "B) More assets than liabilities", "C) Unable to cover short term liabilities", "D) High profitability"],
        "answer": "C"
    },
    {
        "question": "In the BCG Matrix, a product with HIGH market share but LOW growth is called?",
        "options": ["A) Star", "B) Question Mark", "C) Dog", "D) Cash Cow"],
        "answer": "D"
    },
    {
        "question": "Which research method gives statistically significant, large scale data?",
        "options": ["A) Focus Groups", "B) In-depth Interviews", "C) Quantitative Survey", "D) Ethnographic Research"],
        "answer": "C"
    },
    {
        "question": "What is 'Contribution Margin'?",
        "options": ["A) Total Revenue minus Total Cost", "B) Selling Price minus Variable Cost per unit", "C) Gross Profit minus Operating Expenses", "D) Net Profit divided by Total Assets"],
        "answer": "B"
    },
    {
        "question": "Which of these is an example of a 'Pull' marketing strategy?",
        "options": ["A) Sales team pushing retailers to stock product", "B) Offering trade discounts to distributors", "C) Running social media ads to create consumer demand", "D) Cold calling potential clients"],
        "answer": "C"
    },
    {
        "question": "What does a high 'Debt to Equity Ratio' indicate?",
        "options": ["A) Company is financed more by equity", "B) Company has no financial risk", "C) Company is financed more by debt — higher financial risk", "D) Company has strong cash reserves"],
        "answer": "C"
    }
]

# ── WELCOME SCREEN ──
def welcome_screen():
    print("=" * 50)
    print("       🎓 MBA QUIZ — Test Your Knowledge!")
    print("=" * 50)
    print("\nWelcome! This quiz tests your MBA fundamentals.")
    print("10 Questions | 10 points each | Total = 100\n")
    time.sleep(1)
    name = input("Enter your name: ")
    print(f"\nGood luck, {name}!\n")
    time.sleep(1)
    return name

# ── ASK ONE QUESTION ──
def ask_question(number, q):
    print(f"\nQ{number}: {q['question']}")
    for option in q['options']:
        print(f"   {option}")
    answer = input("\nYour answer (A/B/C/D): ").strip().upper()
    if answer == q['answer']:
        print("✅ Correct!")
        return 10
    else:
        print(f"❌ Wrong! Correct answer was: {q['answer']}")
        return 0

# ── FINAL RESULT ──
def show_result(name, score, total_time):
    print(f"\n{'=' * 50}")
    print(f"   🏁 QUIZ COMPLETE — {name}")
    print(f"   💯 Your Score: {score} / 100")
    print(f"   ⏱️  Total Time: {total_time} seconds")
    if score == 100:
        print("   🏆 Grade: EXCELLENT — Future CEO!")
    elif score >= 70:
        print("   🚀 Grade: GOOD — Keep Learning!")
    elif score >= 40:
        print("   📊 Grade: AVERAGE — Study More!")
    else:
        print("   📚 Grade: NEEDS IMPROVEMENT!")
    print(f"{'=' * 50}")
    input("\nPress Enter to exit...")

# ── MAIN ──
name = welcome_screen()
score = 0
total_time = 0

for i, q in enumerate(questions):
    start = time.time()
    score += ask_question(i + 1, q)
    total_time += round(time.time() - start, 1)

show_result(name, score, round(total_time, 1))

