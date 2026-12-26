import unittest
from build import render

AI = "domain_set:\n  - ai.example.org\ndomain_suffix_set:\n  - sample.org\n"
TK = "domain_set:\n  - tk.example.org\ndomain_suffix_set:\n  - sample.net\n"


class BuildTests(unittest.TestCase):
    def test_matching_types(self):
        files = render({"AI": AI, "TikTok": TK})
        self.assertEqual(len(files), 4)
        self.assertEqual(files["Rules/Surge/AI.list"].split("\n", 1)[1],
                         "DOMAIN,ai.example.org\nDOMAIN-SUFFIX,sample.org\n")
        self.assertEqual(files["Rules/Clash/TikTok.yaml"].split("\n", 1)[1],
                         "payload:\n  - 'DOMAIN,tk.example.org'\n  - 'DOMAIN-SUFFIX,sample.net'\n")

    def test_invalid_input(self):
        for bad in ["", AI + AI, AI + "  - sample.org\n", AI + "ip_cidr_set:\n",
                    AI.replace("ai.example.org", "127.0.0.1"), AI + "  - *.org\n",
                    AI + "  - test.org,DIRECT\n", AI.replace("  - sample.org", "")]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                render({"AI": bad, "TikTok": TK})

    def test_overlap_and_label_boundary(self):
        for host in ["ai.example.org", "sub.sample.org", "sample.org"]:
            with self.subTest(host=host), self.assertRaises(ValueError):
                render({"AI": AI, "TikTok": TK.replace("tk.example.org", host)})
        render({"AI": AI, "TikTok": TK.replace("tk.example.org", "notsample.org")})


if __name__ == "__main__":
    unittest.main()
