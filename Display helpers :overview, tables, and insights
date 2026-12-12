# -------------------- DISPLAY SETTINGS --------------------

FONT = "font-family:Segoe UI,Roboto,Arial,sans-serif;"
category_colors = ["#2563EB", "#0D9488", "#D97706"]

LEVEL_COLORS = {
    "safe": {"bg": "#DCFCE7", "fg": "#166534", "bar": "#16A34A", "icon": "✅"},
    "warning": {"bg": "#FEF3C7", "fg": "#92400E", "bar": "#D97706", "icon": "⚠"},
    "danger": {"bg": "#FEE2E2", "fg": "#991B1B", "bar": "#DC2626", "icon": "🚨"},
    "info": {"bg": "#DBEAFE", "fg": "#1E40AF", "bar": "#2563EB", "icon":
"ℹ"}
}


# -------------------- BASIC HTML HELPERS --------------------

def money(value):
    """Format a number with two decimal places."""
    return f"{value:,.2f}"


def heading(title):
    return (
        f"<div style='{FONT}font-size:16px;font-weight:700;"
        f"color:#172554;margin:20px 0 10px'>{title}</div>"
    )


def placeholder_html(message):
    return (
        f"<div style='{FONT}padding:40px 20px;text-align:center;"
        f"color:#64748B;background:white;border:1px dashed #CBD5E1;"
        f"border-radius:12px'>{message}</div>"
    )


def badge(text, level):
    color = LEVEL_COLORS[level]
    return (
        f"<span style='background:{color['bg']};color:{color['fg']};"
        f"padding:4px 10px;border-radius:20px;font-size:12px;"
        f"font-weight:600;white-space:nowrap'>{text}</span>"
    )


def card(title, value, note, color):
    return (
        f"<div style='flex:1 1 170px;min-width:170px;background:white;"
        f"border:1px solid #E2E8F0;border-top:4px solid {color};"
        f"border-radius:12px;padding:16px;{FONT}'>"
        f"<div style='font-size:12px;color:#64748B'>{title}</div>"
        f"<div style='font-size:22px;font-weight:700;color:#172554;"
        f"margin:8px 0'>{value}</div>"
        f"<div style='font-size:12px;color:#64748B'>{note}</div></div>"
    )


def table_html(headers, rows, total_row=None):
    """Build a simple HTML table."""
    header_cells = "".join(
        f"<th style='padding:11px;text-align:{'left' if i == 0 else 'right'};"
        f"background:#1E3A8A;color:white;font-size:13px'>{item}</th>"
        for i, item in enumerate(headers)
    )

    body = ""
    for row_index, row in enumerate(rows):
        background = "#FFFFFF" if row_index % 2 == 0 else "#F8FAFC"
        cells = "".join(
            f"<td style='padding:10px;text-align:{'left' if i == 0 else 'right'};"
            f"color:#334155;border-bottom:1px solid #E2E8F0;font-size:13px'>"
            f"{value}</td>"
            for i, value in enumerate(row)
        )
        body += f"<tr style='background:{background}'>{cells}</tr>"

    if total_row is not None:
        cells = "".join(
            f"<td style='padding:10px;text-align:{'left' if i == 0 else 'right'};"
            f"font-weight:700;color:#172554;background:#DBEAFE'>{value}</td>"
            for i, value in enumerate(total_row)
        )
        body += f"<tr>{cells}</tr>"

    return (
        f"<table style='width:100%;border-collapse:collapse;"
        f"background:white;border-radius:10px;overflow:hidden;{FONT}'>"
        f"<tr>{header_cells}</tr>{body}</table>"
    )


# -------------------- OVERVIEW --------------------

def summary_html(r):
    """Show the budget status and summary cards."""
    color = LEVEL_COLORS[r["status_level"]]
    used = r["total_spending"] / r["allowance"] * 100

    banner = (
        f"<div style='{FONT}background:{color['bg']};color:{color['fg']};"
        f"border-left:5px solid {color['bar']};padding:15px;"
        f"border-radius:10px;font-weight:600'>"
        f"{color['icon']} {r['status_message']}</div>"
    )

    progress = (
        f"<div style='{FONT}margin-top:18px;color:#334155;font-size:13px'>"
        f"Allowance used: <b>{used:.1f}%</b></div>"
        f"<div style='background:#E2E8F0;height:14px;border-radius:20px;"
        f"overflow:hidden;margin-top:7px'>"
        f"<div style='width:{min(used, 100):.1f}%;height:14px;"
        f"background:{color['bar']}'></div></div>"
    )

    if r["remaining"] >= 0:
        remaining_card = card("Remaining", f"฿ {money(r['remaining'])}",
                              "Available to spend", "#16A34A")
    else:
        remaining_card = card("Over budget by", f"฿ {money(abs(r['remaining']))}",
                              "Amount above allowance", "#DC2626")

    if r["total_spending"] > 0:
        top = int(np.argmax(r["category_total"]))
        top_card = card("Biggest category", categories[top],
                        f"{r['category_total'][top] / r['total_spending'] * 100:.1f}% of spending",
                        category_colors[top])
    else:
        top_card = card("Biggest category", "—", "No spending recorded", "#94A3B8")

    cards = [
        card("Monthly allowance", f"฿ {money(r['allowance'])}", f"{num_weeks} weeks", "#2563EB"),
        card("Total spending", f"฿ {money(r['total_spending'])}", f"{used:.1f}% of allowance", "#DC2626"),
        remaining_card,
        card("Weekly average", f"฿ {money(r['mean'])}",
             f"Standard deviation: {money(r['std'])}", "#0D9488"),
        card("Next week forecast", f"฿ {money(r['forecast'])}",
             f"Trend: {r['b']:+.2f} THB/week", "#D97706"),
        top_card
    ]

    return (
        banner + progress
        + "<div style='display:flex;flex-wrap:wrap;gap:14px;margin-top:18px'>"
        + "".join(cards) + "</div>"
    )


# -------------------- TABLES --------------------

def tables_html(r):
    """Build the expense, budget, statistics, and Z-score tables."""
    W = r["W"]

    weekly_rows = [
        [f"Week {week + 1}"]
        + [money(W[week, i]) for i in range(len(categories))]
        + [money(r["weekly_total"][week]), money(r["cumulative"][week])]
        for week in range(num_weeks)
    ]
    weekly_total = (
        ["TOTAL"] + [money(value) for value in r["category_total"]]
        + [money(r["total_spending"]), "—"]
    )
    weekly_table = table_html(
        ["Week"] + categories + ["Total", "Cumulative"],
        weekly_rows, weekly_total
    )

    budget_rows = []
    for i, category in enumerate(categories):
        actual = r["category_total"][i]
        recommended = r["recommended"][i]
        share = actual / r["total_spending"] * 100 if r["total_spending"] > 0 else 0
        status = badge("OVER BUDGET", "danger") if actual > recommended else badge("WITHIN BUDGET", "safe")
        budget_rows.append([
            category, money(recommended), money(actual),
            f"{actual - recommended:+,.2f}", f"{share:.1f}%", status
        ])
    budget_table = table_html(
        ["Category", "Recommended", "Actual", "Difference", "Share", "Status"],
        budget_rows
    )

    statistics_rows = [
        ["Mean", money(r["mean"]), "THB"],
        ["Variance", money(r["variance"]), "THB²"],
        ["Standard deviation", money(r["std"]), "THB"],
        ["Regression equation", f"y = {r['a']:.2f} + {r['b']:.2f}x", "x = week"]
    ]
    statistics_table = table_html(["Statistic", "Value", "Unit"], statistics_rows)

    z_rows = []
    for week, (z, label) in enumerate(r["z_list"]):
        level = "danger" if "HIGH" in label else "info" if "LOW" in label else "safe"
        z_rows.append([
            f"Week {week + 1}", money(r["weekly_total"][week]),
            f"{z:.2f}", badge(label, level)
        ])
    z_table = table_html(["Week", "Weekly total", "Z-score", "Result"], z_rows)

    return (
        heading("Weekly Expenses") + weekly_table
        + heading("Recommended 50:30:20 Budget vs Actual") + budget_table
        + heading("Weekly Statistics") + statistics_table
        + heading(f"Unusual Spending Detection (|Z| > {r['z_threshold']:.1f})") + z_table
    )


# -------------------- INSIGHTS --------------------

def insights_html(r):
    """Display automatic spending insights."""
    output = ""
    for icon, message, level in build_insights(r):
        color = LEVEL_COLORS[level]
        output += (
            f"<div style='{FONT}background:{color['bg']};color:{color['fg']};"
            f"border-left:5px solid {color['bar']};padding:13px 16px;"
            f"border-radius:10px;margin-bottom:10px;font-size:14px'>"
            f"{icon} {message}</div>"
        )
    return output
