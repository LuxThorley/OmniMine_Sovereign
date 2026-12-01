# OmniMine Sovereign \u2014 Private Local Web Application with Open Source ASIC Integration

Private/personal browser-based lattice mining orchestrator.  
Runs entirely on your local machine. Not for public deployment.

## Open Source ASIC Integration

Incorporates guidance and ready-to-use configuration for the most apposite free open-source Bitcoin mining path:

- **Bitaxe** open-source hardware (CERN-OHL-S-2.0) + **AxeOS / ESP-Miner** firmware (GPL-3.0)
- Direct Stratum pool configuration generators for Braiins, Foundry, ViaBTC and solo options
- Local ASIC status query (AxeOS API)
- Realistic profitability based on current hashprice (~$0.026/TH/day)

Physical open-source ASIC hardware is required for actual Bitcoin mining. Software alone cannot produce profitable hashrate.

## Immediate Use

1. Ensure Python 3.8+ is installed.
2. `pip install -r requirements.txt`
3. `streamlit run app.py`
4. Browser opens at `http://localhost:8501`

Enter your Malcolm token and BTC wallet in the sidebar. Use the **Open Source ASIC & Pool** tab for ready-to-copy pool settings.

## Reality Alignment

Maximum realistic profitability comes from low-cost electricity + efficient open-source ASICs (Bitaxe class or better Antminer with Braiins OS) pointed at a low-fee pool with auto-payout. No setup guarantees lucrative yields without these physical conditions.

Private use only. Not financial advice.
