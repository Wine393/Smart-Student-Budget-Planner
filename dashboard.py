# -------------------- HEADER --------------------

header = widgets.HTML(
    f"""
    <div style="{FONT}background:#1E3A8A;color:white;padding:22px 26px;
                border-radius:12px;">
        <div style="font-size:25px;font-weight:700;">
            Smart Student Budget Planner
        </div>
        <div style="font-size:14px;margin-top:6px;color:#DBEAFE;">
            Track expenses · Analyze your budget · Forecast spending
        </div>
    </div>
    """
)


# -------------------- INPUTS --------------------

section_style = (
    f"{FONT}font-size:14px;font-weight:700;"
    "color:#172554;margin:10px 0 6px;"
)

allowance_input = widgets.Text(
    description="Allowance:",
    placeholder="Enter monthly allowance",
    style={"description_width": "100px"},
    layout=widgets.Layout(width="100%", max_width="350px")
)

# Four weeks of expenses across three categories
inputs = [
    [
        widgets.Text(
            placeholder="0.00",
            layout=widgets.Layout(width="100%", max_width="130px")
        )
        for _ in categories
    ]
    for _ in range(num_weeks)
]

# Expense table headings
expense_rows = [
    widgets.HBox(
        [widgets.HTML("<b>Week</b>", layout=widgets.Layout(width="65px"))]
        + [
            widgets.HTML(
                f"<b>{category}</b>",
                layout=widgets.Layout(width="130px")
            )
            for category in categories
        ]
    )
]
# Expense input rows
for week, row in enumerate(inputs):
    expense_rows.append(
        widgets.HBox(
            [
                widgets.HTML(
                    f"Week {week + 1}",
                    layout=widgets.Layout(width="65px")
                )
            ] + row
        )
    )

# Z-score sensitivity
z_slider = widgets.FloatSlider(
    value=Z_DEFAULT,
    min=0.5,
    max=2.0,
    step=0.1,
    description="Z-score level:",
    readout_format=".1f",
    style={"description_width": "100px"},
    layout=widgets.Layout(width="100%", max_width="350px")
)


# -------------------- BUTTONS --------------------

btn_analyze = widgets.Button(
    description="Analyze Budget",
    icon="line-chart",
    button_style="primary",
    layout=widgets.Layout(width="160px", height="40px")
)

btn_clear = widgets.Button(
    description="Clear Inputs",
    icon="eraser",
    button_style="warning",
    layout=widgets.Layout(width="140px", height="40px")
)

btn_reset = widgets.Button(
    description="Reset Dashboard",
    icon="refresh",
    button_style="danger",
    layout=widgets.Layout(width="160px", height="40px")
)

btn_download = widgets.Button(
    description="Download Report",
    icon="download",
    button_style="success",
    layout=widgets.Layout(width="160px", height="40px")
)

message_box = widgets.HTML()


# -------------------- DASHBOARD TABS --------------------

overview_html = widgets.HTML()
tables_box = widgets.HTML()
chart_out = widgets.Output()
insights_box = widgets.HTML()

tabs = widgets.Tab(
    children=[
        overview_html,
        tables_box,
        chart_out,
        insights_box
    ]
)

for index, title in enumerate([
    "Overview",
    "Tables",
    "Charts",
    "Insights"
]):
    tabs.set_title(index, title)


# -------------------- MATHEMATICAL FORMULAS --------------------

formula_style = (
    "font-family:Consolas,monospace;font-size:13px;"
    "line-height:1.7;background:#F8FAFC;padding:14px;"
    "border-radius:8px;color:#334155;white-space:pre-wrap;"
)

formula_texts = [
    (
        "1. Matrix Operations",
        """
W = 4 × 3 matrix of weekly expenses

Weekly total     = W × vector of ones
Category total   = Column sums of W
Total spending   = Sum of all expenses
Remaining        = Allowance − Total spending
Cumulative       = Running total of weekly spending
"""
    ),
    (
        "2. Linear Equations (50:30:20)",
        f"""
F + T + S = Allowance
F − (5/3)T = 0
T − (3/2)S = 0

Matrix equation: A × x = B
Solution: x = A⁻¹ × B

Recommended allocation:
Food = 50%
Transportation = 30%
Social = 20%

Determinant of A = {np.linalg.det(A):.2f}
"""
    ),
    (
        "3. Statistics and Z-scores",
        """
Mean              = Average weekly spending
Variance          = Average squared deviation
Standard deviation = Square root of variance

Z-score = (x − mean) / standard deviation

Z > threshold   → Unusually high spending
Z < -threshold  → Unusually low spending
"""
    ),
    (
        "4. Linear Regression",
        """
Model: y = a + bx

x = Week number
y = Weekly spending
a = Intercept
b = Slope

Normal equation:
β = (XᵀX)⁻¹ Xᵀy

Next week forecast:
y = max(0, a + b × next week)
"""
    ),
    (
        "5. Budget Status",
        """
Remaining < 0
→ DANGER: Over budget

Spending ≥ 80% of allowance
→ WARNING

Otherwise
→ SAFE
"""
    )
]

formula_accordion = widgets.Accordion(
    children=[
        widgets.HTML(
            f"<div style='{formula_style}'>{content}</div>"
        )
        for _, content in formula_texts
    ]
)

for index, (title, _) in enumerate(formula_texts):
    formula_accordion.set_title(index, title)

formula_accordion.selected_index = None

formula_title = widgets.HTML(
    heading("Mathematical Formulas")
)


# -------------------- PAGE LAYOUT --------------------

sidebar = widgets.VBox(
    [
        widgets.HTML(
            f"<div style='{section_style}'>Monthly Allowance</div>"
        ),
        allowance_input,

        widgets.HTML(
            f"<div style='{section_style}'>Weekly Expenses (THB)</div>"
        ),
        widgets.VBox(
            expense_rows,
            layout=widgets.Layout(gap="10px")
        ),

        widgets.HTML(
            f"<div style='{section_style}'>Unusual Spending Detection</div>"
        ),
        z_slider,

        widgets.HTML("<div style='height:8px'></div>"),

        widgets.HBox(
            [btn_analyze, btn_clear],
            layout=widgets.Layout(flex_flow="row wrap", gap="8px")
        ),

        widgets.HBox(
            [btn_reset, btn_download],
            layout=widgets.Layout(flex_flow="row wrap", gap="8px")
        ),

        message_box
    ],
    layout=widgets.Layout(
        width="100%",
        max_width="460px",
        padding="18px",
        border="1px solid #E2E8F0",
        border_radius="12px",
        gap="8px"
    )
)

main_panel = widgets.VBox(
    [tabs],
    layout=widgets.Layout(
        flex="1 1 550px",
        min_width="0px"
    )
)

app = widgets.VBox(
    [
        header,

        widgets.HBox(
            [sidebar, main_panel],
            layout=widgets.Layout(
                flex_flow="row wrap",
                gap="16px",
                margin="16px 0"
            )
        ),

        formula_title,
        formula_accordion
    ],
    layout=widgets.Layout(width="100%")
)
