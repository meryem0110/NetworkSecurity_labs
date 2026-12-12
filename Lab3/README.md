
# Network Security - Lab 3

## Overview

This laboratory focused on Wi-Fi security, WPA2-PSK authentication, and the analysis of the KRACK (Key Reinstallation Attack) vulnerability.

The activities were performed using Wireshark, TShark, Aircrack-ng, and Python.

Both tasks successfully passed the official laboratory tests.

## Task 1 - WPA2-PSK Analysis

The first task involved examining wireless network authentication and investigating a WPA2-PSK passphrase.

The exercise used Aircrack-ng and a predefined passphrase format to analyze the captured authentication traffic.

## Task 2 - KRACK Analysis

The second task focused on understanding the consequences of nonce reuse in WPA2 encryption.

Using a Wi-Fi packet capture, two encrypted packets were identified and extracted for further analysis.

The Python script `krack.py` processes hexadecimal data extracted from packets 192 and 425, together with a known plaintext file.

The script applies an XOR operation to recover the corresponding plaintext and searches for the laboratory flag.

### Required Input Files

- `c192.hex` - Hexadecimal data extracted from packet 192.
- `c425.hex` - Hexadecimal data extracted from packet 425.
- `expense-form.txt` - Known plaintext used in the analysis.

The current script expects these files in the user's Downloads directory.

### Execution

`python krack.py`

## Results

The laboratory demonstrated how weaknesses associated with nonce reuse can undermine the confidentiality of encrypted wireless communications.

The exercises involved WPA2-PSK password analysis and the recovery of plaintext from captured encrypted traffic.

Both tasks passed the official Network Security laboratory tests.

### Flags Obtained

**Task 1 - WPA2-PSK**

`netsec{81f2e8756d64f07c48b1eb6fb4716190}`

**Task 2 - KRACK**

`netsec{c404583e6823216e80adc3885aa0c35c}`

## Security Notes

The repository contains only the analysis script. Captured traffic and potentially sensitive authentication material are not included.