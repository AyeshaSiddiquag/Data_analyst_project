import sys
from pathlib import Path
import logging
from .error_handler import ErrorAnalyzer
from .data_generator import ABTestDataGenerator
from .ab_analysis import ABTestAnalyzer

def main():
    """Main pipeline for A/B testing project."""
    error_analyzer = ErrorAnalyzer("reports")

    try:
        logging.info("Starting A/B Testing Pipeline")

        # Generate data
        generator = ABTestDataGenerator(error_analyzer)
        df = generator.generate_ab_test_data(n_records=50000)
        generator.save_data(df, "data/ab_test_data.csv")

        # Analyze
        analyzer = ABTestAnalyzer(error_analyzer)
        conversion_results = analyzer.analyze_conversion_rate(df)
        revenue_results = analyzer.analyze_revenue(df)
        power_results = analyzer.power_analysis(baseline_cr=0.08, treatment_cr=0.12)

        logging.info("Pipeline completed successfully")

        # Generate error report
        error_analyzer.generate_error_report()

        return analyzer.get_results_summary()

    except Exception as e:
        error_analyzer.log_error("Pipeline", str(e))
        error_analyzer.generate_error_report()
        raise

if __name__ == "__main__":
    main()
