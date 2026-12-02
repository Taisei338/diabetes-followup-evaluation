<!-- File: README.md -->
# Comparing Post-Discharge Follow-up Capacity

## The Problem

Healthcare staff may have limited time and resources for follow-up after
hospital discharge.

This project explores how different selection methods perform when only a
fixed proportion of records can be reviewed for follow-up.

## Population and Data

We use the UCI Diabetes 130-US Hospitals dataset, which contains hospital
records from the United States between 1999 and 2008.

The study population consists of records for patients with a diabetes
diagnosis who were in an age group of 20 years or older and were discharged
to their homes.

Age is recorded in 10-year groups. Adults aged 18–19 could not be identified
separately and were therefore excluded.

Data source: [UCI Diabetes 130-US Hospitals](https://archive.ics.uci.edu/dataset/296/diabetes-130-us-hospitals-for-years-1999-2008)

## Methods

We split the data by patient so that records from the same patient did not
appear in both the training and evaluation groups.

We compared:

- Random selection
- A simple rule based on prior inpatient admissions and emergency visits
- A gradient boosting model

The prediction target was whether a readmission within 30 days was recorded.
Records labelled as readmission after 30 days or no recorded readmission were
treated as negative for this target.

## Evaluation

For the capacity comparison, we used patient-level three-fold cross-validation
within the original training group. One historical admission record was
selected randomly for each patient.

We varied the proportion of patients selected for review and measured:

- **Recall:** the proportion of recorded readmissions selected for review
- **Precision:** the proportion of selected patients with a recorded
  readmission within 30 days
- The number of recorded readmissions missed

| Review capacity | Method | Recall | Precision |
|---:|---|---:|---:|
| 20% | Simple rule | 37.97% | 12.86% |
| 20% | Gradient boosting | 38.15% | 12.92% |
| 30% | Simple rule | 48.18% | 10.87% |
| 30% | Gradient boosting | 49.38% | 11.15% |

The simple-rule results are averages over 100 random tie-breaking runs.

These results are exploratory. Selecting one historical record per patient
does not reproduce a real-time discharge workflow.

## How to Run

Open `analysis.ipynb` in Google Colab. Download the dataset from its source,
then run the notebook cells in order and upload the data file when prompted.

The major analysis-library versions are listed in
`requirements-analysis.txt`.

`app.py` is a Streamlit demo that displays precomputed evaluation results.
It does not make predictions for new patients. The demo dependencies are
listed in `requirements.txt`.

## Who May Benefit and Who May Be Harmed

Researchers and discharge-care teams may benefit from a tool for examining
the trade-off between review capacity and recorded readmissions detected.

Patients whose records are not selected may still need support. A patient
without a recorded readmission may also benefit from follow-up.

The prototype must not be used to deny care or make clinical decisions.

## Limitations

- Predicting readmission is not the same as identifying who will benefit from
  follow-up.
- We did not measure actual follow-up time, staffing needs, costs, or the
  effect of follow-up on readmissions.
- The data come from US hospitals in 1999–2008.
- Several methods were explored on the same data. The evaluation is
  exploratory.
- Earlier test results were inspected before additional experiments were
  conducted.
- Readmissions outside the available records may not be captured.
- Different age groups showed differences in selection and detection rates.
  The reasons and practical implications require further study.
- We have not validated the approach in another hospital or on future data.

## With One More Month

- Evaluate the approach on newer or external data.
- Investigate differences in selection and missed cases across patient groups.
- Interview care teams about follow-up workflows, capacity, and time costs.
- Design a study to evaluate whether follow-up improves patient outcomes.

## AI Tools

ChatGPT was used to help develop analysis procedures, write code, and organize
the interpretation of results.

## Sources and Libraries

- [UCI Diabetes 130-US Hospitals dataset](https://archive.ics.uci.edu/dataset/296/diabetes-130-us-hospitals-for-years-1999-2008)
- [Original dataset publication](https://pmc.ncbi.nlm.nih.gov/articles/PMC3996476/)
- NumPy
- pandas
- scikit-learn
- Streamlit
