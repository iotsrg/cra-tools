"""Smoke tests: catalog loads, checks fire on a crafted rootfs."""

import os
import struct
import tempfile

from cra.core import catalog
from cra.checks import accounts, secrets, services
from cra.core import elf


def test_catalog_loads():
    cat = catalog.load()
    assert cat["requirements"]
    assert all("id" in r and "ref" in r for r in cat["requirements"])


def test_accounts_flags_empty_password(tmp_path):
    etc = tmp_path / "etc"
    etc.mkdir()
    (etc / "passwd").write_text("root::0:0:root:/root:/bin/sh\n")
    hits = accounts.run(str(tmp_path), {})
    assert any("root" in h for h in hits)


def test_secrets_flags_private_key(tmp_path):
    (tmp_path / "id_rsa").write_text(
        "-----BEGIN RSA PRIVATE KEY-----\nx\n-----END RSA PRIVATE KEY-----\n"
    )
    hits = secrets.run(str(tmp_path), {})
    assert any("private key" in h for h in hits)


def test_services_flags_telnetd(tmp_path):
    (tmp_path / "telnetd").write_bytes(b"\x7fELF stub")
    hits = services.run(str(tmp_path), {})
    assert any("telnetd" in h for h in hits)


def test_elf_parser_on_minimal_header():
    # ET_DYN, 64-bit, LE, zero program headers -> parses without crashing
    data = bytearray(64)
    data[:4] = b"\x7fELF"
    data[4] = 2  # 64-bit
    data[5] = 1  # LE
    struct.pack_into("<H", data, 16, 3)  # e_type = ET_DYN
    h = elf.parse("x", bytes(data))
    assert h is not None
    assert h.relro == "none"
