import pandas as pd
import numpy as np
from scipy import stats
from typing import Dict, Tuple, Optional
import logging
from .error_handler import ErrorAnalyzer

class ABTestAnalyzer:
    def __init__(self, error_analyzer: ErrorAnalyzer = None):
        self.error_analyzer = error_analyzer or ErrorAnalyzer()
        self.logger = logging.getLogger(__name__)
        self.results = {}

    def analyze_conversion_rate(self, df: pd.DataFrame, alpha: float = 0.05) -> Dict:
        """Perform chi-square test on conversion rates."""
        try:
            if df.empty:
                raise ValueError("DataFrame is empty")

            if alpha <= 0 or alpha >= 1:
                raise ValueError(f"alpha must be between 0 and 1, got {alpha}")

            # Create contingency table
            contingency_table = pd.crosstab(df['variant'], df['converted'])

            if contingency_table.shape != (2, 2):
                self.error_analyzer.log_error("Analysis",
                    f"Expected 2x2 contingency table, got {contingency_table.shape}",
                    severity="WARNING")

            # Chi-square test
            chi2, p_value, dof, expected = stats.chi2_contingency(contingency_table)

            # Calculate conversion rates
            control_cr = contingency_table.loc['control', 1] / contingency_table.loc['control'].sum()
            treatment_cr = contingency_table.loc['treatment', 1] / contingency_table.loc['treatment'].sum()

            # Confidence intervals
            control_ci = self._wilson_ci(contingency_table.loc['control', 1],
                                        contingency_table.loc['control'].sum(), alpha)
            treatment_ci = self._wilson_ci(contingency_table.loc['treatment', 1],
                                          contingency_table.loc['treatment'].sum(), alpha)

            result = {
                'control_cr': control_cr,
                'treatment_cr': treatment_cr,
                'uplift': (treatment_cr - control_cr) / control_cr * 100,
                'p_value': p_value,
                'significant': p_value < alpha,
                'chi2': chi2,
                'control_ci': control_ci,
                'treatment_ci': treatment_ci,
                'contingency_table': contingency_table.to_dict()
            }

            self.results['conversion_analysis'] = result
            return result

        except Exception as e:
            self.error_analyzer.log_error("ConversionAnalysis", str(e))
            raise

    def analyze_revenue(self, df: pd.DataFrame, alpha: float = 0.05) -> Dict:
        """Perform t-test on revenue."""
        try:
            control_revenue = df[df['variant'] == 'control']['revenue'].dropna()
            treatment_revenue = df[df['variant'] == 'treatment']['revenue'].dropna()

            if len(control_revenue) < 2 or len(treatment_revenue) < 2:
                raise ValueError("Insufficient data for t-test")

            # Welch's t-test (doesn't assume equal variances)
            t_stat, p_value = stats.ttest_ind(treatment_revenue, control_revenue, equal_var=False)

            result = {
                'control_mean': control_revenue.mean(),
                'treatment_mean': treatment_revenue.mean(),
                'control_std': control_revenue.std(),
                'treatment_std': treatment_revenue.std(),
                'uplift': (treatment_revenue.mean() - control_revenue.mean()) / control_revenue.mean() * 100,
                't_statistic': t_stat,
                'p_value': p_value,
                'significant': p_value < alpha,
                'effect_size': (treatment_revenue.mean() - control_revenue.mean()) / np.sqrt(
                    ((len(treatment_revenue)-1)*treatment_revenue.std()**2 +
                     (len(control_revenue)-1)*control_revenue.std()**2) /
                    (len(treatment_revenue) + len(control_revenue) - 2))
            }

            self.results['revenue_analysis'] = result
            return result

        except Exception as e:
            self.error_analyzer.log_error("RevenueAnalysis", str(e))
            raise

    def power_analysis(self, baseline_cr: float, treatment_cr: float, alpha: float = 0.05,
                       power: float = 0.8) -> Dict:
        """Calculate required sample size for desired power."""
        try:
            if not (0 < baseline_cr < 1 and 0 < treatment_cr < 1):
                raise ValueError(f"Conversion rates must be between 0 and 1")

            if not (0 < alpha < 1 and 0 < power < 1):
                raise ValueError("alpha and power must be between 0 and 1")

            # Effect size (Cohen's h)
            h = 2 * (np.arcsin(np.sqrt(treatment_cr)) - np.arcsin(np.sqrt(baseline_cr)))

            # Z-scores
            z_alpha = stats.norm.ppf(1 - alpha/2)
            z_beta = stats.norm.ppf(power)

            # Sample size per group
            n_per_group = ((z_alpha + z_beta)**2 * 2) / (h**2)

            result = {
                'baseline_cr': baseline_cr,
                'treatment_cr': treatment_cr,
                'effect_size_cohens_h': h,
                'sample_size_per_group': int(np.ceil(n_per_group)),
                'total_sample_size': int(np.ceil(n_per_group * 2)),
                'alpha': alpha,
                'power': power
            }

            self.results['power_analysis'] = result
            return result

        except Exception as e:
            self.error_analyzer.log_error("PowerAnalysis", str(e))
            raise

    def _wilson_ci(self, successes: int, trials: int, alpha: float = 0.05) -> Tuple[float, float]:
        """Calculate Wilson confidence interval for proportion."""
        try:
            if successes > trials or successes < 0:
                raise ValueError(f"Invalid successes/trials: {successes}/{trials}")

            p_hat = successes / trials
            z = stats.norm.ppf(1 - alpha/2)

            denominator = 1 + z**2 / trials
            center = (p_hat + z**2 / (2*trials)) / denominator
            margin = z * np.sqrt(p_hat * (1 - p_hat) / trials + z**2 / (4*trials**2)) / denominator

            return (max(0, center - margin), min(1, center + margin))

        except Exception as e:
            self.error_analyzer.log_error("ConfidenceInterval", str(e))
            raise

    def get_results_summary(self) -> Dict:
        """Return summary of all analyses."""
        return self.results
