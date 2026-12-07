# Network Security — Lab 2

## Overview

This laboratory focused on network traffic analysis using Wireshark and TShark. The main objectives were to analyze TCP connections, inspect HTTP traffic, investigate TLS handshakes, and correlate network activity using packet-level information.

Both tasks were completed successfully.

## Task 1 — TCP/NAT Analysis

**Tools:** Wireshark, TShark
**Capture:** TCP/HTTP packet capture

The first task involved identifying a TCP connection associated with an HTTP administrative login request.

The analysis included:

- Inspecting TCP conversations and identifying the relevant connection.
- Locating the `POST /admin/login` request at frame 682.
- Examining the TCP handshake, source and destination addresses, and ports.
- Analyzing HTTP `X-Trace` headers.
- Reconstructing the first flag from the relevant trace fragments.

Useful Wireshark display filters:

`http.request`

`http.request.method == "POST"`

`http.request.uri == "/admin/login"`

`tshark` can also be used to list HTTP requests:

`"C:\Program Files\Wireshark\tshark.exe" -r "capture.pcap" -Y "http.request"`

## Task 2 — TLS/JA4 Analysis

**Tools:** Wireshark, TShark
**Capture:** TLS packet capture

The second task focused on analyzing TLS metadata to identify and correlate suspicious encrypted connections.

The analysis included:

- Inspecting TLS ClientHello messages.
- Identifying the Server Name Indication (SNI).
- Examining JA4 fingerprints.
- Correlating TLS connections with matching characteristics.
- Reconstructing the second flag from the relevant traffic.

**Identified SNI:** `231018.syncbridge.example`

**Identified JA4:** `t13d1516h2_8daaf6152771_9829734ff3cf`

Useful Wireshark display filters:

`tls.handshake.type == 1`

`tls.handshake.extensions_server_name == "231018.syncbridge.example"`

## Results

Both tasks passed the official Network Security laboratory tests.

**Task 1 flag:** `netsec{c9c6deaf53b3c18bd02028fcb19d1198d99c654edc253160}`

**Task 2 flag:** `netsec{3a21522a5daf1c627ddfe655857cfea69bbfdedcc7231018}`

##
