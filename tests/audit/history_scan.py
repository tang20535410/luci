"""Limited pattern-based secret scan of all reachable Git blobs; do not print matches."""
import re
import subprocess

patterns = [
    re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    re.compile(rb"\bgh[pousr]_[A-Za-z0-9]{30,}\b"),
    re.compile(rb"\bAKIA[A-Z0-9]{16}\b"),
    re.compile(rb"\bsk-[A-Za-z0-9_-]{24,}\b"),
]
objects = subprocess.check_output(["git", "rev-list", "--objects", "--all"]).splitlines()
proc = subprocess.Popen(["git", "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
seen = set()
hits = []
count = 0
for line in objects:
    oid = line.split(b" ", 1)[0]
    if oid in seen:
        continue
    seen.add(oid)
    proc.stdin.write(oid + b"\n")
    proc.stdin.flush()
    header = proc.stdout.readline().split()
    if len(header) != 3:
        raise RuntimeError("Unexpected git object response")
    size = int(header[2])
    data = proc.stdout.read(size)
    proc.stdout.read(1)
    if header[1] != b"blob":
        continue
    count += 1
    if any(p.search(data) for p in patterns):
        hits.append(oid.decode("ascii"))
proc.stdin.close()
proc.wait()
print("Historical blobs scanned:", count)
print("Candidate blobs:", len(hits))
for oid in hits:
    print("Review object:", oid)
if hits:
    raise SystemExit(1)
