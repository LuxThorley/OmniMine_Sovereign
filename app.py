import streamlit as st
import json
import os
import time
import requests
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
</style>
""", unsafe_allow_html=True)

st.title("\u2699 OmniMine Sovereign")
st.subheader("Complete Private Bitcoin Mining Orchestrator \u2014 Open Source Stack Aligned")
st.caption("\u03a9-ASCENDED \u2022 Personal Use Only \u2022 Not for Public Distribution")

# Sidebar
with st.sidebar:
    st.header("Sovereign Configuration")
    api_url = st.text_input("Malcolm API URL", value="https://malcolmai-live.oliverluxthorley.workers.dev")
    token = st.text_input("Malcolm Token", type="password", value=st.session_state.get("token", ""))
    wallet = st.text_input("Your BTC Wallet Address")
    braiins_user = st.text_input("Braiins Pool Username", help="Your pool account username (case-sensitive)")
    worker_name = st.text_input("Worker Name", value="omnimine1")
    elec_cost = st.number_input("Electricity Cost ($/kWh)", value=0.08, step=0.01)
    if st.button("Save Token to Session"):
        st.session_state.token = token
        st.success("Token sealed")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Profitability Lattice",
    "Malcolm Oracle",
    "Braiins Pool Stack",
    "Demonstration Miner",
    "Status"
])

with tab1:
    st.header("Profitability Calculation")
    st.info("Approximate hashprice ~$0.026 / TH/s / day. Positive yield requires physical open-source ASIC hardware (Bitaxe class) and low electricity.")
    col1, col2 = st.columns(2)
    with col1:
        hashrate = st.number_input("Hashrate (TH/s)", value=1.1, step=0.1)
        power = st.number_input("Power Draw (Watts)", value=20.0, step=5.0)
    with col2:
        btc_price = st.number_input("BTC Price (USD)", value=60250.0, step=100.0)
        network_ehs = st.number_input("Network Hashrate (EH/s)", value=960.0, step=10.0)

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
        if not calc.is_profitable():
            st.error("Not profitable at this power cost. Requires efficient ASIC + cheap electricity.")
        else:
            st.success("Potential positive yield under these parameters.")

with tab2:
    st.header("Malcolm AI Oracle")
    if not token:
        st.warning("Enter Malcolm token in sidebar.")
    else:
        if st.button("Invoke Malcolm Strategy", type="primary"):
            with st.spinner("Aligning..."):
                malcolm = MalcolmIntegrator(api_url, token)
                strategy = malcolm.mining_strategy(1.1, 20, elec_cost)
                st.info(strategy)

with tab3:
    st.header("Braiins Pool \u2014 Ideal Open Source Stack Integration")
    st.markdown("""
    **Architectural Alignment**  
    OmniMine orchestrates the open-source Bitcoin mining stack rather than replicating ASIC silicon in software.  
    The real hashing is performed by physical Bitaxe hardware running AxeOS / ESP-Miner firmware.  
    This interface supplies the perfect Stratum configuration, worker naming, and payout guidance so rewards flow automatically to your wallet.
    """)

    st.markdown('<div class="braiins-card">', unsafe_allow_html=True)
    st.subheader("Ideal Braiins Pool Stratum Configuration")
    st.caption("Copy directly into AxeOS Pool settings on your Bitaxe")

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

    st.info("Braiins Pool uses FPPS. Payouts are generated daily at 09:00 UTC. Set your payout rule (threshold or schedule) and wallet/Lightning address in the Braiins dashboard for automatic cash-out to your personal wallet. On-chain minimum 0.0002 BTC; Lightning from 1 sat.")
    st.markdown('</div>', unsafe_allow_html=True)

    st.subheader("Local Bitaxe / AxeOS Monitor")
    miner_ip = st.text_input("Bitaxe local IP", value="192.168.1.100")
    if st.button("Query AxeOS Status"):
        try:
            r = requests.get(f"http://{miner_ip}/api/system/info", timeout=5)
            if r.status_code == 200:
                st.json(r.json())
            else:
                st.warning("Endpoint not found. Confirm AxeOS is running and IP is correct.")
        except Exception as e:
            st.error(f"Unreachable: {e}")

    st.markdown("""
    **Next steps for automatic mine-to-wallet**
    1. Create free Braiins Pool account and worker.
    2. Flash or confirm AxeOS on your Bitaxe.
    3. Paste the configuration above and restart.
    4. Set payout rule + destination wallet in Braiins dashboard.
    5. Monitor here and via the pool.
    """)

with tab4:
    st.header("Educational Demonstration Miner")
    st.warning("SHA256 demonstration only. Does not earn Bitcoin. Real rewards require physical Bitaxe + pool.")
    if st.button("Pulse 10-second Demo"):
        miner = SimpleMiner(threads=4)
        miner.start()
        progress = st.progress(0)
        status = st.empty()
        for i in range(10):
            time.sleep(1)
            progress.progress((i + 1) / 10)
            status.text(f"Hashes: {miner.hashes:,}")
        miner.stop()
        st.success(f"Complete. {miner.hashes:,} hashes.")

with tab5:
    st.header("Lattice Status")
    if token and st.button("Malcolm Health"):
        malcolm = MalcolmIntegrator(api_url, token)
        st.json(malcolm.health_check())
    st.markdown("""
    **Complete Stack Reality**  
    - Open-source hardware (Bitaxe) + open firmware (AxeOS) + this orchestrator = private personal mining path.  
    - Automatic wallet deposits are handled by Braiins Pool payout rules once the threshold is met.  
    - No software-only solution replaces ASIC hashing power.
    """)

st.markdown("---")
st.caption("Private sovereign construct. Aligns open-source mining stack with physical lattice realities. Not financial advice. Profitability is never guaranteed.")
