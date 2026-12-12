import base64

# -------------------- HTML REPORT --------------------

def build_report_html(r):
    """Generate a complete HTML budget report."""

    fig = build_figure(r)

    buffer = io.BytesIO()
    fig.savefig(
        buffer,
        format="png",
        dpi=110,
        facecolor=fig.get_facecolor()
    )
    plt.close(fig)

    picture = base64.b64encode(buffer.getvalue()).decode()
    stamp = datetime.datetime.now().strftime("%d %B %Y, %H:%M")

    return (
        "<!DOCTYPE html><html><head><meta charset='utf-8'>"
        "<title>Budget Report</title></head>"
        f"<body style='background:#F8FAFC;margin:0;padding:25px;{FONT}'>"
        "<div style='max-width:960px;margin:auto'>"

        "<div style='background:#1E3A8A;color:white;padding:24px;"
        "border-radius:12px'>"
        "<h1>Smart Student Budget Planner</h1>"
        f"<p>Monthly Budget Report | Generated {stamp}</p>"
        "</div>"

        f"<br>{summary_html(r)}"
        f"{heading('Spending Insights')}{insights_html(r)}"
        f"{tables_html(r)}"

        f"{heading('Budget Charts')}"
        f"<img style='width:100%;border-radius:12px' "
        f"src='data:image/png;base64,{picture}'>"

        "</div></body></html>"
    )
