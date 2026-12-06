# free signals: https://194-242-56-10.sslip.io/m/gh
"""Pick and stress-test the INJ candidate (same analysis as ETH and BTC)."""

import analyze_eth_full_research as analysis
import run_inj_full_research  # noqa: F401  (sets SYMBOL and RESULT_DIR)

if __name__ == "__main__":
    analysis.main()
