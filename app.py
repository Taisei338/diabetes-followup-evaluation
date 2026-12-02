# File: app.py
import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Follow-up Capacity Comparison",
    layout="wide",
)

st.title(
    "退院後フォローの確認枠を比較する"
)
st.caption(
    "Follow-up capacity comparison"
)

st.warning(
    "研究用デモです。新しい患者の予測や、"
    "実際の診療・フォロー対象の決定には使用しません。"
)

st.write(
    "過去の糖尿病患者の入院記録を使い、"
    "確認枠を変えた場合の評価結果を比較します。"
)

st.caption(
    "患者単位の3分割で評価しました。患者ごとに過去の"
    "入院記録をランダムに1件選んだ探索的分析です。"
    "この画面は計算済みの結果を表示しています。"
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
    "確認枠 / Follow-up capacity",
    options=[5, 10, 20, 30],
    value=20,
    format_func=lambda value: f"{value}%",
)

selected = results[capacity]["selected"]

methods = [
    (
        "ランダム選択：期待値",
        results[capacity]["random"],
    ),
    (
        "単純ルール：同点処理の平均",
        results[capacity]["simple"],
    ),
    (
        "勾配ブースティング",
        results[capacity]["model"],
    ),
]

rows = []

for method_name, detected in methods:
    rows.append(
        {
            "方法": method_name,
            "確認患者数": selected,
            "検出患者数": detected,
            "見逃し患者数": (
                positive_patients - detected
            ),
            "検出割合_%": (
                detected
                / positive_patients
                * 100
            ),
            "適中率_%": (
                detected
                / selected
                * 100
            ),
        }
    )

comparison = pd.DataFrame(
    rows
).set_index("方法")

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
    "確認患者数",
    f"{selected:,}人",
)

column_2.metric(
    "モデルの検出割合",
    f"{model_recall:.2f}%",
)

column_3.metric(
    "モデルの適中率",
    f"{model_precision:.2f}%",
)

st.subheader("比較結果 / Comparison")

st.dataframe(
    comparison.round(2),
    use_container_width=True,
)

st.bar_chart(
    comparison[
        [
            "検出割合_%",
            "適中率_%",
        ]
    ]
)

st.caption(
    "ランダム選択は期待値、単純ルールは"
    "同点処理を100回行った平均です。"
    "小数の人数は平均または期待値を表します。"
)

st.subheader("結果の解釈と限界")

st.write(
    "確認枠を増やすと、選べる再入院記録は増えます。"
    "一方、確認する患者数も増えます。"
)

st.write(
    "この結果は、フォローによって再入院を防げることや、"
    "実際に必要なスタッフ数を示すものではありません。"
)

st.write(
    "データは1999〜2008年の米国の記録です。"
    "現在の病院や日本の患者への適用は未検証です。"
)

st.caption(
    f"画面の実行環境：Streamlit {st.__version__} / "
    f"pandas {pd.__version__}"
)
