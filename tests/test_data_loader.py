"""Tests for StudentDataLoader."""

import pandas as pd
from pathlib import Path
from src.data_loader import StudentDataLoader


def test_loader_detects_missing file(tmp_path):
    loader = StudentDataLoader(data_path=tmp_path / "missing.csv")
    assert loader.load() is False
    
    
def test_loader_loads_valid_csv(tmp_path):
    sample = pd.DataFrame({
        'student_id': [1, 2],
        'attendance_pct': [80, 60],
        'avg_score': [70, 50],
        'late_submissions': [1, 5],
        'at_risk': [0,1]
    })
    csv_path = tmp_path / "students.csv"
    sample.to_csv(csv_path, index=False)
    
    loader = StudentDataLoader(data_path=csv_path)
    assert loader.load() is True
    assert len(loader.df_) == 2