# OmniMine Sovereign \u2014 Private Local Web Application with Open Source ASIC Integration

Private/personal browser-based lattice mining orchestrator.  
Runs entirely on your local machine. Not for public deployment.

## Enhanced Features (Yield Maximisation Path)

- Live network data pull (mempool.space hashrate & difficulty, 5-minute cache)
- Colour-coded profitability alerts (profitable / marginal / loss)
- Explicit break-even electricity calculator
- Days-to-payout-threshold estimator
- Multi-Bitaxe local monitor (multiple IPs)
- Ideal Braiins Pool Stratum V1 + V2 configuration generator (with authority key)
- Operational recommendations panel focused on electricity, efficiency, uptime and Lightning payouts
- Malcolm AI strategy oracle integration

## Open Source ASIC Integration

Orchestrates the free open-source Bitcoin mining path:

- **Bitaxe** open-source hardware + **AxeOS / ESP-Miner** firmware
- Ready-to-copy Stratum V1 and V2 settings for Braiins Pool
- Local AxeOS status query across multiple devices
- Realistic profitability aligned with current hashprice (~$0.026\u20130.027/TH/day)

Physical open-source ASIC hardware is required for actual Bitcoin mining. Software alone cannot produce profitable hashrate.

## Immediate Use

1. Ensure Python 3.8+ is installed.
2. `pip install -r requirements.txt`
3. `streamlit run app.py`
4. Browser opens at `http://localhost:8501`

Enter Braiins username, electricity cost and wallet in the sidebar. Use the **Braiins Pool Stack** and **Yield Optimiser** tabs.

## Maximised Yield Recommendations

1. Target electricity \u2264 $0.06/kWh (dominant margin driver).
2. Use efficient Bitaxe Gamma or multi-chip open-source boards; scale horizontally.
3. Apply the generated Stratum V2 config and set Lightning payout rules in Braiins for lowest threshold and zero fee.
4. Maintain 24/7 uptime; monitor via the Multi-Miner tab and Braiins dashboard.
5. Prefer Lightning payouts to avoid on-chain fees on small balances.

Private use only. Not financial advice. Profitability depends on hardware, power cost and network conditions.
