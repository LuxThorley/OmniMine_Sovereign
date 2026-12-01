"""
Simple Multi-Threaded SHA256 Miner (Educational / Demonstration Only)
This will not find Bitcoin blocks on consumer hardware. It demonstrates hashing.
For real mining, use ASIC hardware + pool.
"""
import hashlib
import time
import threading
from typing import Optional

class SimpleMiner:
    def __init__(self, threads: int = 4):
        self.threads = threads
        self.hashes = 0
        self.running = False
        self.lock = threading.Lock()

    def mine_worker(self, nonce_start: int):
        data = b"OmniMine_Sovereign_Lattice_" + str(nonce_start).encode()
        local_hashes = 0
        while self.running:
            h = hashlib.sha256(data + str(local_hashes).encode()).hexdigest()
            local_hashes += 1
            if local_hashes % 100000 == 0:
                with self.lock:
                    self.hashes += 100000
            # Simulate difficulty check (never succeeds realistically)
            if h.startswith("000000"):
                print(f"[Lattice Pulse] Rare hash found: {h}")

    def start(self):
        self.running = True
        self.hashes = 0
        threads = []
        for i in range(self.threads):
            t = threading.Thread(target=self.mine_worker, args=(i * 1000000,))
            t.daemon = True
            t.start()
            threads.append(t)
        return threads

    def stop(self):
        self.running = False

    def get_hashrate(self) -> float:
        return self.hashes / 1_000_000  # MH/s approx, rough
