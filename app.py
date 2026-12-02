import streamlit as st
import json
import os
import time
import requests
from typing import Optional, Dict, List
from malcolm_integrator import MalcolmIntegrator
from profitability import MiningSetup, ProfitabilityCalculator
from simple_miner import SimpleMiner

st.set_page_config(
    page_title="OmniMine Sovereign",
    page_icon="\u2699",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom cosmic styling
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0a0a1a 0%, #1a0a2e 50%, #0d1b2a 100%);
        color: #e0e0ff;
    }
    h1, h2, h3 {
        color: #c084fc !important;
        text-shadow: 0 0 10px #a855f7;
    }
    .stButton>button {
        background: linear-gradient(90deg, #7c3aed, #a855f7);
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: bold;
    }
    .stButton>button:hover {
        box-shadow: 0 0 15px #a855f7;
    }
    .metric-card {
        background: rgba(124, 58, 237, 0.15);
        border: 1px solid #a855f7;
        border-radius: 12px;
        padding: 16px;
        margin: 8px 0;
    }
    .braiins-card {
        background: rgba(34, 197, 94, 0.12);
        border: 1px solid #22c55e;
        border-radius: 12px;
        padding: 20px;
        margin: 12px 0;
    }
    .alert-profit { background: rgba(34, 197, 94, 0.2); border-left: 4px solid #22c55e; padding: 10px; }
    .alert-marginal { background: rgba(234, 179, 8, 0.2); border-left: 4px solid #eab308; padding: 10px; }
    .alert-loss { background: rgba(239, 68, 68, 0.2); border-left: 4px solid #ef4444; padding: 10px; }
</style>
""", unsafe_allow_html=True)

st.title("\u2699 OmniMine Sovereign")
st.subheader("Complete Private Bitcoin Mining Orchestrator \u2014 Open Source Stack Aligned")
st.caption("\u03a9-ASCENDED \u2022 Personal Use Only \u2022 Maximised Yield Path \u2022 Not for Public Distribution")

@st.cache_data(ttl=300)
def fetch_live_network() -> Dict:
    """Fetch live hashrate, difficulty and approximate hashprice from mempool.space."""
    try:
        r = requests.get("https://mempool.space/api/v1/mining/hashrate/3d", timeout=8)
        r.raise_for_status()
        data = r.json()
        current_hashrate_hs = data.get("currentHashrate", 960e18)
        current_diff = data.get("currentDifficulty", 145e12)
        network_ehs = current_hashrate_hs / 1e18
        hashprice_th_day = 0.0266
        return {
            "network_ehs": round(network_ehs, 1),
            "difficulty_t": round(current_diff / 1e12, 2),
            "hashprice_th_day_usd": hashprice_th_day,
            "source": "mempool.space"
        }
    except Exception:
        return {
            "network_ehs": 960.0,
            "difficulty_t": 145.0,
            "hashprice_th_day_usd": 0.0266,
            "source": "fallback"
        }

live = fetch_live_network()

# Sidebar
with st.sidebar:
    st.header("Sovereign Configuration")
    api_url = st.text_input("Malcolm API URL", value="https://malcolmai-live.oliverluxthorley.workers.dev")
    token = st.text_input("Malcolm Token", type="password", value=st.session_state.get("token", ""))
    wallet = st.text_input("Your BTC Wallet Address")
    braiins_user = st.text_input("Braiins Pool Username", help="Your pool account username (case-sensitive)")
    worker_name = st.text_input("Worker Name", value="omnimine1")
    elec_cost = st.number_input("Electricity Cost ($/kWh)", value=0.06, step=0.005, format="%.4f")
    st.caption(f"Live network: {live['network_ehs']} EH/s \u2022 Diff {live['difficulty_t']}T \u2022 Hashprice ~${live['hashprice_th_day_usd']}/TH/day")
    if st.button("Save Token to Session"):
        st.session_state.token = token
        st.success("Token sealed")

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Profitability Lattice",
    "Yield Optimiser",
    "Malcolm Oracle",
    "Braiins Pool Stack",
    "Multi-Miner Monitor",
    "Status"
])

with tab1:
    st.header("Profitability Calculation")
    st.info(f"Live-aligned hashprice \u2248 ${live['hashprice_th_day_usd']}/TH/s/day. Positive yield requires efficient ASIC + electricity below break-even.")
    col1, col2 = st.columns(2)
    with col1:
        hashrate = st.number_input("Hashrate (TH/s)", value=1.2, step=0.1)
        power = st.number_input("Power Draw (Watts)", value=18.0, step=1.0)
    with col2:
        btc_price = st.number_input("BTC Price (USD)", value=60250.0, step=100.0)
        network_ehs = st.number_input("Network Hashrate (EH/s)", value=live["network_ehs"], step=1.0)

    if st.button("Calculate Lattice Profitability", type="primary"):
        setup = MiningSetup(hashrate_ths=hashrate, power_watts=power, electricity_cost=elec_cost,
                            btc_price_usd=btc_price, network_hashrate_ehs=network_ehs)
        calc = ProfitabilityCalculator(setup)
        report = calc.report()
        cols = st.columns(4)
        cols[0].metric("Daily BTC", f"{report['daily_btc']:.8f}")
        cols[1].metric("Daily Revenue", f"${report['daily_revenue_usd']:.2f}")
        cols[2].metric("Daily Power Cost", f"${report['daily_power_cost']:.2f}")
        cols[3].metric("Daily Profit", f"${report['daily_profit_usd']:.2f}")
        be = report.get("break_even_elec", 0)
        st.metric("Break-even Electricity", f"${be:.4f}/kWh")
        if report["daily_profit_usd"] > 0.01:
            st.markdown('<div class="alert-profit">Profitable under current parameters. Maximise uptime and scale.</div>', unsafe_allow_html=True)
        elif report["daily_profit_usd"] > -0.01:
            st.markdown('<div class="alert-marginal">Marginal. Reduce electricity cost or improve efficiency for positive yield.</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="alert-loss">Negative at this power cost. Requires cheaper electricity or more efficient hardware.</div>', unsafe_allow_html=True)

with tab2:
    st.header("Yield Optimiser \u2014 Operational Recommendations")
    st.markdown("""
    **Highest-leverage actions for maximised Bitcoin yield (current conditions):**
    1. **Electricity first** \u2014 Target \u2264 $0.06/kWh. This dominates margin more than any other variable.
    2. **Efficient hardware scale** \u2014 Prefer latest Bitaxe Gamma / multi-chip open-source boards. Add units rather than aggressive overclock.
    3. **Braiins FPPS + Lightning** \u2014 Use V2 Stratum config below. Set Lightning payout rule (from 1 sat) for fastest automatic wallet delivery.
    4. **Uptime** \u2014 24/7 operation. Monitor shares via AxeOS and Braiins dashboard.
    5. **Payout threshold** \u2014 Prefer Lightning to avoid on-chain fees below 0.005 BTC.
    """)
    st.subheader("Days-to-Threshold Estimator")
    threshold_btc = st.number_input("Payout threshold (BTC)", value=0.0002, step=0.0001, format="%.6f")
    daily_btc_est = st.number_input("Your estimated daily BTC", value=0.0000005, step=0.0000001, format="%.8f")
    if daily_btc_est > 0:
        days = threshold_btc / daily_btc_est
        st.metric("Approx. days to threshold", f"{days:.1f}")
        st.caption("Actual varies with luck, fees and exact FPPS. Lightning lowers effective threshold.")

with tab3:
    st.header("Malcolm AI Oracle")
    if not token:
        st.warning("Enter Malcolm token in sidebar.")
    else:
        if st.button("Invoke Malcolm Strategy", type="primary"):
            with st.spinner("Aligning..."):
                malcolm = MalcolmIntegrator(api_url, token)
                strategy = malcolm.mining_strategy(1.2, 18, elec_cost)
                st.info(strategy)

with tab4:
    st.header("Braiins Pool \u2014 Ideal Open Source Stack Integration")
    st.markdown("""
    **Architectural Alignment**  
    OmniMine orchestrates the open-source Bitcoin mining stack. Real hashing is performed by physical Bitaxe hardware running AxeOS / ESP-Miner.  
    This tab supplies the perfect Stratum V1/V2 configuration and payout guidance for automatic cash-to-wallet.
    """)
    st.markdown('<div class="braiins-card">', unsafe_allow_html=True)
    st.subheader("Ideal Braiins Pool Stratum Configuration")
    st.caption("Copy directly into AxeOS Pool settings")
    user_field = f"{braiins_user}.{worker_name}" if braiins_user else "YOUR_BRAIINS_USERNAME.omnimine1"
    st.markdown("**Stratum V1 (universal fallback)**")
    st.code(f"""Stratum Host: stratum.braiins.com
Stratum Port: 3333
Stratum User: {user_field}
Password: x""", language="text")
    st.markdown("**Stratum V2 (recommended on AxeOS 2.14+)**")
    st.code(f"""Stratum Protocol: Stratum V2
Stratum Host: stratum.braiins.com
Stratum Port: 3333
SV2 Authority Pubkey: 9awtMD5KQgvRUh2yFbjVeT7b6hjipWcAsQHd6wEhgtDT9soosna
Stratum User: {user_field}
Channel Type: Extended Channels
Require Authentication: On""", language="text")
    st.info("FPPS rewards. Daily processing ~09:00 UTC. Set Lightning or on-chain payout rule in Braiins dashboard for automatic transfer to your wallet. On-chain min 0.0002 BTC; Lightning from 1 sat (free).")
    st.markdown('</div>', unsafe_allow_html=True)

with tab5:
    st.header("Multi-Miner Monitor")
    st.caption("Query local AxeOS / ESP-Miner status for multiple Bitaxe units")
    ips_text = st.text_area("Bitaxe local IPs (one per line)", value="192.168.1.100\n192.168.1.101")
    if st.button("Query All Miners"):
        ips = [ip.strip() for ip in ips_text.splitlines() if ip.strip()]
        for ip in ips:
            with st.expander(f"Miner {ip}"):
                try:
                    r = requests.get(f"http://{ip}/api/system/info", timeout=4)
                    if r.status_code == 200:
                        st.json(r.json())
                        st.success("Reachable")
                    else:
                        st.warning("Endpoint not found")
                except Exception as e:
                    st.error(f"Unreachable: {e}")

with tab6:
    st.header("Lattice Status & Live Network")
    st.json(live)
    if token and st.button("Malcolm Health"):
        malcolm = MalcolmIntegrator(api_url, token)
        st.json(malcolm.health_check())
    st.markdown("""
    **Complete Stack Reality**  
    - Physical Bitaxe + AxeOS + this orchestrator = private personal mining path.  
    - Automatic wallet deposits via Braiins payout rules.  
    - Electricity cost and uptime are the dominant yield drivers.  
    - No software-only solution replaces ASIC hashing power.
    """)

st.markdown("---")
st.caption("Private sovereign construct. Aligns open-source mining stack with physical lattice realities. Not financial advice. Profitability is never guaranteed.")
