"""IPv4 subnet calculator - by Liviu Holivia."""
import ipaddress, sys

def describe(cidr: str) -> dict:
    net = ipaddress.ip_network(cidr, strict=False)
    return {
        "network": str(net.network_address),
        "broadcast": str(net.broadcast_address),
        "netmask": str(net.netmask),
        "prefix": f"/{net.prefixlen}",
        "total_addresses": net.num_addresses,
        "usable_hosts": max(net.num_addresses - 2, 0),
        "first_host": str(net.network_address + 1) if net.num_addresses > 2 else "-",
        "last_host": str(net.broadcast_address - 1) if net.num_addresses > 2 else "-",
        "private": net.is_private,
    }

if __name__ == "__main__":
    cidr = sys.argv[1] if len(sys.argv) > 1 else "192.168.1.0/24"
    for k, v in describe(cidr).items():
        print(f"{k}: {v}")
