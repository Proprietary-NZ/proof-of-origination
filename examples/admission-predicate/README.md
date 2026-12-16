# Standalone admission-predicate research example

Discussion draft supplement | Proprietary | 16 December 2026

This is a standalone x86-64 GNU assembler decision predicate, unchanged from the internal v0.3 experiment, and a new finite checker. It does not perform authentication, encryption, network access, state management, key establishment or business execution. It is not a firewall or deployable protocol.

Run on Linux x86-64 with GCC and Python 3: `python3 check.py` (also `python3 -O check.py`). Output reports the source, compiled object and checker hashes, runtime, Python optimisation level (`python_optimize`), and finite outcome counts. The checker inputs are deliberately in the native ABI range; these tests do not establish caller validation. The expected function is newly written from the stated decision contract, not an independently approved oracle. No actual credentials or messages are needed.

Contract: four flags must each equal exactly 1; the expected and received unsigned 64-bit sequence must match; 2^64-1 is exhausted. Return 0 means only the specified predicate passed. Codes 1–4 identify the first failing flag, 5 a mismatch, 6 exhaustion. An external caller must validate exact types, ranges and trusted evidence before FFI, and must interpret the result without granting execution authority.

The larger experimental receiver is deliberately excluded: known caller-default, integer-conversion and state/recovery defects remain unresolved. No production deployment, assurance or support is offered. Copyright (c) 2026 Michael Simpson — Proprietary. The included source and checker are provided under the MIT Licence (see LICENSE). Independent testing, adaptation and development are invited while our own verification programme continues. Further findings will accompany subsequent paper revisions. Research feedback and responsible vulnerability reports: research@proprietary.co.nz. No payment or continuing relationship is required; voluntary contributions are welcomed.

The included `mutant_control.json` records a separate adverse control: narrowing the sequence comparison to 32 bits in a disposable copy caused both runtimes to return failure. No mutant source or binary is included. The original source remains unchanged. This is one selected fault, not evidence of universal test adequacy.

The papers also discuss earlier, separately archived envelope experiments. Their full harness and private review records are not supplied with this supplement. The reported outcomes are evidence summaries; only this native-predicate subset is independently rerunnable from the supplied files.
