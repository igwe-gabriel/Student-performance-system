import pandas as pd


def calculate_grade(score):

    if score >= 70:
        return "A"

    elif score >= 60:
        return "B"

    elif score >= 50:
        return "C"

    elif score >= 45:
        return "D"

    elif score >= 40:
        return "E"

    else:
        return "F"


def calculate_remark(score):

    if score >= 70:
        return "Excellent"

    elif score >= 60:
        return "Very Good"

    elif score >= 50:
        return "Good"

    elif score >= 45:
        return "Fair"

    elif score >= 40:
        return "Pass"

    else:
        return "Needs Improvement"


def analyse_results(data):

    if data.empty:
        return data

    data = data.copy()

    data["grade"] = data["score"].apply(
        calculate_grade
    )

    data["remark"] = data["score"].apply(
        calculate_remark
    )

    return data


def subject_performance(data):

    if data.empty:
        return pd.DataFrame()

    return (
        data.groupby("subject")["score"]
        .mean()
        .reset_index()
        .rename(columns={"score": "average_score"})
        .sort_values("average_score", ascending=False)
    )


def class_performance(data):

    if data.empty:
        return pd.DataFrame()

    return (
        data.groupby("class_name")["score"]
        .mean()
        .reset_index()
        .rename(columns={"score": "average_score"})
    )


def top_students(data):

    if data.empty:
        return pd.DataFrame()

    return (
        data.groupby(
            ["student_id", "full_name", "class_name"]
        )["score"]
        .mean()
        .reset_index()
        .rename(columns={"score": "average_score"})
        .sort_values("average_score", ascending=False)
    )