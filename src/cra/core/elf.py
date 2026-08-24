"""Pure-stdlib ELF hardening parser. Verified against readelf.

NX      from PT_GNU_STACK not executable
PIE     from ET_DYN + PT_INTERP
canary  from __stack_chk_fail reference
RELRO   from PT_GNU_RELRO (partial) + BIND_NOW (full)
"""

import struct
from dataclasses import dataclass
from typing import List, Optional

from .rootfs import is_elf

PT_INTERP = 3
PT_DYNAMIC = 2
PT_GNU_STACK = 0x6474E551
PT_GNU_RELRO = 0x6474E552
PF_X = 1
ET_DYN = 3
DT_BIND_NOW = 24
DT_FLAGS = 30
DT_FLAGS_1 = 0x6FFFFFFB
DF_BIND_NOW = 0x8
DF_1_NOW = 0x1


@dataclass
class ElfHardening:
    path: str
    nx: bool = False
    pie: bool = False
    canary: bool = False
    relro: str = "none"  # none | partial | full

    def missing(self) -> List[str]:
        m = []
        if not self.nx:
            m.append("NX")
        if not self.pie:
            m.append("PIE")
        if not self.canary:
            m.append("canary")
        if self.relro != "full":
            m.append("RELRO(%s)" % self.relro)
        return m


def parse(path: str, data: bytes) -> Optional[ElfHardening]:
    try:
        if not is_elf(data):
            return None
        bits = 64 if data[4] == 2 else 32
        endian = "<" if data[5] == 1 else ">"
        e_type = struct.unpack_from(endian + "H", data, 16)[0]

        if bits == 32:
            e_phoff = struct.unpack_from(endian + "I", data, 28)[0]
            e_phentsize = struct.unpack_from(endian + "H", data, 42)[0]
            e_phnum = struct.unpack_from(endian + "H", data, 44)[0]
        else:
            e_phoff = struct.unpack_from(endian + "Q", data, 32)[0]
            e_phentsize = struct.unpack_from(endian + "H", data, 54)[0]
            e_phnum = struct.unpack_from(endian + "H", data, 56)[0]

        h = ElfHardening(path=path)
        gnu_stack_seen = False
        has_interp = False
        dyn_seg = None

        for i in range(e_phnum):
            off = e_phoff + i * e_phentsize
            if off + e_phentsize > len(data):
                break
            p_type = struct.unpack_from(endian + "I", data, off)[0]
            if bits == 32:
                p_flags = struct.unpack_from(endian + "I", data, off + 24)[0]
                p_offset = struct.unpack_from(endian + "I", data, off + 4)[0]
                p_filesz = struct.unpack_from(endian + "I", data, off + 16)[0]
            else:
                p_flags = struct.unpack_from(endian + "I", data, off + 4)[0]
                p_offset = struct.unpack_from(endian + "Q", data, off + 8)[0]
                p_filesz = struct.unpack_from(endian + "Q", data, off + 32)[0]

            if p_type == PT_GNU_STACK:
                gnu_stack_seen = True
                h.nx = (p_flags & PF_X) == 0
            elif p_type == PT_INTERP:
                has_interp = True
            elif p_type == PT_GNU_RELRO:
                h.relro = "partial"
            elif p_type == PT_DYNAMIC:
                dyn_seg = (p_offset, p_filesz)

        if not gnu_stack_seen:
            h.nx = False
        h.pie = (e_type == ET_DYN) and has_interp
        if h.relro == "partial" and dyn_seg and _bind_now(data, dyn_seg, bits, endian):
            h.relro = "full"
        h.canary = b"__stack_chk_fail" in data
        return h
    except (struct.error, IndexError):
        return None


def _bind_now(data, dyn_seg, bits, endian) -> bool:
    off, size = dyn_seg
    entry = 8 if bits == 32 else 16
    fmt = endian + ("II" if bits == 32 else "QQ")
    for i in range(size // entry):
        pos = off + i * entry
        if pos + entry > len(data):
            break
        d_tag, d_val = struct.unpack_from(fmt, data, pos)
        if d_tag == DT_BIND_NOW:
            return True
        if d_tag == DT_FLAGS and (d_val & DF_BIND_NOW):
            return True
        if d_tag == DT_FLAGS_1 and (d_val & DF_1_NOW):
            return True
        if d_tag == 0:
            break
    return False
