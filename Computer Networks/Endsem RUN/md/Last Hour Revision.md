# Computer Networks: last-hour revision

Only what scores. Built from the 2021–2025 endsems. **★** = asked 2 or more times. CN is mostly **numericals that repeat with new numbers**. For each one, learn the formula and the method; the one-line worked answer shows you how it goes.

**Format (2025):** 5 questions × 9 marks. Each question has an (a) part, then a choice between (b) and (b').

---

## Q1: Models, switching (Unit 1)

**★ The layer table** (asked 2021, 2022, 2024 and 2025). Learn it row by row:

| Layer | Data unit | Address | Device | Delivery |
| --- | --- | --- | --- | --- |
| Transport | Segment | **Port** | (end hosts) | Process to process (end-to-end) |
| Network | Packet / datagram | **IP** (logical) | **Router** | Host to host (across networks) |
| Data link | Frame | **MAC** (physical) | **Switch**, bridge | Hop to hop (node to node) |
| Physical | Bits | None | **Hub**, repeater, cable | Bit by bit over the medium |

**Encapsulation** (2024): going down, each layer adds its own header (the data link layer also adds a trailer). Coming up at the receiver, each layer strips its header. **Draw the 2 hosts + 1 router picture:** the router works only up to layer 3, the hosts go all the way to layer 7.

**★ How TCP is reliable over unreliable IP** (2021 and 2025): sequence numbers, ACKs, a timeout and retransmission, a checksum, flow control (window), and congestion control. TCP is connection-oriented (3-way handshake). **UDP** runs over the same IP but is connectionless. That's how one transport layer offers both.

**Which transport protocol for which application:**

| Application | Protocol | Why |
| --- | --- | --- |
| Real-time multimedia | UDP | Speed matters more than lost packets |
| File transfer | TCP | Every byte must arrive |
| DNS | UDP | One short request and reply |
| Email | TCP | Every byte must arrive |

This is option **(C)** in the 2022 MCQ.

**★ Packet vs circuit switching statements** (2022 and 2025):

| Statement | Verdict | Reason |
| --- | --- | --- |
| (A) Better bandwidth use | **True** | No reserved idle circuits |
| (B) Less delay variation | **False** | Queues make delay vary (jitter) |
| (C) More per-packet processing | **True** | Every packet needs a header and a routing decision |
| (D) Can reorder | **True** | Packets can take different paths |

**Packet switching made connection-oriented = a virtual circuit:**

- A setup phase picks one path, and every packet follows it with a VC number.
- Unlike circuit switching, **no bandwidth is reserved**: the links are still shared and packets still queue.

**★ Store-and-forward time** (2022 and 2023). With k packets over h links, ignoring propagation:

```latex
\text{Time} = (k + h - 1) \times \frac{\text{packet size}}{\text{bandwidth}}
```

Example: 1000 B file, 100 B header per packet, 1 MB/s, 3 links:

| Packets | Packet size | Total time |
| --- | --- | --- |
| 1 | 1100 B | 3.3 ms |
| 5 | 300 B | **2.1 ms (minimum)** |
| 10 | 200 B | 2.4 ms |
| 20 | 150 B | 3.3 ms |

**End-to-end delay over several links** (2023): add up, over every link, transmission (L/R) + propagation (d/v), plus the processing at each switch.

**Unguided media bands** (asked 3 times):

- **Ground wave**: low frequencies, below 2 MHz, follows the earth's curve.
- **Sky wave**: 2–30 MHz, reflects off the ionosphere, so it travels long distances (radio).
- **Line of sight**: above 30 MHz (microwave, satellite); needs straight-line visibility.
- The higher the frequency, the more data it carries, but the less it bends around obstacles.

---

## Q2: Data link layer (Unit 2)

**★ Framing** (2021 and 2025). Example frame: A ESC B FLAG.

- **Character count:** a first byte holds the number of characters, counting itself. 4 characters + 1 = 5 = `00000101`.
- **Byte stuffing:** FLAG at both ends, and an **ESC put in front of every data ESC and every data FLAG**.
- **Bit stuffing:** FLAG `01111110` at both ends. In the data, **after five 1s in a row, insert a 0**. The receiver removes every 0 that comes after five 1s.
- 2025 answer: 2 zeros were added, making 34 data bits.

**★ CRC** (2022 and 2024):

1. Append (degree of the generator) zeros to the message.
2. Divide by the generator using XOR division.
3. The remainder is the check bits. Send the message + remainder.

Example: message 11000, generator x³+x+1 = 1011 → remainder **100**, so send **11000100**. The receiver divides again: remainder 0 = no error. If you flip any bit, the remainder is not 0, so the error is detected.

**Checksum** (2023, 16-bit):

- Add all the words with wrap-around carry (one's complement sum), then complement the result.
- 4365 + AB1D + 02BC + 35FE = 273D → checksum = **D8C2**.
- The receiver adds everything including the checksum and complements: **0000** = no error. If 02BC changes to 02DC, it gets **FFDF**, which is not zero, so an error.

**Efficiency formulas** (the core of every numerical):

```latex
a = \frac{T_p}{T_t}, \qquad \text{Stop-and-Wait } \eta = \frac{1}{1+2a}, \qquad \text{Window } W:\ \eta = \frac{W}{1+2a}\ (\le 1)
```

- **Stop-and-wait throughput** (2021): frame 500 B at 80 Mbps = 50 µs; ACK 50 B at 8 Mbps = 50 µs; RTT 100 µs. One cycle = 200 µs, so throughput = 4000 bits / 200 µs = **20 Mbps** (η = 25%).
- **Lowest stop-and-wait utilisation** (2024): **longer link with a higher rate**. Both make a = Tp/Tt big.
- **★ Window for a target utilisation** (2025): Tt = 2000 bits / 1 Mbps = 2 ms. Cycle = 2 + 200 + 0.01 = 202.01 ms. 50% → W × 2 / 202.01 = 0.5 → W = 50.5 → **51 frames**.
- **Throughput with a fixed window** (2023): W = 5, Tt = 50 ms, Tp = 200 ms. Cycle = Tt + 2Tp = 450 ms. Throughput = 5 × 1000 B / 0.45 s = **11.1 KB/s ≈ 88.9 kbps**.
- **★ Sequence-number bits, Selective Repeat** (2022, 2023, 2024): 128 kbps link, 150 ms one-way, 1 KB frames.
    1. Tt = 8192 / 128000 = 64 ms.
    2. W = 1 + 2a = 1 + 300/64 = 5.7 → **6 frames**.
    3. SR needs 2ⁿ ≥ 2W = 12, so **n = 4 bits**. (For GBN it would be 2ⁿ ≥ W + 1.)

**★ GBN sender window 2ⁿ − 1, SR window 2ⁿ⁻¹** (2022 and 2025). Argue it with n = 2:

- **GBN:** if the window were 4, the sender sends 0–3 and every ACK is lost. The receiver now expects 0, the sender resends the *old* 0, and the receiver accepts it as new. With a window of 3 this can't happen.
- **GBN receiver window = 1**, because it only accepts frames in order.
- **SR:** the windows of old and new sequence numbers must not overlap, so the window is at most half the number space.
- **What GBN does on errors:**
    - Lost frame: timeout, then go back and resend from that frame.
    - Lost ACK: the next cumulative ACK covers it.
    - Duplicate frame: discarded and re-ACKed.

**Go-Back-3, every 6th transmission lost, 15 packets** (2024): after each loss, the W−1 frames already sent behind it are wasted too. Sequence: 1–8 (6 lost, so 7 and 8 are wasted), 6–11 (9 lost), 9–14 (12 lost), 12–15 (15 lost), 15 → **25 transmissions, i.e. 10 retransmissions**.

**Stop-and-wait vs GBN vs SR** (2023):

| | Stop-and-wait | GBN | SR |
| --- | --- | --- | --- |
| Sender window | 1 | 2ⁿ − 1 | 2ⁿ⁻¹ |
| Receiver window | 1 | 1 | 2ⁿ⁻¹ |
| On error, resends | 1 frame | All from the lost frame | Only the lost frame |
| Efficiency | Low | Medium | High |
| Complexity | Simplest | Medium | Most (buffering, sorting) |

**Bit rate vs baud rate** (2024):

- Bit rate = bits per second. Baud = signal changes per second.
- **Manchester:** baud = 2 × bit rate. The transition is in the middle of each bit (1 = low→high in the IEEE convention).
- **Differential Manchester:** a transition at the start of a bit means 0; no transition at the start means 1.

---

## Q3: MAC sublayer (Unit 3)

**★ ALOHA** (2021, 2024 and 2025):

```latex
G = \text{attempts/s} \times T_{\text{frame}}, \quad \text{Pure } S = G e^{-2G}\ (\max 18.4\%), \quad \text{Slotted } S = G e^{-G}\ (\max 36.8\%)
```

**Throughput in frames per second = S ÷ T_frame.**

| Year | Frame time | G | S | Throughput |
| --- | --- | --- | --- | --- |
| 2025 | 1000 bits at 2 Mbps = 0.5 ms | 600 × 0.5 ms = 0.3 | 0.3·e⁻⁰·⁶ = 0.1646 | **329 frames/s ≈ 329 kbps** |
| 2021 | 0.5 ms | 0.25 | 0.1516 | **303 frames/s** |
| 2024 | 1 ms | 1 | e⁻² = 0.135 | **135 frames/s** |

**Vulnerable time:** pure ALOHA = **2T** (a frame that started up to T earlier, or starts during yours, collides). Slotted ALOHA = **T** (everyone starts on slot edges). That's why slotted is exactly half.

**★ CSMA/CD** (2022 and 2024):

- **Definition:** listen before sending; keep listening while sending; on a collision, send a jam signal and back off with binary exponential backoff.
- **Rule:** Tt ≥ 2 × Tp, so the **minimum frame = 2 × Tp × rate**.
- **Example:** 1250 B = 10,000 bits at 100 Mbps → Tt = 100 µs, so Tp = 50 µs. Signal speed = 1 km / 50 µs = **20,000 km/s**.

**★ Hidden and exposed terminals, RTS/CTS, IFS** (2021, 2023, 2024, 2025):

- **Hidden terminal:** A and C can't hear each other, so both send to B and collide at B.
    - **Fix:** A sends RTS; B replies **CTS, which everyone near B hears**, so C keeps quiet for the time (NAV) given in the CTS.
- **Exposed terminal:** B wants to send to A, but stays quiet because it hears C sending to D, even though there would be no collision.
    - RTS/CTS **can't fix this**: B can't hear A's CTS/ACK clearly over C's traffic, so it still holds back.
- **Virtual carrier sensing:** the NAV timer, set from the duration field in RTS/CTS. Stations treat the channel as busy until it runs out.
- **IFS (inter-frame spacing)** sets priority: **SIFS** (shortest: ACK, CTS) < **PIFS** (PCF, the access point's polling) < **DIFS** (DCF, normal data).
- **CSMA/CA vs CSMA/CD:** wireless can't detect collisions while sending, so it **avoids** them instead: IFS + random backoff + ACK.
- **PCF and DCF together:** each period is split into a contention-free part (PCF polling) and a contention part (DCF). PCF wins because PIFS < DIFS.

**TDM bus** (2025):

- Slot = 100 bits / 10 Mbps + 1 km / 2×10⁸ = 10 + 5 = 15 µs.
- Each station gets 100 bits per N × 15 µs.
- For 2/3 Mbps: N × 15 µs = 150 µs, so **N = 10**.

**Slotted ALOHA, how many stations** (2022):

- Maximum = 0.368 × (channel rate ÷ frame bits) frames per second.
- Divide that by the frames per second each station sends.

---

## Q4: IPv4, CIDR, NAT (Unit 4)

**★ ISP block allocation** (2021, 2022, 2023, 2024):

1. Round each request up to a power of 2. Prefix = 32 − log₂(size).
2. Allocate the **largest blocks first**, back to back.
3. Remaining = total − the sum of the blocks.

**2021:** 190.100.0.0/16. Requests 16000 → 16384, 8000 → 8192, 4000 → 4096, 2000 → 2048.

| Group | Size | Block | Range |
| --- | --- | --- | --- |
| B | 16384 | /18 | 190.100.0.0 – 63.255 |
| A | 8192 | /19 | 190.100.64.0 – 95.255 |
| C | 4096 | /20 | 190.100.96.0 – 111.255 |
| D | 2048 | /21 | 190.100.112.0 – 119.255 |

Left over = 65,536 − 30,720 = **34,816**.

Other years, worked the same way:

- **2022:** 32 × 512 (/23 each) + 256 × 64 (/26) + 128 × 32 (/27) = 36,864 used → **28,672 left**.
- **2023:** 64 × 256 (/24) + 128 × 128 (/25) + 128 × 64 (/26) = 40,960 used → **24,576 left**.
- **2024:** 245.248.128.0/20 = 4096 addresses.
    - A gets half: **245.248.128.0/21** (128.0 – 135.255).
    - B gets a quarter: **245.248.136.0/22** (136.0 – 139.255).
    - The ISP keeps **1024**: 140.0 – 143.255.

**★ Same subnet?** (2025): AND each IP with the mask, or work out the block size.

- /30 means blocks of 4.
- M (.2) is in **.0/30**. N (.5) and P (.6) are in **.4/30**.
- So N and P share a subnet and M doesn't. None of the printed options says exactly this, so write this statement.

**Subnetting into 3 where the 2nd is split** (2023): 192.20.10.0/24.

- Split into halves /25: .0 and .128. Split one of them again into two /26.
- For each subnet give: network address, total addresses, hosts = total − 2, range, broadcast = the last address.

**★ Fragmentation** (2021, 2022, 2024):

- Data per fragment = (MTU − 20), **rounded down to a multiple of 8**.
- Number of fragments = ⌈data ÷ that⌉.

| Year | Data | Per fragment | Fragments |
| --- | --- | --- | --- |
| 2024 | 1000 − 20 = 980 | 80 | **13**; the last one = 20 data + 20 header = **40 B** |
| 2021 | 1180 | 128 | **10** |
| 2022 | 1180 + 920 | 376 (from 400 − 20) | 4 + 3 = 7 → overhead in network 2 = 7 × 20 = **140 B** |

**★ NAT** (2025):

- The inside host sends from 10.0.0.2:3345 to a server on the internet.
- NAT rewrites the source to **public IP:new port** (e.g. 200.24.5.8:5001) and stores the mapping in its translation table.
- The reply comes back to 200.24.5.8:5001; NAT looks it up and rewrites it back to 10.0.0.2:3345.
- Many hosts share one public IP because each gets a **different port** (this is PAT).

**Special addresses** (2025):

| Address | Meaning |
| --- | --- |
| 127.0.0.1 | Loopback; stays on this host, can't reach another |
| 0.0.0.0 | "This host", only as a source; as a destination it is dropped |
| 255.255.255.255 | Limited broadcast; stays on the local network |
| x.x.x.255 (e.g. /24) | Directed broadcast to that network |
| 224.0.0.0/4 | Multicast (class D) |
| 172.32.5.1 | **Normal public address** (private is only 172.16–172.31) |

Private ranges: 10/8, 172.16/12, 192.168/16.

**IPv6:** 128-bit addresses, a fixed 40-byte header, no checksum, fragmentation only at the source, autoconfiguration.

---

## Q5: Routing (Unit 5)

**★ Distance vector: a new table from received vectors** (2023 and 2024). For each destination:

```latex
\text{new cost} = \min_{\text{neighbour } X}\big(\text{delay to } X + X\text{'s cost to the destination}\big)
```

**2024, router C** (delays B 6, D 3, E 5). Destinations A to F:

| Destination | A | B | C | D | E | F |
| --- | --- | --- | --- | --- | --- | --- |
| Cost | 11 | 6 | 0 | 3 | 5 | 8 |
| Line | B | B | – | D | E | B |

**2023, router F** (delays B 9, D 6, E 3):

| Destination | A | B | C | D | E | F |
| --- | --- | --- | --- | --- | --- | --- |
| Cost | 10 | 9 | 6 | 6 | 3 | 0 |
| Line | E | B | E | D | E | – |

**★ Distance vector: links never used** (2022 and 2025):

- Find the shortest path between every pair of routers.
- A link that lies on none of those paths is never used.
- 2025 answer: **2 links, R1–R2 and R4–R6**. R1→R2 is cheaper via R3 (3 + 2 = 5 < 6); R4→R6 is cheaper via R5 (1 + 3 = 4 < 8).

**★ Link state: routing table of B** (2021, 2022, 2025):

- Run **Dijkstra from B**. Draw the step table: at each step, finalise the smallest tentative node and relax its neighbours.
- Then write the table: destination, cost, next hop.
- 2025 answer: A 4 via A, C 3 via C, D 7 via C, E 6 via C, F 5 via F.

**Link state vs distance vector:**

| | Link state | Distance vector |
| --- | --- | --- |
| What a router knows | The whole map, via flooded LSPs | Only its neighbours' vectors |
| Algorithm | Dijkstra | Bellman-Ford |
| Convergence | Fast | Slow; count-to-infinity problem |
| Example protocol | **OSPF** | **RIP** |

**Static vs dynamic routing:**

- **Static:** routes entered manually; no protocol overhead; doesn't adapt to failures.
- **Dynamic:** routes learned automatically (RIP, OSPF); adapts to changes; costs overhead.

**★ OSPF vs BGP** (2025):

- **OSPF** is used *inside* one AS. It needs the full topology and picks the cheapest path. That doesn't scale to the whole internet, and companies won't share their internal maps.
- **BGP** is used *between* ASes. It is **path vector**: it advertises whole AS paths, which prevents loops. Each AS applies its own **policies** (business deals, which routes to accept or advertise), not just the cheapest cost.

**Hierarchical routing** (2024): 720 routers as 8 clusters × 9 regions × 10 routers.

- Entries = 10 (routers in my own region) + 8 (other regions in my cluster) + 7 (other clusters) = **25**, instead of 720.

**Token bucket** (older papers 2021, 2022, 2024; not in this year's syllabus, so only if it appears):

- Burst length S = C ÷ (M − ρ), where C = bucket size, M = maximum output rate, ρ = token rate.
- 2022 numbers: 16 Mb ÷ (10 − 2) Mbps = **2 s**.

---

## Writing for full marks

- **Numericals:** write the formula first, then put in the numbers, then the answer **with units**. Most of the marks are in the steps.
- **Theory:** one diagram (layers, RTS/CTS timeline, NAT table), one table, and a one-line bold conclusion.
- **Ambiguous data:** write "Assume …" and carry on.
