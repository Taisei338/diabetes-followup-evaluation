# File: app.py
import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Follow-up Capacity Comparison",
    layout="wide",
)

st.title("Post-Discharge Follow-up Capacity")

st.warning(
    "Research demo only. Do not use this application to predict "
    "outcomes for new patients or make clinical decisions."
)

st.write(
    "Explore how review capacity affects the number of recorded "
    "readmissions selected from historical hospital data."
)

st.caption(
    "This dashboard displays precomputed results from an exploratory "
    "patient-level, three-fold evaluation. One historical admission "
    "record was randomly selected for each patient."
)

st.caption(
    "Evaluation cohort: 38,010 patients from the training split. "
    "Outcome: a recorded readmission less than 30 days after discharge."
)

results = {
    5: {
        "selected": 1902,
        "random": 128.80,
        "simple": 364.16,
        "model": 362.00,
    },
    10: {
        "selected": 3802,
        "random": 257.46,
        "simple": 629.73,
        "model": 606.00,
    },
    20: {
        "selected": 7603,
        "random": 514.87,
        "simple": 977.47,
        "model": 982.00,
    },
    30: {
        "selected": 11404,
        "random": 772.27,
        "simple": 1240.05,
        "model": 1271.00,
    },
}

positive_patients = 2574

capacity = st.select_slider(
    "Review capacity",
    options=[5, 10, 20, 30],
    value=20,
    format_func=lambda value: f"{value}%",
)

selected = results[capacity]["selected"]

methods = [
    (
        "Random selection: expected value",
        results[capacity]["random"],
    ),
    (
        "Simple rule: average over tie-breaking runs",
        results[capacity]["simple"],
    ),
    (
        "Gradient boosting",
        results[capacity]["model"],
    ),
]

rows = []

for method_name, detected in methods:
    rows.append(
        {
            "Method": method_name,
            "Patients selected": selected,
            "Readmissions detected": detected,
            "Readmissions missed": (
                positive_patients - detected
            ),
            "Recall (%)": (
                detected
                / positive_patients
                * 100
            ),
            "Precision (%)": (
                detected
                / selected
                * 100
            ),
        }
    )

comparison = pd.DataFrame(
    rows
).set_index("Method")

model_detected = results[capacity]["model"]

model_recall = (
    model_detected
    / positive_patients
    * 100
)

model_precision = (
    model_detected
    / selected
    * 100
)

column_1, column_2, column_3 = st.columns(3)

column_1.metric(
    "Patients selected",
    f"{selected:,}",
)

column_2.metric(
    "Model recall",
    f"{model_recall:.2f}%",
)

column_3.metric(
    "Model precision",
    f"{model_precision:.2f}%",
)

st.subheader("Compare selection methods")

st.dataframe(
    comparison.round(2),
    use_container_width=True,
)

chart_data = (
    comparison[
        [
            "Recall (%)",
            "Precision (%)",
        ]
    ]
    .rename(
        index={
            "Random selection: expected value": "Random",
            "Simple rule: average over tie-breaking runs": "Simple rule",
            "Gradient boosting": "Model",
        }
    )
    .rename_axis("Method")
    .reset_index()
)

recall_column, precision_column = st.columns(2)

charts = [
    (
        recall_column,
        "Recall (%)",
        "#4C78A8",
    ),
    (
        precision_column,
        "Precision (%)",
        "#F58518",
    ),
]

for column, metric, color in charts:
    with column:
        st.markdown(f"**{metric}**")

        st.vega_lite_chart(
            chart_data,
            {
                "mark": {
                    "type": "bar",
                    "color": color,
                },
                "encoding": {
                    "x": {
                        "field": "Method",
                        "type": "nominal",
                        "sort": [
                            "Random",
                            "Simple rule",
                            "Model",
                        ],
                        "axis": {
                            "title": None,
                            "labelAngle": 0,
                        },
                    },
                    "y": {
                        "field": metric,
                        "type": "quantitative",
                        "scale": {
                            "domain": [0, 100],
                        },
                        "title": metric,
                    },
                    "tooltip": [
                        {
                            "field": "Method",
                            "type": "nominal",
                        },
                        {
                            "field": metric,
                            "type": "quantitative",
                            "format": ".2f",
                        },
                    ],
                },
            },
            use_container_width=True,
        )

st.caption(
    "Random selection is an expected value. The simple-rule results "
    "are averages over 100 random tie-breaking runs. Decimal patient "
    "counts represent averages or expected values."
)

st.subheader("Interpretation and limitations")

st.write(
    "Increasing review capacity selects more recorded readmissions, "
    "but also increases the number of patients selected for review."
)

st.write(
    "A patient without a recorded readmission may still need support. "
    "These results do not show that follow-up prevents readmissions "
    "or determine the number of staff required."
)

st.write(
    "The dataset contains US hospital records from 1999–2008. "
    "The approach has not been validated for current hospitals "
    "or patients in other settings."
)

st.caption(
    f"Demo environment: Streamlit {st.__version__} / "
    f"pandas {pd.__version__}"
)
