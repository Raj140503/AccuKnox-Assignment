import pandas as pd
import logging
from typing import Any
import matplotlib.pyplot as plt
import requests


# Application configuration
API_URL = (
    "https://api.slingacademy.com/v1/"
    "sample-data/files/student-scores.json"
)

REQUEST_TIMEOUT = 30
TOP_N = 20
CHART_OUTPUT = "student_score_analysis.png"

SUBJECT_COLUMNS = [
    "math_score",
    "history_score",
    "physics_score",
    "chemistry_score",
    "biology_score",
    "english_score",
    "geography_score",
]


# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


def fetch_student_data() -> list[dict[str, Any]]:
    """
    Retrieve student score records from the external dataset.
    """
    logger.info("Connecting to student scores API...")

    try:
        response = requests.get(
            API_URL,
            headers={"User-Agent": "StudentScoreAnalytics/1.0"},
            timeout=REQUEST_TIMEOUT
        )

        response.raise_for_status()
        data = response.json()

        if not isinstance(data, list):
            raise ValueError(
                "Unexpected dataset format. Expected a JSON list."
            )

        if not data:
            raise ValueError("The API returned an empty dataset.")

        valid_records = [
            record for record in data
            if isinstance(record, dict)
        ]

        if not valid_records:
            raise ValueError("No valid student records were found.")

        logger.info(
            "Successfully retrieved %d student records.",
            len(valid_records)
        )

        return valid_records

    except requests.exceptions.Timeout as exc:
        logger.error("API request timed out.")
        raise RuntimeError("Student API request timed out.") from exc

    except requests.exceptions.HTTPError as exc:
        logger.error("HTTP error: %s", exc)
        raise RuntimeError("Student API returned an HTTP error.") from exc

    except requests.exceptions.RequestException as exc:
        logger.error("Network error: %s", exc)
        raise RuntimeError("Unable to connect to student API.") from exc

    except ValueError:
        logger.exception("Invalid student dataset response.")
        raise


def process_student_data(
    students: list[dict[str, Any]]
) -> pd.DataFrame:
    """
    Validate student records and calculate individual average scores.

    Returns:
        DataFrame containing student names and average scores.
    """

    if not students:
        raise ValueError("No student records available for processing.")

    dataframe = pd.DataFrame(students)

    required_columns = ["first_name", "last_name", *SUBJECT_COLUMNS]

    missing_columns = [
        column for column in required_columns
        if column not in dataframe.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Dataset is missing required columns: {missing_columns}"
        )

    # Create full student names
    dataframe["student_name"] = (
        dataframe["first_name"].fillna("").astype(str).str.strip()
        + " "
        + dataframe["last_name"].fillna("").astype(str).str.strip()
    ).str.strip()

    dataframe["student_name"] = dataframe["student_name"].replace(
        "", "Unknown"
    )

    # Convert subject scores to numeric values
    for column in SUBJECT_COLUMNS:
        dataframe[column] = pd.to_numeric(
            dataframe[column],
            errors="coerce"
        )

        # Scores outside the valid 0–100 range are treated as missing
        dataframe.loc[
            ~dataframe[column].between(0, 100),
            column
        ] = float("nan")

    # Calculate average using available valid subject scores
    dataframe["average_score"] = dataframe[
        SUBJECT_COLUMNS
    ].mean(axis=1)

    # Exclude students without any valid subject scores
    dataframe = dataframe.dropna(subset=["average_score"]).copy()

    if dataframe.empty:
        raise ValueError("No valid student scores available.")

    # Round averages to two decimal places
    dataframe["average_score"] = dataframe[
        "average_score"
    ].round(2)

    logger.info(
        "Successfully processed %d student records.",
        len(dataframe)
    )

    return dataframe[
        ["student_name", *SUBJECT_COLUMNS, "average_score"]
    ]


def calculate_class_average(
    dataframe: pd.DataFrame
) -> float:
    """
    Calculate the average of individual student averages.
    """

    if dataframe.empty:
        raise ValueError("Cannot calculate average from empty data.")

    class_average = dataframe["average_score"].mean()

    logger.info(
        "Overall class average calculated: %.2f",
        class_average
    )

    return round(float(class_average), 2)

def create_score_chart(
    dataframe: pd.DataFrame,
    class_average: float
) -> None:
    """
    Generate a horizontal bar chart of the top-performing students.
    """
    if dataframe.empty:
        raise ValueError("Cannot generate chart from empty data.")

    top_students = (
        dataframe.nlargest(TOP_N, "average_score")
        .sort_values("average_score", ascending=True)
    )

    figure, axis = plt.subplots(figsize=(12, 8))

    axis.barh(
        top_students["student_name"],
        top_students["average_score"],
        label="Student average"
    )

    axis.axvline(
        class_average,
        linestyle="--",
        linewidth=2,
        label=f"Class average: {class_average:.2f}"
    )

    axis.set_title(
        "Top 20 Students - Average Academic Performance",
        fontsize=15,
        fontweight="bold"
    )
    axis.set_xlabel("Average Score")
    axis.set_ylabel("Student")
    axis.set_xlim(0, 100)
    axis.grid(axis="x", linestyle="--", alpha=0.4)
    axis.legend()

    figure.tight_layout()
    figure.savefig(
        CHART_OUTPUT,
        dpi=300,
        bbox_inches="tight"
    )

    logger.info("Chart successfully saved as %s", CHART_OUTPUT)

    plt.show()
    plt.close(figure)


if __name__ == "__main__":
    try:
        students = fetch_student_data()

        processed_data = process_student_data(students)

        class_average = calculate_class_average(processed_data)

        create_score_chart(processed_data, class_average)

        print("\n========== STUDENT SCORE ANALYTICS ==========")

        print(f"Total records fetched: {len(students)}")
        print(f"Valid students processed: {len(processed_data)}")
        print(f"Overall class average: {class_average:.2f}")

        print("\nTop 5 students by average score:")

        top_students = processed_data.nlargest(
            5, "average_score"
        )

        print(
            top_students[
                ["student_name", "average_score"]
            ].to_string(index=False)
        )

        print("\n=============================================")

    except (RuntimeError, ValueError) as error:
        logger.error("Application failed: %s", error)

