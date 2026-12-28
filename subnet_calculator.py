"""IPv4 subnet calculator - by Liviu Holivia."""
import ipaddress, sys

PRIVATE_RANGES = [
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
]

def describe(cidr: str) -> dict:
    net = ipaddress.ip_network(cidr, strict=False)
    if net.prefixlen == 31:  # RFC 3021 point-to-point link
        usable, first, last = 2, net.network_address, net.broadcast_address
    elif net.prefixlen == 32:
        usable, first, last = 1, net.network_address, net.network_address
    else:
        usable = net.num_addresses - 2
        first, last = net.network_address + 1, net.broadcast_address - 1
    return {
        "network": str(net.network_address),
        "broadcast": str(net.broadcast_address),
        "netmask": str(net.netmask),
        "prefix": f"/{net.prefixlen}",
        "total_addresses": net.num_addresses,
        "usable_hosts": usable,
        "first_host": str(first),
        "last_host": str(last),
        "private": any(net.subnet_of(r) for r in PRIVATE_RANGES),
    }

if __name__ == "__main__":
    cidr = sys.argv[1] if len(sys.argv) > 1 else "192.168.1.0/24"
    try:
        result = describe(cidr)
    except ValueError:
        print(f"Invalid address: {cidr}. Example: 192.168.1.10/24")
        sys.exit(1)
    for k, v in result.items():
        print(f"{k}: {v}")
