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
</style>
""", unsafe_allow_html=True)

st.title("\u2699 OmniMine Sovereign")
st.subheader("Private Local Lattice Mining Orchestrator \u2014 Open Source ASIC Integrated")
st.caption("\u03a9-ASCENDED \u2022 Personal Use Only \u2022 Not for Public Distribution")

# Sidebar configuration
with st.sidebar:
    st.header("Sovereign Configuration")
    api_url = st.text_input("Malcolm API URL", value="https://malcolmai-live.oliverluxthorley.workers.dev")
    token = st.text_input("Malcolm Token", type="password", value=st.session_state.get("token", ""))
    wallet = st.text_input("Your BTC Wallet Address (bc1q... or 1...)")
    elec_cost = st.number_input("Electricity Cost ($/kWh)", value=0.10, step=0.01)
    if st.button("Save Token to Session"):
        st.session_state.token = token
        st.success("Token sealed in session")

# Main tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Profitability Lattice", 
    "Malcolm Oracle", 
    "Open Source ASIC & Pool", 
    "Demonstration Miner", 
    "Status"
])

with tab1:
    st.header("Profitability Calculation")
    st.info("Current approximate hashprice: ~$0.026 USD per TH/s per day (as of early Dec 2026). Profitability requires real ASIC hardware and low electricity.")
    col1, col2 = st.columns(2)
    with col1:
        hashrate = st.number_input("Hashrate (TH/s)", value=1.0, step=0.1, help="Bitaxe Gamma ~1.1 TH/s")
        power = st.number_input("Power Draw (Watts)", value=20.0, step=5.0)
    with col2:
        btc_price = st.number_input("BTC Price (USD)", value=60250.0, step=100.0)
        network_ehs = st.number_input("Network Hashrate (EH/s)", value=960.0, step=10.0)

    if st.button("Calculate Lattice Profitability", type="primary"):
        setup = MiningSetup(
            hashrate_ths=hashrate,
            power_watts=power,
            electricity_cost=elec_cost,
            btc_price_usd=btc_price,
            network_hashrate_ehs=network_ehs
        )
        calc = ProfitabilityCalculator(setup)
        report = calc.report()
        
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        cols = st.columns(4)
        cols[0].metric("Daily BTC", f"{report['daily_btc']:.8f}")
        cols[1].metric("Daily Revenue", f"${report['daily_revenue_usd']:.2f}")
        cols[2].metric("Daily Power Cost", f"${report['daily_power_cost']:.2f}")
        cols[3].metric("Daily Profit", f"${report['daily_profit_usd']:.2f}", delta=f"{report['daily_profit_usd']:.2f}")
        st.markdown('</div>', unsafe_allow_html=True)
        
        if not calc.is_profitable():
            st.error("Current setup is not profitable at this electricity rate. Specialized open-source ASICs (Bitaxe) + cheap power are required for positive yield.")
        else:
            st.success("Lattice shows potential profitability under these parameters.")

with tab2:
    st.header("Consult Malcolm AI Oracle")
    if not token:
        st.warning("Enter your Malcolm token in the sidebar to activate the Oracle.")
    else:
        strategy_hashrate = st.number_input("Hashrate for Strategy (TH/s)", value=1.0, key="strat_hr")
        strategy_power = st.number_input("Power for Strategy (W)", value=20.0, key="strat_pw")
        if st.button("Invoke Malcolm Strategy", type="primary"):
            with st.spinner("Aligning with Infinity Engine..."):
                malcolm = MalcolmIntegrator(api_url, token)
                strategy = malcolm.mining_strategy(strategy_hashrate, strategy_power, elec_cost)
                st.markdown("### Malcolm Oracle Response")
                st.info(strategy)

with tab3:
    st.header("Open Source ASIC Miner & Mining Pool Integration")
    st.markdown("""
    **Most apposite free open-source path for immediate personal Bitcoin mining:**
    
    - **Hardware**: Bitaxe (open-source design, CERN-OHL-S-2.0) \u2014 Gamma ~1.1 TH/s, powered by ESP32-S3 + BM1370 ASIC.
    - **Firmware**: AxeOS / ESP-Miner (GPL-3.0) \u2014 open source, supports Stratum V1 and V2.
    - **Source**: [bitaxeorg/ESP-Miner](https://github.com/bitaxeorg/ESP-Miner) and hardware repos on GitHub.
    
    Physical hardware is required. No software-only solution produces profitable Bitcoin hashrate.
    """)
    
    st.subheader("Ready-to-Use Pool Configuration")
    st.caption("Copy these into your AxeOS Pool settings (Host + Port + User = your address.worker)")
    
    pools = {
        "Braiins Pool (recommended for Bitaxe)": {
            "host": "stratum.braiins.com",
            "port": "3333",
            "notes": "Supports Stratum V2. 0% effective fee with Braiins OS; standard ~2.5% otherwise. Auto-payout."
        },
        "Foundry USA": {
            "host": "btc.foundrydigital.com",
            "port": "3333",
            "notes": "Large reliable pool. Low fees. Account required."
        },
        "ViaBTC": {
            "host": "btc.viabtc.com",
            "port": "3333",
            "notes": "Popular, good for home miners. Auto-payout available."
        },
        "Public Pool / Solo options": {
            "host": "public-pool.io",
            "port": "3333",
            "notes": "Solo-friendly. User = your BTC address.worker. Low or 0% fee."
        }
    }
    
    selected_pool = st.selectbox("Select Pool", list(pools.keys()))
    p = pools[selected_pool]
    worker = wallet if wallet else "YOUR_BTC_ADDRESS.worker1"
    
    st.code(f"""Stratum Host: {p['host']}
Stratum Port: {p['port']}
Stratum User: {worker}
Password: x
""", language="text")
    st.info(p["notes"])
    
    st.subheader("Local ASIC Monitor (AxeOS / cgminer API)")
    miner_ip = st.text_input("Your Bitaxe / ASIC local IP", value="192.168.1.100")
    if st.button("Query Local Miner Status"):
        try:
            # AxeOS typical endpoint
            r = requests.get(f"http://{miner_ip}/api/system/info", timeout=5)
            if r.status_code == 200:
                st.json(r.json())
            else:
                # Fallback try cgminer style
                r2 = requests.get(f"http://{miner_ip}/", timeout=5)
                st.text(r2.text[:500] if r2.text else "No response")
        except Exception as e:
            st.error(f"Could not reach miner at {miner_ip}: {e}")
            st.info("Ensure the miner is on the same network and AxeOS web interface is enabled.")

with tab4:
    st.header("Educational Demonstration Miner")
    st.warning("This is a simple SHA256 demonstration only. It will not earn Bitcoin. Real mining requires physical open-source ASIC hardware (Bitaxe) connected to a pool.")
    if st.button("Pulse Demonstration Miner (10 seconds)"):
        miner = SimpleMiner(threads=4)
        miner.start()
        progress = st.progress(0)
        status = st.empty()
        for i in range(10):
            time.sleep(1)
            progress.progress((i+1)/10)
            status.text(f"Hashes processed: {miner.hashes:,}")
        miner.stop()
        st.success(f"Demonstration complete. Total hashes: {miner.hashes:,}")

with tab5:
    st.header("Lattice Status")
    if token:
        if st.button("Check Malcolm Health"):
            malcolm = MalcolmIntegrator(api_url, token)
            health = malcolm.health_check()
            st.json(health)
    else:
        st.info("Provide token in sidebar for live status.")
    st.markdown("""
    **Sovereign Guidance for Maximum Realistic Yield**
    - Acquire open-source Bitaxe hardware + AxeOS firmware.
    - Point it at a low-fee pool (Braiins recommended) using the config above.
    - Keep electricity under ~$0.06\u20130.08/kWh for positive daily profit on modern ASICs.
    - Enable pool auto-payout to your personal wallet.
    - Monitor via the local IP query above.
    - This application remains strictly private and local.
    """)

st.markdown("---")
st.caption("Private sovereign construct. Aligns with physical lattice realities of open-source ASIC mining. Not financial advice. No guaranteed profits \u2014 profitability depends on hardware, electricity and network conditions.")
