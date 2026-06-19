"""
data_loader.py - loads and validates student performance data.

part of: Master Plan for ML Job - Phase 3 Project 1
"""

import logging
import pandas as pd
from pathlib import Path
from typing import Optional, Tuple
from src.config import config

logger = logging.getLogger(__name__)


class StudentDataLoader:
    """ Loads and validates student dataset against schema."""
    
    REQUIRED_COLUMNS = [
        'student_id', 'attendance_pct', 'avg_score',
        'late_submissions', 'at_risk'
    ]
    
    def __init__(self, data_path: Optional[Path] = None) -> None:
        self.data_path = data_path or (
            config.paths.data_raw / "students.csv"
        )
        self.df_: Optional[pd.DataFrame] = None
    def load(self) -> bool:
        """Load CSV and validate schema. Returns success status."""
        if not self.data_path.exists():
            logger.error(f"Data file not found: {self.data_path}")
            return False
        
        logger.info(f"loading data from: {self.data_path}")
        self.df_ = pd.read_csv(self.data_path)
        logger.info(f"Loaded {len(self.df_)} rows")
        
        missing_cols = [
            c for c in self.REQUIRED_COLUMNS
            if c not in self.df_.columns
        ]
        if missing_cols:
            logger.error(f"Missing columns: {missing_cols}")
            return False
        
        return True
    
    def get_features_and_target(
        self
    ) -> Tuple[pd.DataFrame, pd.Series]:
        """Split loaded data into features and target."""
        if self.df_ is None:
            raise RuntimeError("Call load() first")
        
        feature_cols = [
            c for c in self.df_columns
            if c not in (config.data.target_column, config.data.student_id_column)
        ]
        X = self.df_[feature_cols]
        y = self.df_[config.data.target_column]
        return X, y
    