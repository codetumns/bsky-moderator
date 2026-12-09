# bsky-moderator

A Python tool that maintains a Bluesky moderation list of accounts that mention
a target keyword in their profile, and keeps the list in sync on each run.

## What it does

`sync.py` runs this pipeline:

1. Log in using an app password (prompted at runtime, never stored).
2. Read the existing moderation list to learn who is already listed.
3. Search the network for accounts matching the keyword.
4. Fetch each candidate's full profile and check the keyword against the
   display name, bio, pronouns, website, and profile links.
5. Deduplicate against the existing list and write only the new accounts.

The tool is idempotent: re-running it adds only accounts that aren't already
listed, so it's safe to run repeatedly or on a schedule.

## Setup

    python3 -m venv .venv
    source .venv/bin/activate
    pip install requests

## Run

    python sync.py

It prompts for your app password. Create one under Bluesky Settings →
Privacy & Security → App Passwords (use an app password, never your login password).

## Configuration

Edit the top of `sync.py`:

- `VARIANTS` — the keyword(s) to match (substring, case-insensitive).
- `LIST_URI` — the moderation list to write to.
- The PDS endpoint (`northsky.social`) — change to `bsky.social` if that's your home server.

## How it works

- `searchActors` surfaces candidate accounts.
- `getProfile` fetches each candidate's full profile (search returns a "thin"
  view that omits profile links).
- `mentions_altstream` gathers all text fields and checks for any variant.

## Known limitations

- `searchActors` is a ranked, non-exhaustive index covering display name,
  handle, and bio — not profile links. Accounts whose keyword appears *only*
  in a profile link are not discoverable by this tool.
- Matching is substring-based, so false positives (e.g. "fuck altstream") are
  possible; review additions.
