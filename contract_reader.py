file_path = r"C:\Users\afrin\OneDrive\Desktop\contract_project\sample_contract.txt"

with open(file_path, "r", encoding="utf-8") as file:
    contract_text = file.read()

clauses = contract_text.split("\n\n")

risk_keywords = {
    "terminate": ("HIGH", "This clause allows one party to end the contract immediately, which may be risky."),
    "without notice": ("HIGH", "The contract can be ended without any prior warning."),
    "non-compete": ("HIGH", "This clause restricts you from working with competitors after leaving."),
    "arbitration": ("MEDIUM", "Disputes must be resolved through arbitration instead of court."),
    "penalty": ("HIGH", "A financial penalty may be imposed if conditions are violated.")
}

risk_values = {
    "LOW": 1,
    "MEDIUM": 2,
    "HIGH": 3
}

total_score = 0

print("----- CONTRACT RISK ANALYSIS WITH EXPLANATION -----")

for i, clause in enumerate(clauses, start=1):
    clause_lower = clause.lower()
    risk = "LOW"
    explanation = "This clause does not pose significant legal risk."

    for keyword, (level, message) in risk_keywords.items():
        if keyword in clause_lower:
            risk = level
            explanation = message
            break

    total_score += risk_values[risk]

    print(f"\nClause {i}")
    print(f"Risk Level: {risk}")
    print("Clause Text:")
    print(clause.strip())
    print("Explanation:")
    print(explanation)

average_risk = total_score / len(clauses)

print("\n----- OVERALL CONTRACT RISK -----")
print(f"Average Risk Score: {average_risk:.2f}")

if average_risk >= 2.5:
    print("Overall Risk Level: HIGH")
elif average_risk >= 1.5:
    print("Overall Risk Level: MEDIUM")
else:
    print("Overall Risk Level: LOW")
