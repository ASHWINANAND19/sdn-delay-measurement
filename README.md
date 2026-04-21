# SDN Network Delay Measurement Tool

## Problem Statement
Measure and analyze RTT latency between hosts in an SDN network 
using Mininet + Ryu OpenFlow controller. Compare delay across 
paths of different hop counts.

## Topology
h1 -- s1 --5ms-- s2 --15ms-- s3 -- h3
           |
           h2

- 3 hosts, 3 switches
- TCLink for realistic delay simulation
- RemoteController (Ryu) via OpenFlow 1.3

## Setup & Execution

### Requirements
- Mininet
- Ryu SDN Framework
- Python 3.10+

### Run Controller (Terminal 1)
python3 -m ryu.cmd.manager delay_controller.py

### Run Topology (Terminal 2)
sudo python3 topology.py

### Run Tests (Inside Mininet CLI)
h1 ping -c 20 h2 > ping_h1_h2.txt
h1 ping -c 20 h3 > ping_h1_h3.txt

### Generate Analysis
python3 analyze.py

## Test Scenarios

### Scenario 1 — Path Delay Comparison
| Path | Min | Avg | Max | Jitter |
|------|-----|-----|-----|--------|
| h1→h2 (5ms link) | 10.8ms | 30ms | 233ms | 48ms |
| h1→h3 (20ms total) | 45.6ms | 82.8ms | 481ms | 91ms |

### Scenario 2 — Pre vs Post Flow Rule Installation
First ping RTT is high (controller round trip).
Subsequent pings are low (switch handles directly).
RTT spikes occur every 10s when idle_timeout expires.

## Expected Output
- delay_comparison.png — RTT graph comparing both paths
- controller_log.txt — timestamped packet_in events
- Flow tables showing learned MAC→port rules

## Proof of Execution

### Pingall
![pingall](screenshots/pingall.png)

### Ping h1 to h2
![ping h1 h2](screenshots/ping_h1_h2.png)

### Ping h1 to h3
![ping h1 h3](screenshots/ping_h1_h3.png)

### Flow Tables
![flow tables](screenshots/flow_tables.png)

### Ryu Controller
![ryu controller](screenshots/ryu_controller.png)

### Delay Graph
![delay graph](screenshots/delay_comparison.png)

## References
- Mininet: http://mininet.org
- Ryu SDN Framework: https://ryu.readthedocs.io
- OpenFlow 1.3 Specification
- Kurose & Ross, Computer Networking: A Top-Down Approach
