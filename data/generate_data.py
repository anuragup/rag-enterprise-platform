import random

topics = {
    "home_loan": [
        "Foreclosure charges are {charge}% of outstanding amount.",
        "Prepayment is allowed after {months} months.",
        "Floating rate loans have no foreclosure charges.",
        "Loan tenure ranges from {years} to {years2} years.",
    ],
    "kyc": [
        "KYC verification requires Aadhaar and PAN.",
        "Account is blocked if KYC fails.",
        "Re-KYC is required every {years} years.",
        "High-risk customers need frequent verification.",
    ],
    "credit_card": [
        "Late payment fee is ₹{amount}.",
        "Interest rate is {rate}% annually.",
        "Cash withdrawal fee is {fee}%.",
        "Minimum due must be paid before due date.",
    ],
    "payments": [
        "NEFT works in batches.",
        "RTGS is real-time.",
        "UPI is instant and free.",
        "IMPS is available 24/7.",
    ],
    "fraud": [
        "Report fraud within {days} days.",
        "Unauthorized transactions are investigated.",
        "Cards should be blocked immediately.",
        "OTP should never be shared.",
    ]
}

def generate_sentence(template):
    return template.format(
        charge=random.randint(1, 4),
        months=random.randint(6, 24),
        years=random.randint(5, 20),
        years2=random.randint(20, 30),
        amount=random.randint(200, 1500),
        rate=random.randint(12, 36),
        fee=random.randint(2, 5),
        days=random.randint(1, 7)
    )

data = []

for topic, templates in topics.items():
    for _ in range(60):  # ~300 docs
        sentence = generate_sentence(random.choice(templates))
        data.append(f"[{topic}] {sentence}")

with open("data/bank_docs.txt", "w") as f:
    f.write("\n".join(data))

print(f"✅ Generated {len(data)} documents")