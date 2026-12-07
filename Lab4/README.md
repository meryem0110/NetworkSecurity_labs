# Network Security — Lab 4

## Overview

This laboratory focused on Bluetooth Low Energy (BLE) security, with particular attention to communication protocols, application-layer protection mechanisms, and weaknesses in smart lock authentication.

The exercises involved analyzing BLE traffic, identifying protocol characteristics, and developing Python scripts to reproduce and test selected communication operations.

## Task 2 — BLE Smart Lock

The second task involved analyzing a BLE smart lock that did not require Bluetooth pairing and relied on application-layer protection for its commands.

The lock used a challenge-response mechanism with a command counter and a four-byte random challenge.

The implementation was developed in Python using the standard libraries `socket`, `struct`, `zlib`, and `itertools`.

The main operations included:

- Receiving and parsing BLE notifications transported over TCP.
- Extracting the challenge from handle `0x0012`.
- Constructing an 11-byte command frame containing the opcode, counter, challenge, and CRC-32.
- Applying XOR encryption with the key recovered from the provided capture.
- Sending the encrypted command to handle `0x0015`.
- Processing status notifications received from handle `0x0017`.

The server listens on TCP port 9101 and communicates with the laboratory checker through the WireGuard VPN.

## Testing and Results

The implementation was tested using dedicated Python scripts for frame generation, XOR processing, and TCP communication.

The official checker confirmed two successful unlock operations, including a second attempt with a new challenge.

**Task 1 — BLE GATT Log:** netsec{d08b7ba2aef747f76d841279100d49b1}
**Task 2 — BLE Smart Lock:** netsec{cr32_1s_n0t_4_m4c_374d7f2c}

## Files

- `task2.py` — Smart lock communication and command implementation.
- `gatt_log.py` — BLE-related logging and analysis.
- `test_frame.py` — Frame construction and CRC verification.
- `test_xor.py` — XOR processing tests.
- `test_tcp.py` — TCP connectivity tests.

## Security Notes

The laboratory demonstrates how insufficient application-layer protection may allow unauthorized operations, even when a device uses challenge-response authentication.

The scripts are intended for the authorized Network Security laboratory environment.