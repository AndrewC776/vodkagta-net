# VodkaGTA.net – independent GTA VI PC status and safety guide

Static, original English reference website. It is not a launcher, game, mod repository, mirror, or Rockstar affiliate. No game files, installers, patches, executable assets or instructions for running unauthorized binaries are included.

## Build
Python 3.10+ standard library only.
- Preview on GitHub Pages: python3 scripts/build.py
- After verified control of the custom domain and DNS: SITE_URL=https://vodkagta.net INDEXABLE=1 python3 scripts/build.py
- Validate: python3 scripts/check.py
- Local preview: python3 -m http.server 8765 --directory docs

The default output uses the GitHub project URL and noindex until custom-domain DNS and HTTPS are verified. The site ships via Pages main /docs. Keep personal planning and SEO Agent traces in ignored record/; never add credentials, verification secrets, external asset archives or private documents to Git.

Editorial update policy: new primary source evidence before changing official platform status or version claims; no third-party download/mirror links; do not infer a compatibility outcome, safe file or verified checksum from a version label. The local SHA-256 utility processes files only in the browser and does not establish publisher provenance.
