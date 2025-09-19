
import streamlit as st
import pandas as pd

# ------------------------------
# Roulette Setup
# ------------------------------
numbers = list(range(37))  # 0-36
spin_history = []
recommended_numbers = []
win_loss_record = []
bet_amount_record = []

# ------------------------------
# System Logic
# ------------------------------
def detect_cluster(spins, cluster_size=3):
    if not spins:
        return 0
    count = {n: spins.count(n) for n in set(spins)}
    center = max(count, key=count.get)
    return center

def get_recommendation(center, neighbors=3):
    recommended = []
    for offset in range(-neighbors, neighbors+1):
        num = (center + offset) % 37
        recommended.append(num)
    return recommended

def update_recommendation():
    if not spin_history:
        return []
    center = detect_cluster(spin_history[-10:])
    global recommended_numbers
    recommended_numbers = get_recommendation(center)
    return recommended_numbers

# ------------------------------
# Streamlit UI
# ------------------------------
st.title("Roulette System Simulator")

st.write("Click a number to register the spin and mark if it was a win or loss.")

# Display numbers in a table-like layout
cols = st.columns(37)
for i, n in enumerate(numbers):
    color = "green" if n==0 else "red" if n%2==1 else "black"
    display_text = str(n)
    if n in recommended_numbers:
        display_text = f"✨{n}✨"  # Gold highlight for recommended numbers

    if cols[i].button(display_text):
        spin_history.append(n)
        win = st.radio(f"Did number {n} win?", ("Yes", "No"), key=len(spin_history))
        win_loss_record.append(1 if win=="Yes" else 0)
        bet_amount_record.append(1)  # default amount
        update_recommendation()

# ------------------------------
# Show Spin History
# ------------------------------
if spin_history:
    st.write("Recent Spins:", spin_history[-20:])

# ------------------------------
# Win/Loss Graph
# ------------------------------
if win_loss_record:
    st.subheader("Win/Loss Record")
    df = pd.DataFrame({
        "Spin": list(range(1, len(win_loss_record)+1)),
        "Bet Amount": bet_amount_record,
        "Win/Loss": win_loss_record
    })
    st.bar_chart(data=df.rename(columns={"Win/Loss": "Win/Loss"}), x="Spin", y="Bet Amount", use_container_width=True)
