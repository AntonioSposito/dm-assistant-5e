#!/usr/bin/env python3
"""Build the campaign starter kit: one zip with everything a new Claude Project needs.

campaign-starter/
  START-HERE.txt            three setup steps
  project-instructions.txt  text to paste into the Project instructions
  NOTICE                    license and SRD attribution
  project-files/            campaign templates and the SRD, to upload in one go

Usage: python .github/scripts/starter.py VERSION [--out dist]
Exit codes: 0 written, 1 a template or the SRD is missing.
Standard library only, no network; writes only the zip in --out.
"""
import argparse
import pathlib
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
START = """DM Assistant 5E - campaign starter {version}

In the Claude app:

1. Install the four skills (dm-sources, dm-prep, dm-table, dm-recap) in the Claude app:
   Plugins > Add > Upload plugin, once for each skill zip of the release.
2. Create a Claude Project for your campaign. Open project-instructions.txt,
   replace CAMPAIGN NAME, and paste the text into the Project instructions.
3. Upload every file in project-files/ to the Project files, all together.

Then add your own books and pages: "Import this PDF as a source", or several at
once: "Import these sources: ...". If your Claude app lets Claude add files
to the Project, it saves the imports and the new 00_sources.md there itself.
Otherwise, upload what Claude gives back and replace 00_sources.md.

In Claude Code instead: install the plugin (see the README), copy the files of
project-files/ into a folder for the campaign, copy project-instructions.txt
there as CLAUDE.md, and open Claude Code in that folder. Files are updated in
place, nothing to upload.

The SRD files are licensed under CC-BY-4.0: see NOTICE.
"""


def build(version, out):
    templates = sorted(p for p in (ROOT / "templates").glob("*.md") if p.name != "project_instructions.md")
    srd = sorted((ROOT / "srd").glob("*.md"))
    if len(templates) < 7 or not srd:
        raise FileNotFoundError("templates or srd/ missing")
    instructions = (ROOT / "templates/project_instructions.md").read_text(encoding="utf-8")
    instructions = instructions.split("\n---\n", 1)[1].lstrip()
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"campaign-starter-{version}.zip"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("campaign-starter/START-HERE.txt", START.format(version=version))
        z.writestr("campaign-starter/project-instructions.txt", instructions)
        z.write(ROOT / "NOTICE", "campaign-starter/NOTICE")
        for f in templates + srd:
            z.write(f, f"campaign-starter/project-files/{f.name}")
    return path


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("version")
    parser.add_argument("--out", default=str(ROOT / "dist"))
    args = parser.parse_args()
    try:
        print(f"wrote {build(args.version, pathlib.Path(args.out))}")
    except FileNotFoundError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
