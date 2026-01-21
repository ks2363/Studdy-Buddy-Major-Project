# core/interaction_logger.py
"""
Logs interactions for offline analysis and research evaluation.
"""

import csv
from datetime import datetime
import os

LOG_FILE = "interaction_logs.csv"

def log_interaction(mode, learner_context, strategy):
    file_exists = os.path.isfile(LOG_FILE)

    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow([
                "timestamp", "mode", "level", "score", "strategy"
            ])

        writer.writerow([
            datetime.now().isoformat(),
            mode,
            learner_context["level"],
            learner_context["score"],
            strategy
        ])
