"""Build Surge and Mihomo rules from the public Egern domain lists. Python 3.10+."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
TYPES = {"domain_set": "DOMAIN", "domain_suffix_set": "DOMAIN-SUFFIX"}
LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")


def parse(text, name):
    # Deliberately accept only the repository's two-key block-list YAML subset.
    # Unknown keys, inline data, IP addresses and wildcards must fail loudly.
    group = None
    seen = set()
    entries = {}
    for line_no, raw in enumerate(text.splitlines(), 1):
        line = re.sub(r"(^| +)#.*", "", raw).rstrip()
        if not line:
            continue
        if line.endswith(":") and line[:-1] in TYPES:
            group = line[:-1]
            if group in seen:
                raise ValueError(f"{name}:{line_no}: duplicate section")
            seen.add(group)
            continue
        item = re.fullmatch(r"  - ([a-z0-9.-]+)", line)
        if not group or not item:
            raise ValueError(f"{name}:{line_no}: unsupported YAML or invalid domain")
        host = item[1]
        labels = host.split(".")
        if (len(host) > 253 or len(labels) < 2 or labels[-1].isdigit()
                or not all(LABEL.fullmatch(x) for x in labels)):
            raise ValueError(f"{name}:{line_no}: invalid host")
        if host in entries:
            raise ValueError(f"{name}:{line_no}: duplicate host")
        entries[host] = TYPES[group]
    if not entries or seen != set(TYPES) or set(entries.values()) != set(TYPES.values()):
        raise ValueError(f"{name}: missing or empty section")
    return entries


def render(sources):
    groups = {name: parse(text, name) for name, text in sources.items()}
    owners = {}
    for name, entries in groups.items():
        for host in entries:
            if host in owners:
                raise ValueError(f"duplicate across lists: {host}")
            owners[host] = name
    for host in owners:
        labels = host.split(".")
        for i in range(1, len(labels)):
            parent = ".".join(labels[i:])
            if parent in owners and groups[owners[parent]][parent] == "DOMAIN-SUFFIX":
                raise ValueError(f"overlap: {parent} covers {host}")
    result = {}
    for name, entries in groups.items():
        header = f"# Generated from Rules/Egern/{name}.yaml by scripts/build.py. Edit the source only.\n"
        lines = [f"{kind},{host}" for host, kind in entries.items()]
        result[f"Rules/Surge/{name}.list"] = header + "".join(x + "\n" for x in lines)
        result[f"Rules/Clash/{name}.yaml"] = header + "payload:\n" + "".join(
            f"  - '{x}'\n" for x in lines)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify without writing")
    args = parser.parse_args()
    sources = {n: (ROOT / "Rules/Egern" / f"{n}.yaml").read_text(encoding="utf-8")
               for n in ("AI", "TikTok")}
    outputs = render(sources)  # validate both before touching any output
    changed = []
    for rel, data in outputs.items():
        path = ROOT / rel
        if path.is_symlink() or path.resolve() != path:
            raise ValueError(f"unexpected symlink: {rel}")
        if not path.exists() or path.read_bytes() != data.encode():
            changed.append(rel)
    if args.check and changed:
        raise SystemExit("stale output: " + ", ".join(changed))
    for rel in changed:
        path = ROOT / rel
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_bytes(outputs[rel].encode())
    print(f"Validated {len(outputs)} outputs, wrote {len(changed)}.")


if __name__ == "__main__":
    main()
