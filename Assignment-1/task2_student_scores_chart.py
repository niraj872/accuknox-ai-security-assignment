from pathlib import Path
from typing import Any
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import requests

API_URL = "http://127.0.0.1:8000/students"
OUTPUT_PATH = Path(__file__).parent / "outputs" / "student_average_scores.png"

def fetch_students(api_url: str = API_URL) -> list[dict[str, Any]]:
    response = requests.get(api_url, timeout=10)
    response.raise_for_status()
    payload = response.json()
    if not isinstance(payload, dict) or not isinstance(payload.get("students"), list):
        raise ValueError("Expected JSON object containing students list")
    students = payload["students"]
    for student in students:
        if not isinstance(student, dict) or not student.get("name"):
            raise ValueError("Each student needs a name")
        scores = student.get("scores")
        if not isinstance(scores, dict) or not scores:
            raise ValueError(f"Missing scores for {student.get('name')}")
        if any(not isinstance(v, (int,float)) or not 0 <= v <= 100 for v in scores.values()):
            raise ValueError(f"Invalid score for {student['name']}")
    return students

def calculate_averages(students: list[dict[str, Any]]) -> pd.DataFrame:
    return pd.DataFrame([{"student": s["name"],
        "average_score": round(sum(s["scores"].values()) / len(s["scores"]), 2)}
        for s in students], columns=["student","average_score"])

def create_chart(averages: pd.DataFrame, output_path: Path = OUTPUT_PATH) -> Path:
    if averages.empty:
        raise ValueError("Cannot chart an empty dataset")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(9,5))
    bars = ax.bar(averages["student"], averages["average_score"])
    ax.set(title="Average Test Score by Student", xlabel="Student",
           ylabel="Average score (%)", ylim=(0,100))
    ax.grid(axis="y", linestyle="--", alpha=.35)
    ax.bar_label(bars, fmt="%.1f")
    fig.tight_layout()
    fig.savefig(output_path, dpi=160)
    plt.close(fig)
    return output_path

def main():
    try:
        averages = calculate_averages(fetch_students())
        print(averages.to_string(index=False))
        print("Chart saved:", create_chart(averages))
    except (requests.RequestException, ValueError) as exc:
        raise SystemExit(f"Task 2 failed: {exc}") from exc

if __name__ == "__main__":
    main()
