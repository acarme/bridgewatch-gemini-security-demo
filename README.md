# Bridgewatch Gemini security demo

This small offline project shows a security upgrade that needs an application
code edit. Bridgewatch supports the PyPI package `httpx`. The `main` branch
pins `0.22.0`, and `connect-first` pins `0.29.0`, the current release when
this demo was prepared. The public advisory names `0.23.0` as the first
patched release.
[GitHub advisory for CVE-2021-41945](https://github.com/advisories/GHSA-h8pj-cxx2-jfg2)

## Connect and run the demo

1. Create an empty GitHub repository named `bridgewatch-gemini-security-demo`.
   From the demo checkout, add the remote and push the current-version
   starting commit.

   ```sh
   git remote add origin git@github.com:acarme/bridgewatch-gemini-security-demo.git
   git push origin connect-first:main
   ```

2. Open [Installed GitHub Apps](https://github.com/settings/installations),
   click **Configure** next to Bridgewatch, add the demo repository under
   **Repository access**, and click **Save**. Keep the other selections.
   Wait for the repo and its `httpx` integration to appear in
   [Bridgewatch Repositories](https://bridgewatch.dev/#/repositories).
3. After deploying Bridgewatch with security drafts enabled, push the demo commit.

   ```sh
   git push origin main
   ```

4. Find CVE-2021-41945 in [Security findings](https://bridgewatch.dev/#/security).
   The hourly agent can use one Gemini Flash compatibility call after validating
   the dependency upgrade. Flash proposes the edit as structured JSON, which
   Bridgewatch applies and validates locally. Open the draft and look for
   changes to `catalog.py`, `pyproject.toml`, and `uv.lock`.

## What the code edit shows

HTTPX 0.23 switched its default response decoding to UTF-8. The sample catalog
has a known UTF-16 encoding and supplies its bytes in memory. The expected
compatibility edit tells HTTPX about the encoding with
`default_encoding="utf-16"`. The agent can use a different equivalent edit.
If the compatibility call reports uncertainty, Bridgewatch marks the finding
for manual review. [HTTPX 0.23.0 release notes](https://github.com/encode/httpx/releases/tag/0.23.0)

```sh
uv run --locked python -m unittest -v
```
