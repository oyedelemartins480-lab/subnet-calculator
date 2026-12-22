"""IPv4 subnet maths with bit operations, no ipaddress module."""
import sys


def to_int(ip):
    parts = [int(p) for p in ip.split(".")]
    if len(parts) != 4 or not all(0 <= p <= 255 for p in parts):
        raise ValueError(f"bad address: {ip}")
    return int.from_bytes(bytes(parts), "big")


def to_ip(n):
    return ".".join(map(str, n.to_bytes(4, "big")))


def describe(cidr):
    ip, bits = cidr.split("/")
    bits = int(bits)
    if not 0 <= bits <= 32:
        raise ValueError("prefix must be 0-32")
    mask = (0xFFFFFFFF << (32 - bits)) & 0xFFFFFFFF
    network = to_int(ip) & mask
    broadcast = network | (~mask & 0xFFFFFFFF)
    usable = bits <= 30
    return {"mask": to_ip(mask), "network": to_ip(network), "broadcast": to_ip(broadcast),
            "first host": to_ip(network + usable), "last host": to_ip(broadcast - usable),
            "hosts": 2 ** (32 - bits) - (2 if usable else 0)}


if __name__ == "__main__":
    cidr = sys.argv[1] if len(sys.argv) > 1 else "192.168.10.77/26"
    print(cidr)
    for k, v in describe(cidr).items():
        print(f"  {k:11} {v}")
