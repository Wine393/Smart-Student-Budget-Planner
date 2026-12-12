# -------------------- CHARTS --------------------

def style_axes(ax):
    """Apply consistent chart styling."""

    ax.set_facecolor("white")

    for side in ["top", "right"]:
        ax.spines[side].set_visible(False)
    for side in ["left", "bottom"]:
        ax.spines[side].set_color("#CBD5E1")

    ax.tick_params(colors="#475569")
    ax.grid(alpha=0.25)


def chart_title(ax, title):
    ax.set_title(
        title,
        fontsize=12,
        fontweight="bold",
        color="#172554",
        loc="left",
        pad=12
    )


def build_figure(r):
    """Create four budget analysis charts."""

    fig, axes = plt.subplots(2, 2, figsize=(11, 8))
    fig.patch.set_facecolor("#F8FAFC")

    ax1, ax2 = axes[0]
    ax3, ax4 = axes[1]

    # 1. Expense distribution
    if r["total_spending"] > 0:
        ax1.pie(
            r["category_total"],
            labels=categories,
            autopct="%1.1f%%",
            startangle=90,
            colors=category_colors,
            wedgeprops={"edgecolor": "white", "linewidth": 2}
        )
    else:
        ax1.text(
            0.5, 0.5, "No spending recorded",
            ha="center", va="center", color="#64748B"
        )

    chart_title(ax1, "Monthly Expense Distribution")

    # 2. Actual vs recommended budget
    style_axes(ax2)

    x = np.arange(len(categories))
    width = 0.35

    ax2.bar(
        x - width / 2,
        r["category_total"],
        width,
        label="Actual",
        color="#2563EB"
    )

    ax2.bar(
        x + width / 2,
        r["recommended"],
        width,
        label="Recommended",
        color="#CBD5E1"
    )

    ax2.set_xticks(x)
    ax2.set_xticklabels(categories)
    ax2.set_ylabel("Amount (THB)")
    ax2.legend(frameon=False)

    chart_title(ax2, "Actual vs Recommended Budget")

    # 3. Weekly spending and forecast
    style_axes(ax3)

    weeks = r["week_numbers"]

    ax3.plot(
        weeks,
        r["weekly_total"],
        marker="o",
        color="#2563EB",
        linewidth=2.5,
        label="Actual Spending"
    )

    ax3.plot(
        weeks,
        r["a"] + r["b"] * weeks,
        linestyle="--",
        color="#0D9488",
        linewidth=2,
        label="Trend Line"
    )

    ax3.scatter(
        [r["next_week"]],
        [r["forecast"]],
        color="#DC2626",
        s=65,
        label=f"Week {r['next_week']} Forecast"
    )
    ax3.set_xlabel("Week")
    ax3.set_ylabel("Spending (THB)")
    ax3.set_xticks(np.arange(1, r["next_week"] + 1))
    ax3.legend(frameon=False)

    chart_title(ax3, "Weekly Spending Forecast")

    # 4. Cumulative spending vs budget pace
    style_axes(ax4)

    budget_pace = r["allowance"] * weeks / num_weeks

    ax4.plot(
        weeks,
        r["cumulative"],
        marker="o",
        color="#2563EB",
        linewidth=2.5,
        label="Cumulative Spending"
    )

    ax4.plot(
        weeks,
        budget_pace,
        linestyle="--",
        color="#D97706",
        linewidth=2,
        label="Budget Pace"
    )

    ax4.fill_between(
        weeks,
        r["cumulative"],
        budget_pace,
        where=(r["cumulative"] > budget_pace),
        color="#DC2626",
        alpha=0.12
    )

    ax4.set_xlabel("Week")
    ax4.set_ylabel("Amount (THB)")
    ax4.set_xticks(weeks)
    ax4.legend(frameon=False)

    chart_title(ax4, "Cumulative Spending vs Budget Pace")

    fig.tight_layout(pad=2)

    return fig
