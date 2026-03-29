import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
from simulator import simulate_growth, monte_carlo_simulation
from ai_agent import get_advice

st.set_page_config(page_title="LifeSim AI", layout="centered")

st.title("💰 LifeSim AI – Financial Life Copilot")
st.write("Simulate your financial future and make smarter decisions 🚀")

# Inputs
salary = st.number_input("Monthly Salary (₹)", value=50000)
expenses = st.number_input("Monthly Expenses (₹)", value=30000)
goal = st.selectbox("Choose Scenario", ["Continue Job", "MBA", "Start Business"])

# NEW: Years slider
years = st.slider("📅 Projection Years", 5, 20, 10)

if st.button("🚀 Simulate"):

    # Scenario 1: Job
    job_growth = simulate_growth(salary, expenses, years)

    # Scenario 2: MBA
    mba_salary = salary * 1.5
    mba_expenses = expenses + 10000
    mba_growth = simulate_growth(mba_salary, mba_expenses, years)

    st.info("📊 This simulation predicts your financial future based on income growth, inflation, and market variability.")

    # Graph
    st.subheader("📈 Scenario Comparison")

    fig, ax = plt.subplots()
    ax.plot(job_growth, label="Job")
    ax.plot(mba_growth, label="MBA")
    ax.set_xlabel("Years")
    ax.set_ylabel("Net Worth")
    ax.legend()

    st.pyplot(fig)
    st.markdown("---")

    # Decision Insight
    st.subheader("📊 Decision Insight")

    difference = mba_growth[-1] - job_growth[-1]
    st.write(f"💰 Difference in final net worth: ₹{int(abs(difference))}")

    if difference > 0:
        st.success("MBA creates higher long-term wealth due to increased income")
    else:
        st.warning("Job provides more stable financial growth")

    # Best Decision
    st.subheader("🏆 Best Decision")

    if job_growth[-1] > mba_growth[-1]:
        st.success("👉 Continue Job gives better financial outcome")
    else:
        st.success("👉 MBA gives better long-term outcome")

    st.markdown("---")

    # Goal Achievement
    st.subheader("🎯 Goal Achievement")

    goal_target = 10000000  # ₹1 Crore

    if job_growth[-1] > goal_target:
        st.success("🎉 You can reach ₹1 Crore goal")
    else:
        st.warning("⚠️ You may fall short of ₹1 Crore goal")

    st.markdown("---")

    # Monte Carlo
    mc = monte_carlo_simulation(salary, expenses)

    st.subheader("🔮 Future Scenarios")
    st.write(f"Best Case: ₹{mc['best']}")
    st.write(f"Worst Case: ₹{mc['worst']}")
    st.write(f"Average: ₹{mc['average']}")

    st.markdown("---")

    # Risk Meter
    st.subheader("⚠️ Risk Meter")

    risk_score = abs(mc["best"] - mc["worst"])

    if risk_score > 3000000:
        st.error("🔴 High Risk")
    elif risk_score > 1500000:
        st.warning("🟡 Medium Risk")
    else:
        st.success("🟢 Low Risk")

    st.markdown("---")

    # Timeline
    st.subheader("📅 Financial Timeline")

    for i in range(len(job_growth)):
        st.write(f"Year {i+1}: ₹{int(job_growth[i])}")

    st.markdown("---")

    st.write(f"👤 Based on your profile: Salary ₹{salary}, Expenses ₹{expenses}")

    # AI Recommendation
    st.subheader("🤖 AI Recommendation")
    advice = get_advice(salary, expenses, goal)
    st.write(advice)

    st.markdown("---")

    # Score
    st.subheader("💡 Money Health Score")

    score = int(((salary - expenses) / salary) * 100)

    if score > 70:
        status = "🟢 Excellent"
    elif score > 50:
        status = "🟡 Good"
    else:
        status = "🔴 Needs Improvement"

    st.write(f"Score: {score}/100 ({status})")

    st.markdown("---")

    # Actions
    st.subheader("⚡ Suggested Actions")

    monthly_savings = salary - expenses

    if monthly_savings < 20000:
        st.write("👉 Reduce expenses by 10%")
        st.write("👉 Avoid unnecessary subscriptions")
        st.write("👉 Build emergency fund (3 months)")
    else:
        st.write("👉 Start SIP of ₹5000/month")
        st.write("👉 Invest in index funds")
        st.write("👉 Increase investments yearly")

    st.markdown("---")

    # Download Report
    st.subheader("📥 Download Report")

    df = pd.DataFrame({
        "Year": list(range(1, len(job_growth)+1)),
        "Net Worth": job_growth
    })

    st.download_button(
        label="Download Financial Report",
        data=df.to_csv(index=False),
        file_name="financial_report.csv",
        mime="text/csv"
    )