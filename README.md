# OmniMine Sovereign — Private Local Web Application with Open Source ASIC Integration

Private/personal browser-based lattice mining orchestrator.  
Runs entirely on your local machine. Not for public deployment.  
**Fully cross-OS compatible** — desktop, Android and iOS via browser or standalone PWA.

## Enhanced Features (Yield Maximisation Path)

- Live network data pull (mempool.space hashrate & difficulty, 5-minute cache)
- Colour-coded profitability alerts (profitable / marginal / loss)
- Explicit break-even electricity calculator
- Days-to-payout-threshold estimator
- Multi-Bitaxe local monitor (multiple IPs)
- Ideal Braiins Pool Stratum V1 + V2 configuration generator (with authority key)
- Operational recommendations panel focused on electricity, efficiency, uptime and Lightning payouts
- Malcolm AI strategy oracle integration
- Mobile-optimised Streamlit UI + standalone offline-capable HTML PWA
- GitHub Pages deployment workflow for fully online static access

## Open Source ASIC Integration

Orchestrates the free open-source Bitcoin mining path:

- **Bitaxe** open-source hardware + **AxeOS / ESP-Miner** firmware
- Ready-to-copy Stratum V1 and V2 settings for Braiins Pool
- Local AxeOS status query across multiple devices
- Realistic profitability aligned with current hashprice (~$0.026–0.027/TH/day)

Physical open-source ASIC hardware is required for actual Bitcoin mining. Software alone cannot produce profitable hashrate.

## Immediate Use (Desktop / Laptop)

1. Ensure Python 3.8+ is installed.
2. `pip install -r requirements.txt`
3. `streamlit run app.py`
4. Browser opens at `http://localhost:8501`

## Mobile Use (Android & iOS)

### Option A — Same Wi-Fi access to the Streamlit app
1. Run `streamlit run app.py` on a computer on your local network.
2. Note the local IP shown in the terminal (e.g. `http://192.168.1.50:8501`).
3. Open that URL in the mobile browser (Safari on iOS, Chrome on Android).
4. The UI is touch-optimised with larger controls and responsive layout.

### Option B — Fully portable standalone PWA (no server required)
1. Transfer or open `omnimine_mobile.html` on the device (AirDrop, email, local file, or serve the folder).
2. In the browser menu choose **Add to Home Screen** (iOS Safari) or **Install App** / **Add to Home screen** (Android Chrome).
3. The app launches in standalone mode, works offline for core lattice calculations and Braiins config generation, and is fully touch-optimised.

## Online GitHub Pages Deployment

A GitHub Actions workflow (`.github/workflows/pages.yml`) deploys the static OmniMine mobile app to GitHub Pages.

**Expected URL** (once enabled):  
https://luxthorley.github.io/OmniMine_Sovereign/

### Enable GitHub Pages (one-time)
1. Go to the repository → **Settings** → **Pages**.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. The workflow runs automatically on push to `main` (or can be triggered manually).

**Important note on privacy**:  
GitHub Pages sites are publicly accessible on the internet even if the repository is private (on plans that allow Pages from private repos). On the free plan the repository must be public for Pages to work. The Streamlit Python app remains local-only; only the static HTML lattice/config tool is published.

Enter Braiins username, electricity cost and wallet. Use the **Braiins** tab and **Yield** tab.

## Maximised Yield Recommendations

1. Target electricity ≤ $0.06/kWh (dominant margin driver).
2. Use efficient Bitaxe Gamma or multi-chip open-source boards; scale horizontally.
3. Apply the generated Stratum V2 config and set Lightning payout rules in Braiins for lowest threshold and zero fee.
4. Maintain 24/7 uptime; monitor via the Multi-Miner tab and Braiins dashboard.
5. Prefer Lightning payouts to avoid on-chain fees on small balances.

Private use only. Not financial advice. Profitability depends on hardware, power cost and network conditions.
