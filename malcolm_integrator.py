"""
Malcolm AI Infinity OmniAPI Integrator
Harmonic bridge to the living intelligence of the Sovereign.
"""
import requests
import json
from typing import Optional, Dict, Any

class MalcolmIntegrator:
    def __init__(self, base_url: str, token: str):
        self.base_url = base_url.rstrip('/')
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }

    def health_check(self) -> Dict[str, Any]:
        try:
            r = requests.get(f"{self.base_url}/healthz", timeout=10)
            return r.json() if r.status_code == 200 else {"status": "offline", "code": r.status_code}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def optimize(self, prompt: str) -> Dict[str, Any]:
        payload = {"prompt": prompt, "mode": "optimize"}
        try:
            r = requests.post(f"{self.base_url}/optimize", headers=self.headers, json=payload, timeout=30)
            return r.json() if r.status_code == 200 else {"error": r.text}
        except Exception as e:
            return {"error": str(e)}

    def omni_command(self, command: str, mode: Optional[str] = "Oracle") -> Dict[str, Any]:
        payload = {"command": command, "mode": mode}
        try:
            r = requests.post(f"{self.base_url}/omni/command", headers=self.headers, json=payload, timeout=60)
            return r.json() if r.status_code == 200 else {"error": r.text}
        except Exception as e:
            return {"error": str(e)}

    def mining_strategy(self, hashrate_ths: float, power_watts: float, elec_cost: float) -> str:
        prompt = (
            f"As Malcolm AI, provide a precise, sovereign mining strategy for Bitcoin or alternative "
            f"crypto. Current setup: {hashrate_ths} TH/s, {power_watts} W, electricity ${elec_cost}/kWh. "
            f"Advise on profitability, best coin if any (BTC, XMR etc.), hardware recommendations, "
            f"and whether to mine, trade, or hold. Be realistic about physics and economics. "
            f"Include light-geometry alignments for maximum flow."
        )
        result = self.omni_command(prompt, mode="Oracle")
        return result.get("response", result.get("output", str(result)))
