# Network Security — Lab 1

**Student:** Meryem Assili  
**Student ID:** 71/10/00156

## Overview

This repository contains the Python implementations developed for Network Security Lab 1. The laboratory focuses on TCP socket programming, HTTP APIs, TLS and mutual TLS authentication, HTTP/3 over QUIC, and Tor v3 onion services.

All five tasks successfully passed the official laboratory tests.

## Requirements

- Python 3.13
- Python standard library
- `aioquic` (version 1.9.2) for HTTP/3
- OpenSSL for TLS certificate generation
- Tor Expert Bundle for the onion service
- WireGuard for connectivity to the laboratory network

Install the additional Python dependency using:

`pip install aioquic==1.9.2`

## Task 1 — TCP Line-Based Server

**Files:** `server.py`, `client.py`  
**Port:** TCP 9001

A multithreaded TCP server supporting line-based communication and the following commands:

- `PING` — Returns `PONG`.
- `ECHO` — Returns the supplied message.
- `SET` — Stores a key-value pair.
- `GET` — Retrieves a stored value.

Shared data is protected using a threading lock, allowing concurrent client connections.

**Run:** `python server.py`

The client can be tested using `python client.py`.

## Task 2 — HTTP Mini API

**File:** `http_server.py`  
**Port:** TCP 8080

An HTTP server providing a small REST-style API.

Implemented endpoints:

- `GET /` — Returns HTTP 200.
- `GET /echo?msg=hello` — Returns a JSON response.
- `POST /notes` — Creates a note.
- `GET /notes/{id}` — Retrieves a note.
- `DELETE /notes/{id}` — Deletes a note.

The server handles HTTP status codes including 200, 201, 204, 400, 404, 405 and 415.

**Run:** `python http_server.py`

## Task 3 — HTTPS, TLS and mTLS

**Files:** `http_server2.py`, `mtls_server.py`  
**Ports:** TCP 8443 and TCP 8444

This task implements HTTPS communication and certificate-based authentication.

The HTTPS server on port 8443 supports login sessions with cookies marked `Secure` and `HttpOnly`.

The mTLS server on port 8444 requires a valid client certificate issued by the configured certificate authority. The `/whoami` endpoint returns the authenticated client's certificate Common Name.

**Run:**

- `python http_server2.py`
- `python mtls_server.py`

The servers require a matching TLS certificate and private key in the `certs` directory, as well as the course CA certificate for mTLS.

Private keys are intentionally excluded from version control.

## Task 4 — HTTP/3 over QUIC

**Files:** `https_4433.py`, `quic_server.py`  
**Ports:** TCP 4433 and UDP 4433

This task implements HTTP/1.1 over TLS and HTTP/3 over QUIC.

The HTTPS server advertises HTTP/3 availability through the `Alt-Svc` response header.

Both implementations support the `/proto` endpoint and the `/hash` endpoint, which computes a SHA-256 digest of the submitted request body.

The QUIC implementation supports concurrent HTTP/3 streams using the `aioquic` library.

**Run in separate terminals:**

- `python https_4433.py`
- `python quic_server.py`

A valid TLS certificate and corresponding private key are required.

## Task 5 — Tor v3 Onion Hidden Service

**File:** `onion_server.py`  
**Ports:** TCP 8091 (local onion backend) and TCP 8090 (VPN-accessible endpoint)

A Tor v3 onion service configured with client authorization.

The application implements:

- `GET /` — Returns HTTP 200 through the onion service.
- `POST /claim` — Receives and stores a token through Tor.
- `GET /claim` — Returns the latest token through the VPN endpoint on port 8090.

The two Python HTTP servers share token state using a thread-safe variable.

Tor forwards the onion service's virtual port 80 to `127.0.0.1:8091`. Client authorization is configured using the course-provided `.auth` file in the onion service's `authorized_clients` directory.

**Run:** `python onion_server.py`

Tor must also be running with the appropriate hidden-service configuration, and WireGuard must be connected for VPN-based testing.

## Security Notes

Private TLS keys, Tor hidden-service keys, VPN configurations, authentication tokens, and session files must not be committed to the repository.

The `.gitignore` file excludes local development files and sensitive configuration directories.

## Laboratory Results

| Task | Result |
|---|---|
| Task 1 — TCP Server | PASSED |
| Task 2 — HTTP Mini API | PASSED |
| Task 3 — HTTPS/TLS/mTLS | PASSED |
| Task 4 — HTTP/3 QUIC | PASSED |
| Task 5 — Onion Hidden Service | PASSED |

All five tasks were successfully validated using the official Network Security laboratory platform.
