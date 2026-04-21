import re
import matplotlib.pyplot as plt
import numpy as np

def parse_ping(filename):
    rtts = []
    with open(filename) as f:
        for line in f:
            match = re.search(r'time=([\d.]+)', line)
            if match:
                rtts.append(float(match.group(1)))
    return rtts

def analyze(label, filename):
    rtts = parse_ping(filename)
    print(f"\n--- {label} ---")
    print(f"Min:    {min(rtts):.2f} ms")
    print(f"Max:    {max(rtts):.2f} ms")
    print(f"Avg:    {np.mean(rtts):.2f} ms")
    print(f"Jitter: {np.std(rtts):.2f} ms")
    return rtts

rtts_h1_h2 = analyze("h1 → h2 (5ms path)", "ping_h1_h2.txt")
rtts_h1_h3 = analyze("h1 → h3 (20ms path)", "ping_h1_h3.txt")

plt.figure(figsize=(10, 5))
plt.plot(rtts_h1_h2, label='h1→h2 (short path)', marker='o', markersize=4)
plt.plot(rtts_h1_h3, label='h1→h3 (long path)', marker='s', markersize=4)
plt.xlabel('Ping Sequence')
plt.ylabel('RTT (ms)')
plt.title('Network Delay Comparison Across Paths')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('delay_comparison.png', dpi=150)
plt.show()
