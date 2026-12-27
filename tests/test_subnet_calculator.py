import unittest
from subnet_calculator import analyze_subnet


class SubnetTests(unittest.TestCase):
    def test_home_lab(self):
        r = analyze_subnet("192.168.100.10", "/24")
        self.assertEqual(r["cidr"], "192.168.100.0/24")
        self.assertEqual(r["broadcast"], "192.168.100.255")
        self.assertEqual(r["first_host"], "192.168.100.1")
        self.assertEqual(r["last_host"], "192.168.100.254")
        self.assertEqual(r["usable_hosts"], 254)
        self.assertEqual(r["classification"], "Private (RFC 1918)")

    def test_subdivision(self):
        r = analyze_subnet("10.10.8.75", "255.255.255.192")
        self.assertEqual(r["cidr"], "10.10.8.64/26")
        self.assertEqual(r["broadcast"], "10.10.8.127")
        self.assertEqual(r["usable_hosts"], 62)
        self.assertEqual(r["wildcard"], "0.0.0.63")

    def test_point_to_point(self):
        r = analyze_subnet("172.16.0.40", "/31")
        self.assertEqual(r["usable_hosts"], 2)
        self.assertEqual(r["first_host"], "172.16.0.40")
        self.assertEqual(r["last_host"], "172.16.0.41")
        self.assertEqual(r["broadcast"], "Not applicable")

    def test_host_route(self):
        r = analyze_subnet("8.8.8.8", "32")
        self.assertEqual(r["usable_hosts"], 1)
        self.assertEqual(r["first_host"], r["last_host"])
        self.assertEqual(r["classification"], "Public / global")

    def test_zero_prefix(self):
        r = analyze_subnet("8.8.8.8", "0")
        self.assertEqual(r["total_addresses"], 4294967296)
        self.assertEqual(r["usable_hosts"], 4294967294)

    def test_invalid_inputs(self):
        for ip, mask in [("999.1.1.1", "24"), ("2001:db8::1", "24"), ("1.2.3.4", "33"), ("1.2.3.4", "255.0.255.0"), ("1.2.3.4", "0.0.0.255"), ("1.2.3.4", "")]:
            with self.subTest(ip=ip, mask=mask):
                with self.assertRaises(ValueError):
                    analyze_subnet(ip, mask)

    def test_special_use(self):
        self.assertEqual(analyze_subnet("127.0.0.1", "8")["classification"], "Loopback")
        self.assertEqual(analyze_subnet("192.0.2.1", "24")["classification"], "Documentation")
        self.assertEqual(analyze_subnet("100.64.1.1", "10")["classification"], "Shared address space (CGNAT)")
        self.assertEqual(analyze_subnet("169.254.1.1", "16")["classification"], "Link-local")

    def test_binary(self):
        r = analyze_subnet("192.168.1.50", "24")
        self.assertEqual(len(r["ip_binary"]), 32)
        self.assertEqual(r["mask_binary"], "1" * 24 + "0" * 8)


if __name__ == "__main__":
    unittest.main()
