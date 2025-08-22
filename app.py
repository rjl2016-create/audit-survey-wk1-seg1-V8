
import streamlit as st

# ----------------------
# Session State
# ----------------------
if "coins" not in st.session_state:
    st.session_state.coins = 0

# ----------------------
# CSS Styling for compact inputs
# ----------------------
st.markdown(
    """
    <style>
    .stTextInput>div>div>input {
        font-size: 12px;
        height: 2.2em;
    }
    .stTextInput>label, .stTextArea>label {
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True
)

st.title("Audit Issue 1 – Estimated Liabilities (Cell Phone Warranties)")

# ----------------------
# Critical Thinking Steps Refresher
# ----------------------
st.header("Critical Thinking Steps Refresher")
st.write("List the 3 critical thinking steps you will be applying (in the appropriate order).")

refresher_responses = []
for i in range(1, 4):
    response = st.text_input(f"Step {i}", key=f"refresher_{i}", placeholder="(two lines max)")
    refresher_responses.append(response)

if st.button("Submit Refresher"):
    correct_order = [
        "What is the specific issue I need to resolve?",
        "What could go wrong? Consider consequences & other perspectives.",
        "What evidence do I need, how reliable will it be, and what assumptions apply?"
    ]
    score = 0
    feedback_lines = []
    for idx, resp in enumerate(refresher_responses):
        if resp.strip() == "":
            continue
        if any(step.lower() in resp.lower() for step in correct_order):
            score += 1
            feedback_lines.append(f"Step {idx+1}: ✅ Looks good")
        else:
            feedback_lines.append(f"Step {idx+1}: ⚠️ Needs work")

    st.write("### Feedback on Refresher")
    for fb in feedback_lines:
        st.write(fb)

    # coin logic
    st.session_state.coins += score * 1  # full coin per correct
    st.session_state.coins += 0.5 if score < 3 else 0  # half coin for trying

    st.success(f"You earned {st.session_state.coins} coins so far!")

# ----------------------
# Step 1 – Warranty Issue
# ----------------------
st.header("Audit Assignment")
st.write("Verify the accuracy and completeness of the recorded liability for cell phone warranties.")

st.subheader("Step 1")
st.write("Ask yourself: What is the specific issue I need to resolve? Generate sub-questions (do not list audit procedures).")

step1_responses = []
for i in range(1, 5):
    resp = st.text_input(f"Response {i}", key=f"step1_{i}", placeholder="(two lines max)")
    step1_responses.append(resp)

word_bank = [
    "historical defect rate", "defect rate calculated", "relevance",
    "assumptions", "understating defect risk", "solvency", "liquidity",
    "profitability", "future expense", "industry benchmark", "expert",
    "3rd party", "economic conditions", "management bias", "new model"
]

if st.button("Submit Step 1"):
    matches = 0
    for resp in step1_responses:
        if resp.strip() == "":
            continue
        if any(word in resp.lower() for word in word_bank):
            matches += 1
            st.write(f"✅ Good observation: '{resp}' contains a key theme.")
        else:
            st.write(f"⚠️ Response '{resp}' could be more specific.")

    if matches == 0:
        st.warning("No strong matches found — consider defect rates, assumptions, or management bias.")
        st.session_state.coins += 0.5  # effort credit
    else:
        st.success(f"You identified {matches} important themes!")
        st.session_state.coins += matches

    st.info(f"Coins so far: {st.session_state.coins}")

# ----------------------
# Finish App
# ----------------------
if st.button("Finish Week 1 App"):
    st.balloons()
    st.success(f"🎉 Final Summary: You earned {st.session_state.coins} coins total!")
    st.write("✅ Remember: coins only convert to extra credit after completing all 8 Apps.")
