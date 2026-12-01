"""
Sovereign Profitability Lattice Calculator
Aligns physical hashrate with economic reality.
"""
from dataclasses import dataclass
from typing import Dict

@dataclass
class MiningSetup:
    hashrate_ths: float  # TH/s for BTC, or H/s for others
    power_watts: float
    electricity_cost: float  # per kWh
    pool_fee_percent: float = 1.0
    btc_price_usd: float = 60000.0
    network_hashrate_ehs: float = 600.0  # Approximate EH/s

class ProfitabilityCalculator:
    def __init__(self, setup: MiningSetup):
        self.setup = setup

    def daily_power_cost(self) -> float:
        kwh_day = (self.setup.power_watts / 1000) * 24
        return kwh_day * self.setup.electricity_cost

    def estimated_btc_per_day(self) -> float:
        # Simplified: share of network * blocks * reward
        # Network ~600 EH/s = 600_000_000 TH/s
        network_ths = self.setup.network_hashrate_ehs * 1_000_000
        share = self.setup.hashrate_ths / network_ths if network_ths > 0 else 0
        blocks_per_day = 144
        block_reward = 3.125  # post-halving
        return share * blocks_per_day * block_reward

    def daily_revenue_usd(self) -> float:
        return self.estimated_btc_per_day() * self.setup.btc_price_usd * (1 - self.setup.pool_fee_percent / 100)

    def daily_profit_usd(self) -> float:
        return self.daily_revenue_usd() - self.daily_power_cost()

    def report(self) -> Dict:
        return {
            "hashrate_ths": self.setup.hashrate_ths,
            "daily_btc": round(self.estimated_btc_per_day(), 8),
            "daily_revenue_usd": round(self.daily_revenue_usd(), 2),
            "daily_power_cost": round(self.daily_power_cost(), 2),
            "daily_profit_usd": round(self.daily_profit_usd(), 2),
            "monthly_profit_usd": round(self.daily_profit_usd() * 30, 2),
            "break_even_elec": round(self.daily_revenue_usd() / ((self.setup.power_watts / 1000) * 24), 4) if self.setup.power_watts else 0
        }

    def is_profitable(self) -> bool:
        return self.daily_profit_usd() > 0
