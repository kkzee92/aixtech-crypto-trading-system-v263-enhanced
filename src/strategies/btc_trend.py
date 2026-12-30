"""BTC multi-horizon adaptive trend strategy (v263)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class BTCTrendStrategy(BaseStrategy):
    """Conservative multi-factor trend following for Bitcoin with regime-adaptive weights, Donchian, PSAR, HMA, Volume Osc, Elder Ray, AO, ROC, A/D."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        close = market_snapshot.get("close", 0)
        ema20 = market_snapshot.get("ema20", close)
        ema50 = market_snapshot.get("ema50", close)
        ema200 = market_snapshot.get("ema200", close)
        rsi = market_snapshot.get("rsi", 50)
        stoch_rsi = market_snapshot.get("stoch_rsi", 0.5)
        macd_hist = market_snapshot.get("macd_hist", 0)
        adx = market_snapshot.get("adx", 20)
        cci = market_snapshot.get("cci", 0)
        williams_r = market_snapshot.get("williams_r", -50)
        mfi = market_snapshot.get("mfi", 50)
        cmf = market_snapshot.get("cmf", 0)
        aroon_osc = market_snapshot.get("aroon_osc", 0)
        rsi_div = market_snapshot.get("rsi_divergence", 0)
        vol_poc = market_snapshot.get("volume_profile_poc", close)
        smi = market_snapshot.get("smi", 0)
        tsi = market_snapshot.get("tsi", 0)
        cvd = market_snapshot.get("cvd", 1.0)
        stoch_k = market_snapshot.get("stoch_k", 50)
        stoch_d = market_snapshot.get("stoch_d", 50)
        ofi = market_snapshot.get("ofi", 0.0)
        keltner_pos = market_snapshot.get("keltner_position", 0.5)
        donchian_break = market_snapshot.get("donchian_breakout", 0.5)
        psar_bull = market_snapshot.get("psar_bullish", False)
        hma_bull = market_snapshot.get("hma_bullish", False)
        vol_osc = market_snapshot.get("volume_osc", 0.0)
        elder_bull = market_snapshot.get("elder_bull", 0.0)
        elder_bear = market_snapshot.get("elder_bear", 0.0)
        ao = market_snapshot.get("ao", 0.0)
        roc = market_snapshot.get("roc", 0.0)
        ad_line = market_snapshot.get("ad_line", 1.0)
        supertrend = market_snapshot.get("supertrend_bullish", False)
        ichimoku = market_snapshot.get("ichimoku_bullish", False)
        anomaly = market_snapshot.get("anomaly_score", 0)
        regime = market_snapshot.get("regime", "unknown")

        # Multi-horizon alignment with Donchian/PSAR/Keltner/HMA/VolOsc/Elder Ray/AO/ROC/A-D
        trend_aligned = (ema20 > ema50 > ema200 and supertrend and ichimoku and cmf > 0
                         and aroon_osc > 20 and rsi_div >= 0 and smi > 0 and tsi > 0
                         and cvd > 1.0 and stoch_k > stoch_d and ofi > 0.05
                         and keltner_pos < 0.75 and donchian_break > 0.4 and psar_bull and hma_bull and vol_osc > 0.05
                         and elder_bull > 50 and elder_bear > -100
                         and ao > 0 and roc > 0 and ad_line > 1.0)
        momentum_ok = (40 < rsi < 75 and 0.3 < stoch_rsi < 0.8 and macd_hist > 0
                       and 30 < mfi < 70 and smi > -20 and tsi > -15 and 20 < stoch_k < 80
                       and ao > -10 and roc > -1)
        strength_ok = adx > 22 and -100 < cci < 150 and williams_r < -20
        near_poc = abs(close - vol_poc) / close < 0.015

        confidence = 0.0
        action = "hold"
        size_hint = 0.0
        rationale = "No strong confluence."

        if trend_aligned and momentum_ok and strength_ok and anomaly < 0.2 and near_poc:
            action = "buy"
            base_conf = 0.45 + (adx - 20) / 130 + (cci / 260) + (mfi - 50) / 260 + (cmf * 0.35)
            base_conf += (aroon_osc / 260) + (rsi_div * 0.22) + (smi / 260) + (tsi / 190)
            base_conf += ((cvd - 1.0) * 0.32) + ((stoch_k - stoch_d) / 220) + (ofi * 0.75)
            base_conf += ((0.6 - keltner_pos) * 0.3) + (donchian_break * 0.25) + (0.1 if psar_bull else 0)
            base_conf += (0.08 if hma_bull else 0) + (vol_osc * 0.4) + (elder_bull / 1000) + (elder_bear / 2000)
            base_conf += (ao / 200) + (roc / 50) + ((ad_line - 1.0) * 0.4)

            if regime == "ranging":
                base_conf *= 0.55
            elif regime == "volatile":
                base_conf *= 0.65
            elif regime == "trending":
                base_conf *= 1.08

            confidence = min(0.95, max(0.0, base_conf))
            size_hint = 0.028 if regime == "trending" else 0.009
            rationale = "Multi-horizon trend alignment with ADX/Ichimoku/Stochastic/OFI/CVD/Keltner/Donchian/PSAR/HMA/VolOsc/Elder Ray/AO/ROC/A-D and regime-adaptive weights."
        elif rsi > 80 or williams_r > -10 or mfi > 80 or cmf < -0.1 or rsi_div < -0.2 or smi < -40 or tsi < -30 or cvd < 0.9 or stoch_k > 85 or ofi < -0.1 or keltner_pos > 0.85 or donchian_break < 0.2 or not psar_bull or not hma_bull or vol_osc < -0.1 or elder_bull < 0 or elder_bear < -150 or ao < -20 or roc < -3 or ad_line < 0.9:
            action = "sell"
            confidence = 0.72
            size_hint = 0.015
            rationale = "Overbought conditions, negative flow, bearish divergence, or weak Donchian/PSAR/HMA/VolOsc/Elder Ray/AO/ROC/A-D confirmation."

        return {
            "action": action,
            "confidence": round(confidence, 3),
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {
                "trend_aligned": trend_aligned,
                "adx": adx,
                "stoch_k": stoch_k,
                "ofi": ofi,
                "cvd": cvd,
                "keltner_position": keltner_pos,
                "donchian_breakout": donchian_break,
                "psar_bullish": psar_bull,
                "hma_bullish": hma_bull,
                "volume_osc": vol_osc,
                "elder_bull": elder_bull,
                "elder_bear": elder_bear,
                "ao": ao,
                "roc": roc,
                "ad_line": ad_line,
                "near_poc": near_poc,
                "regime": regime,
                "version": "v263",
            },
        }
