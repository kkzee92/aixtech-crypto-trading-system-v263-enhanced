"""Paper-mode entry point for the v263 trading information system."""

import argparse
from src.strategies.btc_trend import BTCTrendStrategy
from src.strategies.eth_trend import ETHTrendStrategy
from src.strategies.alts_momentum import AltsMomentumStrategy
from src.strategies.defi_narrative import DeFiNarrativeStrategy
from src.risk.gate import RiskGate
from src.security.audit import AuditLogger
from src.security.redactor import ContextRedactor


STRATEGIES = {
    "btc_trend": BTCTrendStrategy,
    "eth_trend": ETHTrendStrategy,
    "alts_momentum": AltsMomentumStrategy,
    "defi_narrative": DeFiNarrativeStrategy,
}


def main():
    parser = argparse.ArgumentParser(description="v263 Paper Crypto Trading Info System")
    parser.add_argument("--mode", default="paper", choices=["paper"])
    parser.add_argument("--strategy", default="btc_trend", choices=list(STRATEGIES.keys()))
    args = parser.parse_args()

    print(f"Starting paper mode with strategy: {args.strategy}")
    print("This is an educational/research framework only. No live trading.")

    strategy_cls = STRATEGIES[args.strategy]
    strategy = strategy_cls()
    risk_gate = RiskGate()
    audit = AuditLogger()
    redactor = ContextRedactor()

    # Example simulated snapshot (in real use, replace with live/paper data feed)
    sample_snapshot = {
        "close": 95000,
        "ema20": 94500,
        "ema50": 93000,
        "ema200": 85000,
        "rsi": 62,
        "stoch_rsi": 0.68,
        "macd_hist": 120,
        "atr": 1800,
        "bb_deviation": 0.4,
        "volume_ratio": 1.15,
        "obv_trend": 1.05,
        "force_index": 1.2,
        "vwap": 94200,
        "supertrend_bullish": True,
        "adx": 28.5,
        "ichimoku_bullish": True,
        "cci": 85.0,
        "williams_r": -35.0,
        "mfi": 58.0,
        "cmf": 0.15,
        "aroon_osc": 45.0,
        "rsi_divergence": 0.1,
        "volume_profile_poc": 94000,
        "smi": 25.0,
        "tsi": 18.5,
        "cvd": 1.08,
        "stoch_k": 62.0,
        "stoch_d": 55.0,
        "ofi": 0.12,
        "keltner_position": 0.55,
        "donchian_breakout": 0.6,
        "psar_bullish": True,
        "hma_bullish": True,
        "volume_osc": 0.18,
        "elder_bull": 120.0,
        "elder_bear": -80.0,
        "ao": 45.0,  # Awesome Oscillator proxy
        "roc": 2.5,  # Rate of Change proxy
        "ad_line": 1.12,  # Accumulation/Distribution proxy
        "anomaly_score": 0.12,
        "regime": "trending",
        "funding_rate": 0.0001,
        "eth_btc_relative": 1.02,
        "relative_strength_btc": 1.08,
        "liquidity_usd": 2_000_000,
        "tvl_change": 0.03,
    }

    # Demonstrate redaction for agent contexts
    redacted = redactor.redact(sample_snapshot)
    print(f"Redacted snapshot keys: {list(redacted.keys())}")

    signal = strategy.generate_signal(sample_snapshot)
    print(f"Signal: {signal}")

    portfolio_state = {"current_heat": 0.05, "daily_pnl_pct": -0.005}
    market_context = {
        "anomaly_score": sample_snapshot["anomaly_score"],
        "atr_pct": 0.019,
        "liquidity_usd": sample_snapshot["liquidity_usd"],
        "bb_width": 0.025,
        "adx": sample_snapshot["adx"],
        "ichimoku_bullish": sample_snapshot["ichimoku_bullish"],
        "cci": sample_snapshot["cci"],
        "williams_r": sample_snapshot["williams_r"],
        "mfi": sample_snapshot["mfi"],
        "cmf": sample_snapshot["cmf"],
        "aroon_osc": sample_snapshot["aroon_osc"],
        "rsi_divergence": sample_snapshot["rsi_divergence"],
        "smi": sample_snapshot["smi"],
        "tsi": sample_snapshot["tsi"],
        "cvd": sample_snapshot["cvd"],
        "stoch_k": sample_snapshot["stoch_k"],
        "ofi": sample_snapshot["ofi"],
        "keltner_position": sample_snapshot["keltner_position"],
        "donchian_breakout": sample_snapshot["donchian_breakout"],
        "psar_bullish": sample_snapshot["psar_bullish"],
        "hma_bullish": sample_snapshot["hma_bullish"],
        "volume_osc": sample_snapshot["volume_osc"],
        "elder_bull": sample_snapshot["elder_bull"],
        "elder_bear": sample_snapshot["elder_bear"],
        "ao": sample_snapshot["ao"],
        "roc": sample_snapshot["roc"],
        "ad_line": sample_snapshot["ad_line"],
    }

    approved, reasons = risk_gate.evaluate(signal, portfolio_state, market_context)
    print(f"Risk Gate Approved: {approved}")
    if reasons:
        print(f"Reasons: {reasons}")

    audit_entry = audit.log_event("signal_evaluated", {"signal": signal, "approved": approved, "reasons": reasons, "correlation_id": "demo-v263"})
    print(f"Audit entry hash: {audit_entry['hash'][:16]}...")

    print("Paper simulation complete. Review docs/ for full architecture and security guidance.")


if __name__ == "__main__":
    main()
