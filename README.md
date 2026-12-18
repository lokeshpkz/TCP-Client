# TCP-Client

**Multi-Threaded Python TCP Socket Client with Protobuf, AES & Telegram Bot Support**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB.svg)](https://www.python.org/)

TCP-Client is a modular, multi-threaded Python socket client built with `socket`, Protocol Buffers (`MajorLoginRes_pb2.py`, `output_pb2.py`), AES encryption (`pycryptodome`), JWT authentication (`PyJWT`), and `pyTelegramBotAPI` integration.

> **Security Note:** Never commit live account credentials (`accs.json`) or Telegram bot tokens to public repositories.
>
> **Disclaimer:** Provided for educational and network protocol research purposes only.

---

## Features

- **Modular Core Architecture**:
  - `src/core/auth.py` — Authentication and token handling.
  - `src/core/ff_client.py` — Socket connection and packet lifecycle management.
  - `src/core/game_functions.py` — Protocol interaction helpers.
  - `src/packet_builder.py` — Binary packet assembly with AES padding/encryption.
- **Protobuf Serialization**: Uses compiled Protocol Buffer schemas in `src/protobuf/`.
- **Telegram Integration**: Supports command/bot workflows via `pyTelegramBotAPI`.

---

## Requirements

- Python 3.10+
- Dependencies in `requirements.txt` (`PyJWT`, `httpx`, `requests`, `pyTelegramBotAPI`, `pycryptodome`, `protobuf`, `psutil`, `flask`)

---

## Getting Started

1. **Clone the repository**
   ```bash
   git clone https://github.com/lokeshpkz/TCP-Client.git
   cd TCP-Client
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure accounts & constants**
   Configure your local `accs.json` and settings in `src/config/constants.py` (keep real credentials out of git).

4. **Run the client**
   ```bash
   python main.py
   ```

---

## Project Structure

```text
TCP-Client/
├── main.py
├── requirements.txt
├── accs.json
└── src/
    ├── api/external_apis.py
    ├── config/constants.py
    ├── core/
    │   ├── auth.py
    │   ├── ff_client.py
    │   └── game_functions.py
    ├── packet_builder.py
    ├── protobuf/
    └── utils/
```

---

## Contributing & Security

- Review [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
- Report security issues privately via [SECURITY.md](SECURITY.md).

## License

Licensed under the [MIT License](LICENSE).
