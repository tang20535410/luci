"""Limited pattern-based secret scan of all reachable Git blobs; do not print matches."""
import re
import subprocess

patterns = [
    re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    re.compile(rb"\bgh[pousr]_[A-Za-z0-9]{30,}\b"),
    re.compile(rb"\bAKIA[A-Z0-9]{16}\b"),
    re.compile(rb"\bsk-[A-Za-z0-9_-]{24,}\b"),
]
# Exact historical blobs reviewed as source-code PEM delimiters, not key material.
REVIEWED_MARKERS = {
    "4232f7eec033194890f7c55971ec4fb9fb8c6f7d",
    "0f07c81b8ccf376f0adf4bd47babca28a91447ee",
    "86fd27f294d4061cf44db492160d514fb29d044f",
    "b9ebf35bae560767d2f13929f7c9c246deabb3a5",
    "173610c1a03b03b7756efec2b64707cd864705af",
    "0490ceb5ea53049b31846ab3845d39d190e193b5",
    "14fc8f6d3576be01f62a8a14b93661b9cb26e72e",
    "fabee20ea65a7f5eb16fdf86201b350cb6ed574d",
    "353a1102fc6a56f61fed94a7fa0c688d54c0cea5",
    "e94fb650760c06af1b5b14c42536e2139c6f5d32",
}
objects = subprocess.check_output(["git", "rev-list", "--objects", "--all"]).splitlines()
proc = subprocess.Popen(["git", "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
seen = set()
hits = []
reviewed = 0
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
    matched = [i for i, pattern in enumerate(patterns) if pattern.search(data)]
    if matched:
        ident = oid.decode("ascii")
        if ident in REVIEWED_MARKERS and matched == [0]:
            reviewed += 1
            continue
        # Show only Git object ID, tracked path and rule category; never matching bytes.
        name = line.partition(b" ")[2].decode("utf-8", "backslashreplace")
        hits.append((ident, name, matched))
proc.stdin.close()
proc.wait()
print("Historical blobs scanned:", count)
print("Reviewed source-marker blobs:", reviewed)
print("Candidate blobs:", len(hits))
for oid, name, matched in hits:
    print("Review object:", oid, "path:", repr(name), "rules:", matched)
    # Identify commits introducing or removing this exact blob without exposing contents.
    history = subprocess.check_output(["git", "log", "--all", "--format=%H", "--find-object=" + oid, "--", name]).decode("ascii").splitlines()
    print("Related commits:", " ".join(history[:12]))
if hits:
    raise SystemExit(1)
