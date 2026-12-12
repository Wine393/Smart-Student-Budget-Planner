def matrix_calculations(W):
    """Calculate weekly totals, category totals, and cumulative spending."""
    weekly_total = W @ np.ones(W.shape[1])
    category_total = np.sum(W, axis=0)
    total_spending = np.sum(category_total)
    cumulative = np.cumsum(weekly_total)

    return weekly_total, category_total, total_spending, cumulative


def recommended_budget(allowance):
    """Calculate the recommended 50:30:20 budget using the inverse
matrix."""
    B = np.array([allowance, 0, 0])
    det_A = np.linalg.det(A)

    if abs(det_A) < 0.0001:
        return None, det_A

    recommended = np.linalg.inv(A) @ B
    return recommended, det_A


def weekly_statistics(weekly_total):
    """Calculate mean, variance, and standard deviation."""
    mean = np.mean(weekly_total)
    variance = np.var(weekly_total)
    std = np.std(weekly_total)

    return mean, variance, std


def find_unusual_weeks(weekly_total, mean, std, threshold):
    """Identify unusual weekly spending using Z-scores."""
    results = []

    for amount in weekly_total:
        z = (amount - mean) / std if std > 0 else 0.0

        if z > threshold:
            label = "Unusually HIGH spending"
        elif z < -threshold:
            label = "Unusually LOW spending"
        else:
            label = "Normal spending"

        results.append((z, label))

    return results


def forecast_next_week(weekly_total):
    """Predict next week's spending using least-squares linear
regression."""
    n = len(weekly_total)
    week_numbers = np.arange(1, n + 1)

    X = np.column_stack((np.ones(n), week_numbers))
    beta = np.linalg.inv(X.T @ X) @ X.T @ weekly_total

    a, b = beta
    next_week = n + 1
    forecast = max(0, a + b * next_week)

    return week_numbers, a, b, next_week, forecast
def budget_status(allowance, total_spending, remaining):
    """Determine the current budget status."""
    if remaining < 0:
        return "danger", "DANGER: You exceeded your allowance!"

    elif total_spending >= allowance * WARNING_LEVEL:
        return "warning", f"WARNING: You have used {WARNING_LEVEL:.0%} or more of your allowance."

    return "safe", "SAFE: You are within your budget."


def analyze(allowance, W, z_threshold=Z_DEFAULT):
    """Perform all budget calculations."""
    weekly_total, category_total, total_spending, cumulative = matrix_calculations(W)
    remaining = allowance - total_spending

    recommended, det_A = recommended_budget(allowance)

    if recommended is None:
        raise ValueError("The coefficient matrix has no inverse.")

    mean, variance, std = weekly_statistics(weekly_total)
    z_list = find_unusual_weeks(weekly_total, mean, std, z_threshold)

    week_numbers, a, b, next_week, forecast = forecast_next_week(weekly_total)
    level, status_message = budget_status(allowance, total_spending, remaining)

    return {
        "allowance": allowance,
        "W": W,
        "z_threshold": z_threshold,
        "weekly_total": weekly_total,
        "category_total": category_total,
        "total_spending": total_spending,
        "cumulative": cumulative,
        "remaining": remaining,
        "recommended": recommended,
        "det_A": det_A,
        "mean": mean,
        "variance": variance,
        "std": std,
        "z_list": z_list,
        "week_numbers": week_numbers,
        "a": a,
        "b": b,
        "next_week": next_week,
        "forecast": forecast,
        "status_level": level,
        "status_message": status_message
    }


def build_insights(r):
    """Generate spending insights for the dashboard."""
    items = []
    total = r["total_spending"]

    # Biggest expense category
    if total > 0:
        top = np.argmax(r["category_total"])
        share = r["category_total"][top] / total * 100

        items.append((
            "📊",
            f"<b>{categories[top]}</b> is your biggest expense: "
            f"{r['category_total'][top]:,.2f} THB ({share:.1f}%).",
            "info"
        ))
    else:
        items.append(("📊", "No spending has been recorded yet.", "info"))

    # Compare actual spending with recommended budget
    over = [
        i for i in range(len(categories))
        if r["category_total"][i] > r["recommended"][i]
    ]

    if over:
        for i in over:
            extra = r["category_total"][i] - r["recommended"][i]

            items.append((
                "⚠",
                f"<b>{categories[i]}</b> is {extra:,.2f} THB above its "
                f"recommended budget of {r['recommended'][i]:,.2f} THB.",
                "warning"
            ))
    else:
        items.append((
            "✅",
            "All categories are within the recommended 50:30:20 budget.",
            "safe"
        ))

    # Unusual weekly spending
    flagged = [
        (w, z, label)
        for w, (z, label) in enumerate(r["z_list"])
        if label != "Normal spending"
    ]

    if flagged:
        for w, z, label in flagged:
            level = "danger" if "HIGH" in label else "info"

            items.append((
                "🔎",
                f"<b>Week {w + 1}</b> has unusual spending "
                f"(Z-score: {z:.2f}): {label.lower()}.",
                level
            ))
    else:
        items.append((
            "✅",
            "No unusual weekly spending was detected.",
            "safe"
        ))

    # Weekly budget pace
    weekly_budget = r["allowance"] / num_weeks

    if r["mean"] > weekly_budget:
        items.append((
            "📉",
            f"Your weekly average ({r['mean']:,.2f} THB) is above "
            f"your budget pace of {weekly_budget:,.2f} THB.",
            "warning"
        ))
    else:
        items.append((
            "📈",
            f"Your weekly average ({r['mean']:,.2f} THB) is within "
            f"your budget pace of {weekly_budget:,.2f} THB.",
            "safe"
        ))

    # Spending trend
    if r["b"] > 0.005:
        trend = "trending up"
        level = "warning"
    elif r["b"] < -0.005:
        trend = "trending down"
        level = "safe"
    else:
        trend = "stable"
        level = "info"

    items.append((
        "🔮",
        f"Spending is {trend}. Week {r['next_week']} forecast: "
        f"{r['forecast']:,.2f} THB.",
        level
    ))

    # Budget advice
    if r["status_level"] == "danger":
        items.append((
            "💡",
            f"You overspent by {abs(r['remaining']):,.2f} THB. "
            "Review your expenses and reduce unnecessary spending.",
            "danger"
        ))

    elif r["status_level"] == "warning":
        items.append((
            "💡",
            f"Only {r['remaining']:,.2f} THB remains. "
            "Spend carefully for the rest of the month.",
            "warning"
        ))

    return items
