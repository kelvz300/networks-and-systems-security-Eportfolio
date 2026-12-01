cat << 'EOF' > README.md
# Week 06: Binary Analysis & Symbolic Execution (Static Malware Triage)

## Overview
This seminar lab applies static binary analysis and early malware triage techniques in Python (`hashlib`, `re`, `pefile`, and `yara-python`) to a benign Windows Portable Executable (`Procmon.exe` from Microsoft Sysinternals) without executing the binary on macOS.

## Scripts & Evidence
* [`hash_calculator.py`](./hash_calculator.py) — Computes MD5, SHA1, and SHA256 hashes for `samples/Procmon.exe` and demonstrates the cryptographic avalanche effect on a modified copy.
* [`string_extractor.py`](./string_extractor.py) — Extracts printable ASCII strings (`>= 4` characters) from raw binary bytes.
* [`pe_inspector.py`](./pe_inspector.py) — Reads PE header values (`AddressOfEntryPoint`, `ImageBase`) and lists imported DLLs and API functions.
* [`yara_scanner.py`](./yara_scanner.py) — Compiles a YARA rule (`ContainsHTTP`) and scans `Procmon.exe` for matching patterns.
* [`static_triage.py`](./static_triage.py) — Combines hashing, string extraction, PE import inspection, regex URL/IP extraction, and YARA matching into a single triage workflow.
* ![Hashes and Strings Output](./hash_and_strings_output.png)
* ![PE and YARA Output](./pe_and_yara_output.png)
* ![Static Triage Output](./static_triage_output.png)

## Findings & Security Reflection
* **Hashes & Avalanche Effect:** `Procmon.exe` produced MD5 `dcf6fa094db38da96926ca0399e80b63`, SHA1 `b668c2457efc276ba4e4e42ea6b7e17de335678a`, and SHA256 `92725ab527576eca667bd9284004a516f32fa6ac6550376b91bb7a54efbe0df8`. Appending a single byte changed the SHA256 digest completely (`a2253bd061150ddc48576a5b8a07a516afae77921e18edde8bf848a88af1cf95`).
* **PE Structure & Imports:** Entry Point `0xaaa30`, Image Base `0x400000`, importing standard Windows libraries including `KERNEL32.dll`, `USER32.dll`, `ADVAPI32.dll`, `FLTLIB.DLL`, `WS2_32.dll`, and `ntdll.dll`.
* **IOCs & YARA:** Matched `ContainsHTTP` / `Simple`; extracted URLs include legitimate Microsoft PKI/CRL and Sysinternals links, while raw IP regex matching captured embedded binary byte sequences (`2.0.0.0`, `6.0.0.0`)—showing why static string/regex IOCs require validation and why dynamic analysis or sandboxing is needed alongside static triage when binaries are packed or obfuscated.
EOF
