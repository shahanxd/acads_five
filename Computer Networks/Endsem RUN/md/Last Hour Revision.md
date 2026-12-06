# Computer Networks: last-hour revision

Three parts:

1. **What repeats and when.** Every question type from the 2021–2025 endsems, with the years it came. Anything asked 2 or more times is starred ★.
2. **The 2025 paper.** Every question in full, OR options included, each with an exam-ready answer. This is the latest pattern, so it matters most.
3. **The other repeats.** The numericals and theory from 2021–2024 that weren't in 2025, each with the question, the method and the answer.

All numbers were recomputed by script.

---

## Part 1: What repeated, and when

**Format (2025):** 5 questions, 9 marks each. Each question has an (a) part, then (b) OR (b'). Older papers were out of 60 with 6-mark parts, but the topics are the same.

**Unit 1: models and switching**

| Question type | Years |
| --- | --- |
| ★ Layer table: data unit, address, device, delivery (physical / data link / network / transport) | 2021, 2022, 2024 (as encapsulation + addressing per layer), **2025** |
| ★ How the transport layer is reliable (or connection-oriented) over connectionless IP | 2021, **2025** |
| ★ Packet vs circuit switching, statements (A) to (D) | 2022, **2025** (word for word) |
| ★ Connection-oriented packet switching (virtual circuit) vs circuit switching | 2022, 2024 |
| ★ Store-and-forward time with 1 / 5 / 10 / 20 packets | 2022, 2023 |
| Datagram delays on different paths; end-to-end delay over 3 links | 2021, 2023 |
| ★ Unguided media bands, sky wave vs line of sight | 2021, 2022, 2024 |
| OSI vs TCP/IP comparison | 2023 |
| Transport protocol for multimedia / file transfer / DNS / email | 2022 |
| Bad ARP cache; no data-link flow control | **2025** (OR) |

**Unit 2: data link layer**

| Question type | Years |
| --- | --- |
| ★ Framing: character count, byte stuffing, bit stuffing | 2021, **2025** (2022 also asked bit de-stuffing) |
| ★ CRC: find the transmitted bits | 2022, 2024 |
| Checksum (16-bit) | 2023 |
| ★ Stop-and-wait throughput / utilisation | 2021, 2024 |
| ★ Window size or throughput for a sliding window | 2022, 2023, **2025** |
| ★ Selective Repeat: sequence-number bits for 100% utilisation | 2022, 2023, 2024 |
| ★ Why the GBN window is 2ⁿ − 1 and the SR window 2ⁿ⁻¹ | 2022, **2025** |
| Go-Back-3 retransmission count | 2024 |
| Stop-and-wait vs GBN vs SR | 2023 |
| Bit rate vs baud rate, Manchester encoding | 2024 |

**Unit 3: MAC sublayer**

| Question type | Years |
| --- | --- |
| ★ Pure ALOHA throughput (G given) | 2021, 2024, **2025** |
| ★ Hidden / exposed terminal, RTS/CTS, IFS, CSMA/CA, virtual carrier sensing | 2021, 2023, 2024, **2025** |
| ★ CSMA/CD: minimum frame → signal speed (the same question twice) | 2022, 2024 |
| Vulnerable time (slotted is half of pure) | 2021 |
| Slotted ALOHA: maximum number of stations | 2022 |
| CSMA/CD collision timing (t3, t4, bits sent) | 2021 |
| 802.11 frame, PCF + DCF, Bluetooth piconet | 2022 |
| TDM station count | **2025** |
| CDMA output, adaptive tree walk | 2023 |

**Unit 4: IPv4**

| Question type | Years |
| --- | --- |
| ★ ISP block allocation (190.100.0.0/16 three times) | 2021, 2022, 2023, 2024 |
| ★ IP fragmentation | 2021, 2022, 2024 |
| Subnetting a /24 | 2023 |
| Same subnet? NAT; special addresses | **2025** |

**Unit 5: routing**

| Question type | Years |
| --- | --- |
| ★ Link state: routing table of router B (Dijkstra) | 2021, 2022, 2023, **2025** |
| ★ Distance vector: new table from received vectors | 2023, 2024 (the same vectors) |
| ★ Distance vector: links never used (6 routers) | 2022, **2025** |
| Hierarchical routing table size | 2024 |
| OSPF vs BGP; static vs dynamic | **2025** |
| Token / leaky bucket, congestion (old syllabus) | 2021, 2022, 2024 |

---

## Part 2: The 2025 paper, every question answered

### Q1(a) (4.5): the layers in a file transfer

> Compare how the Physical, Data Link, Network and Transport layers help transfer a file from one laptop to another across different LANs connected by routers. Explain (i) the data unit, (ii) the address type, (iii) the devices, (iv) the type of delivery. Draw a diagram.

| Layer | Data unit | Address | Devices | Delivery | Job in the transfer |
| --- | --- | --- | --- | --- | --- |
| Transport | Segment | **Port** (e.g. 21 FTP) | End hosts | **Process to process** (end-to-end) | Splits the file, numbers segments, ACKs, retransmits |
| Network | Packet | **IP** (logical) | **Router** | **Host to host** across networks | Source and destination IP; routers choose the path |
| Data link | Frame | **MAC** (physical) | **Switch**, NIC | **Hop to hop** | Frames each packet for the next hop; CRC |
| Physical | Bits | None | Hub, repeater, cable | Bit by bit | Turns frames into signals |

**Key point:** the IP addresses stay the same end to end, but the **MAC addresses change at every router**.

```
 Laptop A                 Router                 Laptop B
 Transport ......... segments (ports) .......... Transport
 Network   --packet-->  [Network]  --packet-->   Network
 Data link --frame--->  [DL | PHY] --frame--->   Data link
 Physical  ~~bits~~~>              ~~bits~~~>    Physical
   (LAN 1 switch)                    (LAN 2 switch)
```

### Q1(b)(i) (2): reliability over IP

> In TCP/IP, how does the transport layer give reliable delivery when IP is unreliable and connectionless?

TCP adds reliability end to end:

1. **3-way handshake** (SYN, SYN-ACK, ACK) to set up the connection.
2. **Sequence numbers** to reorder segments and drop duplicates.
3. **Cumulative ACKs.**
4. **A timeout** that triggers retransmission.
5. **A checksum** to catch corrupted segments.
6. **Sliding-window flow control.**
7. **Congestion control.**

UDP runs over the same IP without any of this, which is why the transport layer can be both connection-oriented and connectionless.

### Q1(b)(ii) (2.5): packet vs circuit switching

> Comment with justification: (A) Packet switching gives better bandwidth utilisation than circuit switching. (B) Packet switching gives less variation in delay. (C) Packet switching needs more per-packet processing. (D) Packet switching can lead to reordering, unlike circuit switching.

| Statement | Verdict | Justification |
| --- | --- | --- |
| A | **True** | Links are shared on demand (statistical multiplexing); no reserved bandwidth sits idle |
| B | **False** | Queue lengths change, so delay varies (jitter). A circuit's delay is fixed after setup |
| C | **True** | Every packet's header is read and routed at every router. A circuit decides once, at setup |
| D | **True** | Datagrams can take different paths. A circuit is one path, so order is kept |

### Q1(b')(i) (2.5, OR): stale ARP cache

> What problems arise if IP addressing is correct but the MAC mapping is wrong because of an outdated ARP cache? How does it affect port-based communication?

- Frames go to the **wrong MAC**. The wrong host drops them, because the IP isn't its own, or nobody receives them at all.
- The IP is right but delivery on a LAN goes by MAC, so the packets **never reach the right host**.
- Ports are read only by the destination's transport layer, so **no segment ever reaches the port**. TCP times out and keeps retransmitting; UDP data is simply lost. The application looks "down".
- It is also a security risk: **ARP spoofing**.
- Fix: the entry expires (ARP timeout), or a gratuitous ARP updates everyone.

### Q1(b')(ii) (2, OR): no flow control at the data link layer

> How does the absence of flow control at the data link layer lead to buffer overflows at the transport layer? Discuss the cascading effects.

The chain:

1. A fast sender floods a slow node, its buffers fill, and **frames are dropped**.
2. TCP sees losses, times out and **retransmits**, which adds even more load.
3. The transport layer's buffers overflow as well.
4. More duplicates and more reordering.
5. **Throughput collapses** (congestion collapse): the link is busy, but mostly with repeated data.

### Q2(a) (4.5): Go-Back-N windows

> In Go-Back-N ARQ, explain why the sender's window is 2ⁿ − 1 while the receiver's window is 1. How does the protocol handle (i) duplicate frames, (ii) lost frames, (iii) lost ACKs?

- **Why 2ⁿ − 1.** Take n = 2, so the sequence numbers are 0–3. If the window were 4: the sender sends 0, 1, 2, 3, and **all the ACKs are lost**. The receiver now expects 0 again. The sender times out and resends the old 0, and the receiver **accepts it as new**: a silent error. With a window of 3 (frames 0, 1, 2), the receiver expects 3, so a resent 0 is recognised as a duplicate.
- **Receiver window = 1.** GBN accepts frames strictly in order, so it only ever needs to hold the next expected frame.
- **(i) Duplicate frame:** discarded, and the last in-order frame is ACKed again.
- **(ii) Lost frame:** the frames after it arrive out of order and are discarded. The lost frame's timer expires, and the sender **goes back** and resends it and every frame after it.
- **(iii) Lost ACK:** ACKs are **cumulative**, so a later ACK covers it. If every ACK is lost, the timeout resends the window, and the receiver discards those as duplicates and ACKs again.

### Q2(b) (4.5): framing

> Encoding: A = 01000111, B = 11100011, FLAG = 01111110, ESC = 11100000. Show the bits sent for the frame A ESC D FLAG using (i) character count, (ii) flag bytes with byte stuffing, (iii) flags with bit stuffing.

Assume **D = B** (the paper gives no code for D) and an 8-bit ESC. **Write both assumptions in the paper.**

(i) **Character count:** 4 characters + the count byte itself = 5.

```
00000101 01000111 11100000 11100011 01111110
 count      A        ESC       B       FLAG
```

(ii) **Byte stuffing:** a FLAG at both ends, and an extra ESC in front of the data's ESC and the data's FLAG.

```
01111110 01000111 11100000 11100000 11100011 11100000 01111110 01111110
  FLAG      A     ESC(add)   ESC       B     ESC(add)   FLAG     FLAG
```

(iii) **Bit stuffing:** after five 1s in a row, insert a 0. There are two insertions: where A's `111` runs into ESC's `11`, and inside the data's FLAG.

```
sent: 01111110 0100011111010000011100011011111010 01111110
```

That is 34 data bits (32 + 2 stuffed zeros) between the two flags.

### Q2(b') (4.5, OR): window for 50% utilisation

> Full-duplex, error-free link. Data frame 2000 bits, ACK 10 bits, 1 Mbps, one-way propagation 100 ms. Find the minimum sender window for 50% utilisation.

```latex
\begin{aligned}
T_t &= 2 \text{ ms},\quad T_{ack} = 0.01 \text{ ms},\quad \text{Cycle} = 2 + 200 + 0.01 = 202.01 \text{ ms} \\
\frac{W \times 2}{202.01} &= 0.5 \;\Rightarrow\; W = 50.5 \;\Rightarrow\; \textbf{W = 51 frames (round up)}
\end{aligned}
```

### Q3(a) (4.5): RTS/CTS

> Describe how RTS/CTS in IEEE 802.11 avoids collisions caused by hidden terminals. Why can't it fully eliminate the exposed terminal problem?

**Hidden terminal:** A and C can both reach B but can't hear each other, so they collide at B.

```
A ---RTS(duration)--> B
A <--CTS(duration)--- B ---CTS---> C  (C hears CTS, sets NAV, stays quiet)
A ------DATA--------> B
A <-----ACK---------- B
```

- The **RTS** and **CTS** carry the duration of the whole exchange.
- The **CTS comes from the receiver**, so every station near B hears it, including the hidden C.
- Those stations set their **NAV** (virtual carrier sense) and stay silent for that time.
- Collisions can now only hit the tiny RTS frames, never the long data frame.

**Why exposed terminals remain:**

- The exposed station hears the RTS but not the CTS. It can't be sure that its own exchange will be safe, because the CTS and ACK frames travel back in the reverse direction and could collide. So it **stays silent anyway**, and the opportunity is wasted.
- RTS/CTS also adds overhead.

### Q3(b) (4.5): TDM stations

> TDM bus LAN: one slot per station per cycle. Slot = time for 100 bits + end-to-end propagation. 1 km, 2×10⁸ m/s, 10 Mbps. Find the maximum number of stations so that each gets 2/3 Mbps.

```latex
\text{Slot} = \frac{100}{10^7} + \frac{1000}{2\times10^8} = 10 + 5 = 15\ \mu s,\qquad
\frac{100}{15N\ \mu s} \ge \tfrac{2}{3}\text{ Mbps} \Rightarrow 15N \le 150 \Rightarrow \textbf{N = 10}
```

### Q3(b') (4.5, OR): pure ALOHA

> Pure ALOHA, 1000-bit frames, 2 Mbps, 600 attempts per second (Poisson). Find the throughput in frames/s and bits/s.

```latex
T = 0.5 \text{ ms},\; G = 600 \times 0.5\text{ ms} = 0.3,\; S = Ge^{-2G} = 0.3e^{-0.6} = 0.1646,\;
\frac{S}{T} = \textbf{329 frames/s} = \textbf{329.3 kbps}
```

### Q4(a) (4.5): same subnet?

> M = 100.10.5.2, N = 100.10.5.5, P = 100.10.5.6, mask 255.255.255.252. Which is true? (A) all three in the same subnet (B) M and N together, P apart (C) M and P together, N apart (D) all in different subnets.

A /30 mask means blocks of 4 addresses.

| Machine | Last octet AND 11111100 | Subnet |
| --- | --- | --- |
| M (.2) | 0 | **.0/30** |
| N (.5) | 4 | **.4/30** |
| P (.6) | 4 | **.4/30** |

**N and P share a subnet; M is alone.** None of the printed options says exactly this (the original GATE option was "only N and P are in the same subnet"), so write that statement as your answer.

### Q4(b) (4.5): NAT

> With several devices behind NAT, explain how IP addresses and ports are translated. Show a packet going from the inside network to the outside.

The inside network is 192.168.1.0/24, and the NAT's public IP is 200.24.5.8.

1. Host .10 sends **192.168.1.10:3345 → 25.8.2.10:80**.
2. NAT replaces the source with **200.24.5.8:5001** (a unique port) and records the mapping.
3. The reply comes back to **:5001**. NAT looks it up and sends it to 192.168.1.10:3345.

| Private IP:port | Public IP:port | Destination |
| --- | --- | --- |
| 192.168.1.10:3345 | 200.24.5.8:5001 | 25.8.2.10:80 |
| 192.168.1.11:3345 | 200.24.5.8:5002 | 25.8.2.10:80 |

Both hosts used the same inside port; NAT tells them apart with different public ports (this is PAT).

**Pros:** saves IPv4 addresses, hides the inside network.
**Cons:** outsiders can't start connections in; it breaks the end-to-end principle.

### Q4(b') (4.5, OR): special addresses

> (i) Purpose of 127.0.0.1; can it reach another host? (ii) A packet is sent to 0.0.0.0: what happens? (iii) 255.255.255.255 vs a directed broadcast like 192.168.1.255 in a /24. (iv) Purpose of 224.0.0.0/4. (v) Is 172.32.5.1 special?

**(i)** **Loopback**: the packet goes straight back up this host's own stack. Used for testing and for local services. It **can't** reach another host.

**(ii)** 0.0.0.0 means "this host / unspecified" and is valid only as a **source** (e.g. DHCP before an address is assigned). As a destination it is invalid and **dropped**.

**(iii)**

| 255.255.255.255 | 192.168.1.255 (/24) |
| --- | --- |
| Limited broadcast: the local network only | Directed broadcast: a specific network |
| Never forwarded by routers | Can be routed to that network |
| Used by DHCP discovery | Reaches every host of a remote subnet |

**(iv)** **Multicast** (class D, 224.0.0.0 – 239.255.255.255): one sender reaches a group of receivers. Examples: IPTV, and OSPF on 224.0.0.5.

**(v)** **Not special.** The private range is only 172.16 – 172.31, so 172.32.5.1 is an ordinary public address.

### Q5(a) (4.5): distance vector, unused links

> Links: R1–R2 6, R1–R3 3, R2–R3 2, R2–R4 7, R3–R5 9, R4–R5 1, R4–R6 8, R5–R6 3. With distance vector routing, after the tables stabilise, how many links are never used?

After convergence, data flows only along shortest paths.

- **R1–R2 (6):** R1 → R3 → R2 costs 3 + 2 = 5, which is less than 6. Never used.
- **R4–R6 (8):** R4 → R5 → R6 costs 1 + 3 = 4, which is less than 8. Never used.
- Every other link is on some shortest path. For example, R3–R5 is used by R1 → R5 (3 + 9 = 12, which beats 13 the other way).

**Answer: 2 links (R1–R2 and R4–R6).**

### Q5(b) (4.5): OSPF vs BGP

> Explain why OSPF can't be used for inter-domain routing while BGP is designed for it. Discuss their routing policies and how each handles routing information across organisations.

**Why not OSPF between domains:**

- **Scale:** it floods and stores the whole topology. Impossible for the entire internet.
- **Privacy:** organisations won't reveal their internal maps.
- **No policy:** it only picks the lowest cost and can't express business rules.
- **No common metric:** every organisation sets its own costs.

**Why BGP fits:**

- **Path vector:** it advertises only AS paths and hides everything inside each AS.
- **Policy-based:** each AS decides what to accept, what to prefer (local preference, AS-path length) and what to advertise.
- **No loops:** a router rejects any path that already contains its own AS.
- **Runs over TCP** (port 179) and scales.

| | OSPF | BGP |
| --- | --- | --- |
| Scope | Inside one AS | Between ASes |
| Type | Link state (Dijkstra) | Path vector |
| Knows | The full topology | Only AS paths |
| Chooses by | Lowest cost | **Policy** first |
| Runs on | IP (protocol 89) | TCP 179 |

### Q5(b') (4.5, OR): static vs dynamic routing, router B's table

> Differentiate static and dynamic routing. For the edges A–B 4, B–C 3, C–D 4, D–F 7, E–F 7, A–E 6, B–F 5, C–E 3, obtain router B's routing table using link state routing.

**Static vs dynamic:**

- **Static:** routes entered manually; no protocol overhead; doesn't adapt to failures. Suits small networks.
- **Dynamic:** routes learned automatically (RIP, OSPF); adapts to changes; costs overhead.

**Dijkstra from B:**

| Step | Finalised | A | C | D | E | F |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | B | 4 | **3** | ∞ | ∞ | 5 |
| 1 | C (3) | **4** | | 7 | 6 | 5 |
| 2 | A (4) | | | 7 | 6 | **5** |
| 3 | F (5) | | | 7 | **6** | |
| 4 | E (6) | | | **7** | | |
| 5 | D (7) | | | | | |

**B's table:**

| Destination | A | C | D | E | F |
| --- | --- | --- | --- | --- | --- |
| Cost | 4 | 3 | 7 | 6 | 5 |
| Next hop | A | C | C | C | F |

---

## Part 3: The other repeats (2021–2024)

### Unit 1

**★ Store-and-forward time** (2022 and 2023).

> 2023: 1 MBps network, a 1000 B message, 100 B header per packet, A → two switches → D (3 links). Find the total time for 1, 5, 10 and 20 packets.

**Formula:** time = (k + h − 1) × packet size ÷ bandwidth, with k packets over h links.

| Packets | Packet size | Time |
| --- | --- | --- |
| 1 | 1100 B | 3.3 ms |
| **5** | 300 B | **2.1 ms (minimum)** |
| 10 | 200 B | 2.4 ms |
| 20 | 150 B | 3.3 ms |

2022 is the same setup with 1, 10 and 20 packets: **3.3, 2.4 and 3.3 ms**.

**End-to-end delay** (2023: 1500 B packet, 3 links of 5000, 4000 and 1000 km, 2 Mbps, 2.5×10⁸ m/s, 3 ms per switch):

- Per link: transmission = 12000 bits ÷ 2 Mbps = 6 ms.
- Propagation: 20 + 16 + 4 = 40 ms.
- Total = 3 × 6 + 40 + 2 × 3 = **64 ms**.

**★ Virtual circuits** (2022 and 2024):

- A setup phase fixes one path. Every packet carries a VC number and follows that path, in order.
- **Different from circuit switching:** no bandwidth is reserved, the links are still shared, packets still queue, and each packet still carries a (small) header.

**★ Unguided bands** (2021, 2022, 2024):

| Band | Frequency | How it travels |
| --- | --- | --- |
| Ground wave | Below 2 MHz | Follows the earth's curve |
| **Sky wave** | 2–30 MHz | Bounces off the ionosphere, so it goes far (shortwave radio) |
| **Line of sight** | Above 30 MHz | Straight line; antennas must see each other (microwave, satellite) |

The higher the frequency, the more data it carries but the shorter the range.

**OSI vs TCP/IP** (2023):

| | OSI | TCP/IP |
| --- | --- | --- |
| Layers | 7 | 4 (or 5) |
| Session, presentation | Separate layers | Merged into application |
| Development | Model first, then protocols | Protocols first |
| Network layer service | Connection-oriented or connectionless | Connectionless only (IP) |

Data units: data, segment, packet, frame, bits.
Protocols: HTTP, FTP, SMTP, DNS; TCP, UDP; IP, ICMP, ARP; Ethernet, PPP.

**Transport protocol per application** (2022): multimedia UDP, file transfer TCP, DNS UDP, email TCP → **option (C)**.

### Unit 2

**★ CRC** (2022: message 11000, generator x³+x+1):

1. Divide 11000**000** by **1011** using XOR division.
2. The remainder is **100**.
3. Send **11000100**.

The receiver's remainder is 0 when there's no error. Flip any bit and the remainder isn't 0, so the error is caught.

**Checksum** (2023: 4365, AB1D, 02BC, 35FE):

- Sum with wrap-around = 273D → checksum = **D8C2**.
- Receiver, no error: **0000**.
- Receiver, if 02BC becomes 02DC: **FFDF**, not zero, so an error is detected.

**★ Stop-and-wait** (2021: frames 500 B at 80 Mbps, ACK 50 B at 8 Mbps, RTT 100 µs):

- 50 µs (frame) + 50 µs (ACK) + 100 µs (round trip) = 200 µs per frame.
- Throughput = 4000 bits ÷ 200 µs = **20 Mbps** (efficiency 25%).

**2024, lowest stop-and-wait utilisation:** **longer link and higher rate**. Utilisation is 1/(1 + 2a) with a = Tp/Tt, and both make a large.

**★ Fixed-window throughput** (2023: window 5, Tt = 50 ms, Tp = 200 ms, 1000 B packets):

- Cycle = 50 + 400 = 450 ms.
- Throughput = 5000 B ÷ 0.45 s = **11.1 KB/s**.

**★ Selective Repeat sequence-number bits** (2023 and 2024: 128 kbps, 150 ms one-way, 1 KB frames, 100% utilisation):

1. Tt = 8192 bits ÷ 128 kbps = 64 ms.
2. W = 1 + 2 × 150/64 = 5.7 → **6 frames**.
3. SR needs 2ⁿ ≥ 2W = 12, so **n = 4 bits**.

**★ GBN 2ⁿ − 1 vs SR 2ⁿ⁻¹** (2022): the GBN argument is in Q2(a) above. For SR, the receiver also has a window, so the old and new windows must not overlap. That limits the window to **half** the sequence space.

**Go-Back-3, every 6th transmission lost, 15 packets** (2024):

- Each loss also wastes the 2 frames already sent behind it.
- The run: 1–8 (6 lost), 6–11 (9 lost), 9–14 (12 lost), 12–15 (15 lost), 15.
- Total = **25 transmissions, i.e. 10 retransmissions**.

**Stop-and-wait vs GBN vs SR** (2023):

| | Stop-and-wait | GBN | SR |
| --- | --- | --- | --- |
| Sender window | 1 | 2ⁿ − 1 | 2ⁿ⁻¹ |
| Receiver window | 1 | 1 | 2ⁿ⁻¹ |
| On error, resends | 1 frame | Everything from the lost frame | Only the lost frame |
| Efficiency | Low | Medium | High |

**Bit rate vs baud rate** (2024):

- Bit rate = bits per second. Baud = signal changes per second.
- **Manchester:** baud = 2 × bit rate; a transition in the middle of every bit.
- **Differential Manchester:** a transition at the start of a bit means 0; no transition means 1.

### Unit 3

**★ More ALOHA** (2021 and 2024):

| Year | Frame | Rate | Attempts/s | G | Throughput |
| --- | --- | --- | --- | --- | --- |
| 2021 | 500 bits | 1 Mbps | 500 | 0.25 | 0.25e⁻⁰·⁵ = 0.152 → **303 frames/s** |
| 2024 | 1000 bits | 1 Mbps | 1000 | 1 | e⁻² = 0.135 → **135 frames/s** |

**Vulnerable time** (2021):

- Pure ALOHA = **2T**: a frame that started up to T earlier overlaps yours, and so does one that starts during yours.
- Slotted ALOHA = **T**: everyone starts on a slot boundary.
- So slotted's vulnerable time is half, and its maximum throughput doubles from 18.4% to 36.8%.

**★ CSMA/CD** (2022 and 2024: 100 Mbps, 1 km, minimum frame 1250 B; find the signal speed):

- Rule: Tt = 2Tp. Tt = 10,000 bits ÷ 100 Mbps = 100 µs, so Tp = 50 µs.
- Speed = 1 km ÷ 50 µs = **20,000 km/s**.
- **Definition:** sense the carrier before sending; keep listening while sending; on a collision, send a jam signal, then wait a random backoff (binary exponential).

**★ IFS and CSMA/CA** (2021, 2023, 2024):

- **IFS gives priority:** SIFS (ACK, CTS) < PIFS (PCF polling) < DIFS (normal data).
- **CSMA/CA sequence:** sense idle → wait DIFS → random backoff → send → wait for the ACK.
- **Why not CSMA/CD in wireless:** a station can't hear a collision while it is transmitting, and hidden stations exist.
- **PCF and DCF together** (2022): each period is split into a contention-free part (polling) and a contention part. PCF wins because PIFS < DIFS.

**Slotted ALOHA, maximum stations** (2022):

- Capacity = rate ÷ frame bits; useful throughput = 0.368 × capacity.
- N = that ÷ (frames per second per station).
- The scan blurs the channel rate; read as 50 kbps, with 500-bit frames and one frame every 5 s: 0.368 × 100 = 36.8 frames/s, ÷ 0.2 = **184 stations**.

### Unit 4

**★ ISP allocation** (2021, 2022, 2023, 2024).

**Method:**

1. Round each request up to a power of 2. Prefix = 32 − log₂(size).
2. Give out the **largest blocks first**, back to back.
3. Remaining = total − the sum of the blocks.

> 2021: 190.100.0.0/16 to groups A, B, C, D needing 8000, 16000, 4000 and 2000 addresses.

| Group | Size | Block | Range |
| --- | --- | --- | --- |
| B | 16384 | /18 | 190.100.0.0 – 63.255 |
| A | 8192 | /19 | 190.100.64.0 – 95.255 |
| C | 4096 | /20 | 190.100.96.0 – 111.255 |
| D | 2048 | /21 | 190.100.112.0 – 119.255 |

**Remaining: 34,816.**

- **2022** (32 × 512, 256 × 64, 128 × 32):
    - /23 each: 190.100.0.0 – 63.255.
    - /26 each: 190.100.64.0 – 127.255.
    - /27 each: 190.100.128.0 – 143.255.
    - **28,672 left.**
- **2023** (64 × 256, 128 × 128, 128 × 64):
    - /24 each: 190.100.0.0 – 63.255.
    - /25 each: 190.100.64.0 – 127.255.
    - /26 each: 190.100.128.0 – 159.255.
    - **24,576 left.**
- **2024** (245.248.128.0/20, half to A, a quarter to B):
    - A: **245.248.128.0/21** (128.0 – 135.255).
    - B: **245.248.136.0/22** (136.0 – 139.255).
    - The ISP keeps **1024** (140.0 – 143.255).

**★ Fragmentation**: data per fragment = (MTU − 20), rounded down to a multiple of 8.

| Year | Question | Answer |
| --- | --- | --- |
| 2024 | 1000 B datagram, MTU 100 | 980 ÷ 80 → **13 fragments**; the last = 20 + 20 = **40 B** |
| 2021 | 1200 B, MTU 150 | 1180 ÷ 128 → **10 fragments** |
| 2022 | 2100 B TCP message, networks with 1200 and 400 B payloads | Network 1: 1180 + 920. Network 2: 376 per fragment → 4 + 3 = 7 fragments → overhead **140 B** |

**Subnetting** (2023: 192.20.10.0 into 3 subnets, the second split in two):

- .0/25 → 128 addresses, 126 hosts, broadcast .127.
- .128/26 → 64 addresses, 62 hosts, broadcast .191.
- .192/26 → 64 addresses, 62 hosts, broadcast .255.

### Unit 5

**★ Distance vector: new table** (2024 for router C, 2023 for router F, with the same vectors).

- Vectors received: from B (5, 0, 8, 12, 6, 2); from D (16, 12, 6, 0, 9, 10); from E (7, 6, 3, 9, 0, 4).
- Rule: new cost = min over neighbours X of (delay to X + X's cost to the destination).

**2024, router C** (delays B 6, D 3, E 5):

| Destination | A | B | C | D | E | F |
| --- | --- | --- | --- | --- | --- | --- |
| Cost | 11 | 6 | 0 | 3 | 5 | 8 |
| Line | B | B | – | D | E | B |

**2023, router F** (delays B 9, D 6, E 3):

| Destination | A | B | C | D | E | F |
| --- | --- | --- | --- | --- | --- | --- |
| Cost | 10 | 9 | 6 | 6 | 3 | 0 |
| Line | E | B | E | D | E | – |

**★ Link state, router B** (2021 and 2022 figures): same method as Q5(b'). Make the Dijkstra step table, then the destination / cost / next-hop table. In 2023 it was asked for routers A and C.

**Hierarchical routing** (2024: 720 routers, 8 clusters × 9 regions × 10 routers):

- Entries = 10 (my region) + 8 (other regions in my cluster) + 7 (other clusters) = **25**, instead of 720.
- Why it's needed: smaller tables and less routing traffic.

**Token bucket** (2021, 2022, 2024; not in this year's syllabus):

- Burst length S = C ÷ (M − ρ).
- 2022: 16 ÷ (10 − 2) = **2 s**. Total time for 32 Mb = 2 s + (32 − 20) ÷ 2 = **8 s**.

---

## Writing for full marks

- **Numericals:** the formula, the numbers substituted, then the answer with units. Most marks are for the steps.
- **Theory:** a diagram, a table, then a one-line conclusion in bold.
- **Bad data in a question** (like 2025's D and its 9-bit ESC): write "Assume …" and carry on.
