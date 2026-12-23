"""Verify the consumer archive, both CSS weights, and the version being tested."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import subprocess
import tarfile

root = Path(__file__).resolve().parents[1]
pkg = json.loads((root / "package.json").read_text())
if os.environ.get("GITHUB_REF_TYPE") == "tag":
    assert os.environ["GITHUB_REF_NAME"] == "v" + pkg["version"]
assert pkg["license"] == "OFL-1.1"
assert not pkg.get("dependencies")
with TemporaryDirectory() as tmp:
    subprocess.run(["npm", "pack", "--ignore-scripts", "--silent", "--pack-destination", tmp],
                   cwd=root, check=True)
    archive, = Path(tmp).glob("*.tgz")
    with tarfile.open(archive) as tar:
        files = {f.name.removeprefix("package/"): tar.extractfile(f).read()
                 for f in tar if f.isfile()}
    assert files.keys() == {"package.json", "README.md", *pkg["files"]}
    for name in pkg["files"]:
        assert files[name] == (root / name).read_bytes()
    for value in pkg["exports"].values():
        for path in (value.values() if isinstance(value, dict) else [value]):
            assert path.removeprefix("./") in files
    assert files["index.css"] == files["400.css"] + b"\n" + files["700.css"]
    assert f"&nbsp; {pkg['version']}</span>" in files["demo.html"].decode(), "demo.html names another version"
    for weight, style in ((400,"Regular"),(700,"Bold")):
        sheet = files[str(weight)+".css"].decode()
        assert f"Asanova-{style}.woff2" in sheet and f"font-weight: {weight}" in sheet
    print(len(files), "verified files,", archive.stat().st_size, "bytes")
