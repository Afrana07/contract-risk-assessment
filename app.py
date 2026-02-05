import streamlit as st

st.set_page_config(page_title="Contract Risk Assessment Bot")

st.title("📄 Contract Analysis & Risk Assessment Bot")
st.write("Upload a contract file to identify legal risks and get simple explanations.")

uploaded_file = st.file_uploader("Upload Contract (.txt only for demo)", type=["txt"])

if uploaded_file is not None:
    contract_text = uploaded_file.read().decode("utf-8")

    clauses = contract_text.split("\n\n")

    risk_keywords = {
        "terminate": ("HIGH", "This clause allows one party to end the contract immediately."),
        "without notice": ("HIGH", "The contract can be ended without prior warning."),
        "non-compete": ("HIGH", "This clause restricts you from working with competitors."),
        "arbitration": ("MEDIUM", "Disputes must be resolved through arbitration."),
        "penalty": ("HIGH", "A penalty may be imposed if terms are violated.")
    }

    risk_values = {"LOW": 1, "MEDIUM": 2, "HIGH": 3}
    total_score = 0

    st.subheader("🔍 Clause-wise Risk Analysis")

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

        if risk == "HIGH":
            st.error(f"Clause {i} | Risk: {risk}")
        elif risk == "MEDIUM":
            st.warning(f"Clause {i} | Risk: {risk}")
        else:
            st.success(f"Clause {i} | Risk: {risk}")

        st.write(clause)
        st.caption(explanation)

    avg_risk = total_score / len(clauses)

    st.subheader("📊 Overall Contract Risk")

    if avg_risk >= 2.5:
        st.error(f"Overall Risk Level: HIGH ({avg_risk:.2f})")
    elif avg_risk >= 1.5:
        st.warning(f"Overall Risk Level: MEDIUM ({avg_risk:.2f})")
    else:
        st.success(f"Overall Risk Level: LOW ({avg_risk:.2f})")
