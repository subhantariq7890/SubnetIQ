"""IPv4 subnet analysis using Python's standard library."""
from ipaddress import IPv4Address, IPv4Interface, IPv4Network

PRIVATE_NETWORKS = tuple(IPv4Network(n) for n in (
    "10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16"
))
SHARED_NETWORK = IPv4Network("100.64.0.0/10")
DOCUMENTATION_NETWORKS = tuple(IPv4Network(n) for n in (
    "192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24"
))


def classify_address(address: IPv4Address) -> str:
    """Distinguish RFC 1918 private addresses from other special ranges."""
    if any(address in net for net in PRIVATE_NETWORKS):
        return "Private (RFC 1918)"
    if address.is_loopback:
        return "Loopback"
    if address.is_link_local:
        return "Link-local"
    if address.is_multicast:
        return "Multicast"
    if address.is_unspecified:
        return "Unspecified"
    if address in SHARED_NETWORK:
        return "Shared address space (CGNAT)"
    if any(address in net for net in DOCUMENTATION_NETWORKS):
        return "Documentation"
    if address.is_reserved:
        return "Reserved"
    if address.is_global:
        return "Public / global"
    return "Special-use / non-global"


def analyze_subnet(ip: str, mask: str) -> dict:
    """Accept a dotted IPv4 address and prefix length or contiguous netmask."""
    ip = str(ip).strip()
    mask = str(mask).strip().removeprefix("/")
    if not ip or not mask:
        raise ValueError("Enter an IPv4 address and a CIDR prefix or subnet mask.")
    try:
        address = IPv4Address(ip)
    except ValueError as exc:
        raise ValueError("Enter a valid IPv4 address, such as 192.168.1.50.") from exc

    if mask.isascii() and mask.isdecimal():
        prefix = int(mask)
        if not 0 <= prefix <= 32:
            raise ValueError("CIDR prefix must be between 0 and 32.")
    else:
        try:
            bits = format(int(IPv4Address(mask)), "032b")
        except ValueError as exc:
            raise ValueError("Use a /0–/32 prefix or a dotted subnet mask.") from exc
        if "01" in bits:
            raise ValueError("The mask must contain contiguous network bits.")
        prefix = bits.count("1")

    interface = IPv4Interface(f"{address}/{prefix}")
    network = interface.network
    total = network.num_addresses
    if prefix <= 30:
        first, last, usable = network.network_address + 1, network.broadcast_address - 1, total - 2
        note = "Traditional subnet: network and broadcast addresses are excluded from usable hosts."
    elif prefix == 31:
        first, last, usable = network.network_address, network.broadcast_address, 2
        note = "/31 point-to-point (RFC 3021): both addresses are usable; no directed broadcast."
    else:
        first = last = network.network_address
        usable = 1
        note = "/32 host route: a single address; no separate network or broadcast host."

    return {
        "ip": str(address), "prefix": prefix, "cidr": str(network),
        "mask": str(network.netmask), "wildcard": str(network.hostmask),
        "network": str(network.network_address),
        "broadcast": str(network.broadcast_address) if prefix <= 30 else "Not applicable",
        "first_host": str(first), "last_host": str(last),
        "total_addresses": total, "usable_hosts": usable,
        "host_bits": 32 - prefix, "classification": classify_address(address),
        "ip_binary": format(int(address), "032b"),
        "mask_binary": format(int(network.netmask), "032b"),
        "note": note,
    }
