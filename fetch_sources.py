"""Download the published files that the figure scripts read into sources/.

They are the publisher's files, so they are not redistributed with this repository. They come from
the public PMC Open Access bucket (https://pmc-oa-opendata.s3.amazonaws.com, no account needed),
and each download is checked against the SHA-256 of the copy the scripts were written for. A file
that is already in sources/ is left alone. The figure scripts call fetch() themselves; to run it
on its own: python fetch_sources.py
"""
import hashlib
import io
import sys
import urllib.request
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARTICLE = "https://doi.org/10.1038/s41467-026-76388-5"
# (path in this repository, URL, member if the URL is a zip archive, SHA-256 of the file)
FILES = [
    ("sources/10.1038--s41467-026-76388-5.pdf",
     "https://pmc-oa-opendata.s3.amazonaws.com/PMC13796290.1/PMC13796290.1.pdf",
     None,
     "1eb4a76c1357d6bffc0e42affbe0b29cc66dd8a97d61c0d91a30a12a5e907966"),
    ("sources/41467_2026_76388_MOESM1_ESM.pdf",
     "https://pmc-oa-opendata.s3.amazonaws.com/PMC13796290.1/41467_2026_76388_MOESM1_ESM.pdf",
     None,
     "95e40a53ceaa5629e13a8405cf491e04215f7a6d3bdb4dfbe2bc5a12d2340210"),
]


def fetch():
    for path, url, member, sha256 in FILES:
        target = HERE / path
        if target.exists():
            if hashlib.sha256(target.read_bytes()).hexdigest() != sha256:
                print(f"note: {path} is not the copy this script was written for; using it anyway",
                      file=sys.stderr)
            continue
        by_hand = f"Download it by hand from {url} or {ARTICLE} and save it as {path}."
        print(f"downloading {path} from {url}", file=sys.stderr)
        try:
            with urllib.request.urlopen(url, timeout=120) as response:
                data = response.read()
            if member:
                data = zipfile.ZipFile(io.BytesIO(data)).read(member)
        except (OSError, KeyError, zipfile.BadZipFile) as error:
            sys.exit(f"could not download {path}: {error}\n{by_hand}")
        if hashlib.sha256(data).hexdigest() != sha256:
            sys.exit(f"the file at {url} has changed since this script was written "
                     f"(SHA-256 mismatch), so it was not saved.\n{by_hand}")
        target.parent.mkdir(parents=True, exist_ok=True)
        part = target.with_name(target.name + ".part")
        part.write_bytes(data)
        part.replace(target)


if __name__ == "__main__":
    fetch()
