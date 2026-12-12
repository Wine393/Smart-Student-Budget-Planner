# -------------------- APP STATE --------------------

state = {"result": None}


# -------------------- MESSAGE DISPLAY --------------------

def show_message(message, level="info"):
    """Display a message to the user."""

    c = LEVEL_COLORS[level]

    message_box.value = (
        f"<div style='{FONT}background:{c['bg']};color:{c['fg']};"
        f"border-left:5px solid {c['bar']};padding:10px 14px;"
        f"border-radius:10px;font-size:13px;margin-top:8px'>"
        f"{c['icon']} {message}</div>"
    )


# -------------------- INPUT VALIDATION --------------------

def all_input_boxes():
    """Return all input widgets."""
    return [allowance_input] + [
        box for row in inputs for box in row
    ]


def mark_invalid(box, invalid):
    """Highlight invalid input fields."""
    box.layout.border = "2px solid #DC2626" if invalid else ""


def read_inputs():
    """Read and validate the allowance and weekly expenses."""

    errors = []

    for box in all_input_boxes():
        mark_invalid(box, False)

    # Validate monthly allowance
    allowance, error = parse_amount(
        allowance_input.value,
        "Monthly allowance",
        must_be_positive=True
    )

    if error:
        errors.append(error)
        mark_invalid(allowance_input, True)

    # Read weekly expenses
    W = np.zeros((num_weeks, len(categories)))

    for week in range(num_weeks):
        for category in range(len(categories)):
            box = inputs[week][category]

            # Empty expense fields count as zero
            if not box.value.strip():
                W[week, category] = 0
                continue

            value, error = parse_amount(
                box.value,
                f"Week {week + 1} - {categories[category]}"
            )

            if error:
                errors.append(error)
                mark_invalid(box, True)
            else:
                W[week, category] = value

    if errors:
        return None, None, errors

    return allowance, W, []


# -------------------- DASHBOARD UPDATE --------------------

def update_dashboard(r):
    """Update all dashboard tabs."""

    overview_html.value = summary_html(r)
    tables_box.value = tables_html(r)
    insights_box.value = insights_html(r)

    with chart_out:
        clear_output(wait=True)
        fig = build_figure(r)
        display(fig)
        plt.close(fig)


def show_welcome():
    """Display empty dashboard placeholders."""

    overview_html.value = placeholder_html(
        "Your budget overview will appear here after analysis."
    )

    tables_box.value = placeholder_html(
        "Your expense and statistics tables will appear here."
    )

    insights_box.value = placeholder_html(
        "Your spending insights will appear here."
    )

    with chart_out:
        clear_output(wait=True)
        display(widgets.HTML(
            placeholder_html("Your charts will appear here after analysis.")
        ))


# -------------------- BUDGET ANALYSIS --------------------

def run_analysis():
    """Validate inputs, perform calculations, and update the dashboard."""

    allowance, W, errors = read_inputs()

    if errors:
        shown_errors = "".join(
            f"<li>{error}</li>" for error in errors[:6]
        )

        more_errors = (
            f"<li>And {len(errors) - 6} more errors.</li>"
            if len(errors) > 6 else ""
        )

        show_message(
            "Please correct the highlighted inputs:"
            f"<ul>{shown_errors}{more_errors}</ul>",
            "danger"
        )
        return

    try:
        results = analyze(allowance, W, z_slider.value)

    except Exception as error:
        show_message(
            f"Unable to complete the analysis: {error}",
            "danger"
        )
        return
    state["result"] = results

    update_dashboard(results)
    tabs.selected_index = 0

    show_message(
        "Budget analysis completed successfully.",
        "safe"
    )


def on_analyze(button):
    run_analysis()


# -------------------- CLEAR AND RESET --------------------

def clear_inputs():
    """Clear all input fields and previous results."""

    for box in all_input_boxes():
        box.value = ""
        mark_invalid(box, False)

    state["result"] = None

    show_welcome()
    message_box.value = ""


def on_clear(button):
    clear_inputs()

    show_message(
        "All inputs and previous results have been cleared.",
        "info"
    )


def on_reset(button):
    clear_inputs()

    z_slider.value = Z_DEFAULT
    tabs.selected_index = 0

    show_message(
        "The dashboard has been reset.",
        "info"
    )


# -------------------- DOWNLOAD REPORT --------------------
def on_download(button):
    """Generate and save the HTML budget report."""

    results = state["result"]

    if results is None:
        show_message(
            "Please analyze your budget before downloading a report.",
            "warning"
        )
        return

    try:
        report = build_report_html(results)

        filename = "Budget_Report.html"

        with open(filename, "w", encoding="utf-8") as file:
            file.write(report)

        message_box.value = (
            f"<div style='{FONT}background:#DCFCE7;color:#166534;"
            f"border-left:5px solid #16A34A;padding:12px;"
            f"border-radius:10px;margin-top:8px'>"
            f"✅ Report generated successfully!<br>"
            f"<a href='{filename}' download "
            f"style='color:#1D4ED8;font-weight:700'>"
            f"Download Budget_Report.html</a>"
            f"</div>"
        )

    except Exception as error:
        show_message(
            f"Could not generate the report: {error}",
            "danger"
        )


# -------------------- Z-SCORE SLIDER --------------------

def on_slider_change(change):
    """Recalculate unusual spending when the threshold changes."""

    results = state["result"]

    if results is None:
        return

    try:
        updated_results = analyze(
            results["allowance"],
            results["W"],
            z_slider.value
        )

        state["result"] = updated_results
        update_dashboard(updated_results)

    except Exception as error:
        show_message(
            f"Could not update the analysis: {error}",
            "danger"
        )


# -------------------- CONNECT BUTTONS --------------------

btn_analyze.on_click(on_analyze)
btn_clear.on_click(on_clear)
btn_reset.on_click(on_reset)
btn_download.on_click(on_download)

z_slider.observe(on_slider_change, names="value")


# -------------------- LAUNCH APP --------------------

show_welcome()
display(app)
