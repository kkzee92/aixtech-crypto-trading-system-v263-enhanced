# Zero-Trust Cyber & Data Security Architecture (v263)

## Core Principles

- **Never trust, always verify**: All inputs (market data, agent outputs, user configs) are validated.
- **Least privilege**: API keys (if any) are trade-only, never withdraw. Agents receive redacted snapshots only.
- **Defense in depth**: Multiple independent gates (anomaly, risk, kill switches, Keltner/OFI/Donchian/HMA/Volume Osc/Elder Ray/AO/ROC filters).
- **Immutable audit**: HMAC-chained logs with correlation IDs for forensics.
- **AI-agent harness**: Isolation, redaction, structured validation, and context minimization (building on zeekiankok92 patterns).

## Components

- `ContextRedactor`: Strips API keys, secrets, AWS keys, wallet addresses, JWTs, Discord/Telegram/Slack tokens, GitHub PATs, private keys, HSM references, additional cloud provider patterns (e.g., GCP, Azure), and sensitive patterns (expanded in v263).
- `AuditLogger`: Append-only chaining with SHA-256 HMAC-style integrity and version metadata.
- `RiskGate`: Deterministic, non-bypassable checks including ADX, Stochastic, OFI, CVD, Keltner position, Donchian breakout, HMA direction, Volume Oscillator, Elder Ray power, AO, ROC, CCI, MFI, liquidity, anomaly.
- Rate-limit and circuit-breaker stubs on external feeds.
- Encryption-at-rest recommendations for state stores.

## Operational Checklist

- Rotate secrets regularly.
- Scan dependencies and secrets in CI.
- Test kill switches.
- Monitor anomaly scores, order-flow imbalances, Donchian breakouts, HMA alignment, Volume Osc, Elder Ray powers, AO crossovers, ROC velocity, and audit integrity.
- Use paper/testnet only.
