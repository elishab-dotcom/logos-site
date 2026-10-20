#!/usr/bin/env python3
"""Netlify "ignore" check (see ../netlify.toml). Runs before every GitHub deploy.

Exit 0 = skip this deploy, exit 1 = build and deploy as normal.

Every deploy costs Netlify credits, and Michael's blog editor saves to GitHub each time he clicks Save.
So: if the only thing that changed is a post that is still a draft (`published: false` before and after),
or a picture uploaded for it, there's nothing new for visitors to see — skip the deploy.
Anything else (a post going live, an edit to a live post, any site change) builds as normal.
No third-party packages here: this runs before Netlify installs requirements.txt.
"""
import os, re, subprocess, sys

def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)

def published(ref, path):
    """True/False for a post at a commit, None if the file doesn't exist there."""
    r = git("show", f"{ref}:{path}")
    if r.returncode != 0:
        return None
    m = re.match(r"^﻿?---\s*\n(.*?)\n---", r.stdout, re.S)
    if not m:
        return True
    f = re.search(r"^published:\s*(\S+)", m.group(1), re.M)
    return not (f and f.group(1).strip("'\"").lower() in ("false", "no", "off"))

def main():
    prev, cur = os.environ.get("CACHED_COMMIT_REF"), os.environ.get("COMMIT_REF")
    if not prev or not cur or prev == cur:
        return 1                                   # first deploy / manual redeploy: always build
    diff = git("diff", "--name-only", prev, cur)
    if diff.returncode != 0:
        return 1
    files = [f for f in diff.stdout.splitlines() if f.strip()]
    if not files:
        return 1
    for f in files:
        if f.startswith("content/blog/") and f.endswith(".md"):
            before, after = published(prev, f), published(cur, f)
            if before is True or after is True:
                return 1                           # a live post changed, went live, or was taken down
            continue
        if f.startswith("logos-site/media/blog/"):
            continue                               # picture uploaded with a draft
        return 1                                   # anything else: build
    print("Only draft blog posts changed - skipping this deploy (saves Netlify credits).")
    return 0

if __name__ == "__main__":
    sys.exit(main())
