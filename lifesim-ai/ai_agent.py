def get_advice(salary, expenses, goal):
    savings = salary - expenses

    # Decision logic
    if goal == "MBA":
        if savings < 20000:
            decision = "Continue Job"
            reason = "Low savings make MBA financially risky"
            risk = "High"
        else:
            decision = "MBA"
            reason = "You can afford education investment"
            risk = "Medium"

    elif goal == "Start Business":
        if savings < 30000:
            decision = "Continue Job"
            reason = "Insufficient savings for business risk"
            risk = "High"
        else:
            decision = "Start Business"
            reason = "You have enough savings buffer"
            risk = "High"

    else:
        decision = "Continue Job"
        reason = "Stable income ensures financial growth"
        risk = "Low"

    action = "Start SIP of ₹5000/month and build emergency fund"

    return f"""
    📊 Decision: {decision}

    💡 Reason: {reason}

    ⚠️ Risk Level: {risk}

    🚀 Action: {action}
    """