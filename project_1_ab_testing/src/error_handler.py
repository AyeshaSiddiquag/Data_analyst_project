import logging
import traceback
from typing import Optional, Dict, Any
from datetime import datetime
import json
from pathlib import Path

class ErrorAnalyzer:
    def __init__(self, log_dir: str = "reports"):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)
        self.errors = []
        self.warnings = []
        self.setup_logging()

    def setup_logging(self):
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(self.log_dir / f"error_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)

    def log_error(self, error_type: str, error_msg: str, context: Dict[str, Any] = None,
                  severity: str = "ERROR"):
        error_record = {
            "timestamp": datetime.now().isoformat(),
            "error_type": error_type,
            "message": error_msg,
            "context": context or {},
            "severity": severity,
            "traceback": traceback.format_exc()
        }
        self.errors.append(error_record)

        if severity == "ERROR":
            self.logger.error(f"{error_type}: {error_msg}")
        elif severity == "WARNING":
            self.logger.warning(f"{error_type}: {error_msg}")

        return error_record

    def generate_error_report(self, filename: str = "error_analysis.json"):
        report = {
            "total_errors": len(self.errors),
            "total_warnings": len(self.warnings),
            "errors_by_type": self._group_by_type(),
            "errors_by_severity": self._group_by_severity(),
            "detailed_errors": self.errors,
            "timestamp": datetime.now().isoformat()
        }

        filepath = self.log_dir / filename
        with open(filepath, 'w') as f:
            json.dump(report, f, indent=2, default=str)

        self.logger.info(f"Error report generated: {filepath}")
        return report

    def _group_by_type(self) -> Dict[str, int]:
        grouped = {}
        for error in self.errors:
            error_type = error['error_type']
            grouped[error_type] = grouped.get(error_type, 0) + 1
        return grouped

    def _group_by_severity(self) -> Dict[str, int]:
        grouped = {}
        for error in self.errors:
            severity = error['severity']
            grouped[severity] = grouped.get(severity, 0) + 1
        return grouped

    def has_critical_errors(self) -> bool:
        return any(e['severity'] == 'ERROR' for e in self.errors)
