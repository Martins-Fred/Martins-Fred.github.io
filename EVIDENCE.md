# Portfolio lab · 13 December 2026

Fred chose three Python study repositories, corrected the description of his experience and asked how to protect a public site. The assistant checked the repository READMEs, revised the page, added a hash-based content security policy and ran the local checks below. These results describe the draft.

## Local checks

```text
PASS Internal link targets
PASS Copyright notice
PASS Three expected Python links in order
PASS HTTPS or internal links
PASS No forms, external scripts or base tags
PASS Restrictive default policy
PASS One inline script
PASS script hash matches policy
PASS One inline style
PASS style hash matches policy
Page SHA-256 74732fdffa9b7f151ba6f0f7b65c2c922055273f6317858a14e8129bf4b6899e
```

The link checks compare addresses in the HTML. They do not test anonymous access. The policy checks verify source text and hashes. Browser enforcement, layout and live HTTPS remain unverified.

## Next practice session

1. Run the checks locally and explain one result.
2. In a disposable copy, change a single character in the script. Run the checks, record the failure and restore the original. Explain why the hash changed.
3. Check navigation and the shape button on desktop and mobile. Record the browser and results.
4. After approval, record the first commit, automated check run, deployment URL and HTTPS verification. Keep credentials out of the log.

## Assistant verification

Changing the initial shape from 0 to 1 in a temporary copy produced `FAIL script hash matches policy` and a nonzero exit. Restoring the original file passed all ten checks. Adding responsive wrapping for the copyright notice requested by Fred also triggered a style hash failure. The reviewed CSS hash was updated before the final run.

## Original About paragraph restored

PASS Internal link targets
PASS Copyright notice
PASS Three expected Python links in order
PASS HTTPS or internal links
PASS No forms, external scripts or base tags
PASS Restrictive default policy
PASS One inline script
PASS script hash matches policy
PASS One inline style
PASS style hash matches policy
Page SHA-256 18e376067f114552c6dc03b8365848c8d3a9daf615f4dc10b1bf1a7db46300be

## AI workflow section

Verified the supplied text appears once. Removing the new section reproduces the previous HTML exactly.

PASS Internal link targets
PASS Copyright notice
PASS Three expected Python links in order
PASS HTTPS or internal links
PASS No forms, external scripts or base tags
PASS Restrictive default policy
PASS One inline script
PASS script hash matches policy
PASS One inline style
PASS style hash matches policy
Page SHA-256 f8ae28d9289df406c6d6cfb199520f38384b055dc19d98280e7c2794256f05cb

## README review · 13 December 2026

The assistant reran the checks on the unchanged v4 page with Python 3.12.16.

```text
PASS Internal link targets
PASS Copyright notice
PASS Three expected Python links in order
PASS HTTPS or internal links
PASS No forms, external scripts or base tags
PASS Restrictive default policy
PASS One inline script
PASS script hash matches policy
PASS One inline style
PASS style hash matches policy
Page SHA-256 f8ae28d9289df406c6d6cfb199520f38384b055dc19d98280e7c2794256f05cb
```

Five temporary copies were tested individually. The checker rejected all five changes for the expected reason.

- Changed starting shape — `FAIL script hash matches policy`
- Changed CSS margin — `FAIL style hash matches policy`
- Changed LinkedIn link to HTTP — `FAIL HTTPS or internal links`
- Added external script tag — `FAIL No forms, external scripts or base tags`
- Relaxed default policy — `FAIL Restrictive default policy`

These are local source checks. Browser enforcement and live hosting remain untested.

## Portfolio alignment · 15 December 2026

Updated the biography, current focus and six selected projects. GitHub repository metadata confirmed all six are public. The inline CSS, JavaScript and Content Security Policy were retained unchanged.

Local source checks on the proposed revision (Python 3.13.5):

```text
PASS Internal link targets
PASS Copyright notice
PASS Six expected project links in order
PASS HTTPS or internal links
PASS No forms, external scripts or base tags
PASS Restrictive default policy
PASS One inline script
PASS script hash matches policy
PASS One inline style
PASS style hash matches policy
Page SHA-256 411b026094c23a871d9217ee9a4eec4874b1c7d5cb7fc66f45828edeb58b9bdb
```

Live deployment, browser layout and CSP enforcement have not been independently verified for this revision.

## About me correction · 15 December 2026

Replaced only the approved About me biography. Verified the original files against their Git blob hashes, confirmed that reverting the biography reproduces the original HTML exactly, and ran the unchanged check.py using Python 3.13.5 on the proposed revision.

```text
PASS Internal link targets
PASS Copyright notice
PASS Six expected project links in order
PASS HTTPS or internal links
PASS No forms, external scripts or base tags
PASS Restrictive default policy
PASS One inline script
PASS script hash matches policy
PASS One inline style
PASS style hash matches policy
Page SHA-256 0aad4bc00bad23477c23c683174cc462fe38af649d0d310d680539f7ab3938b0
```

The six projects, visual design, JavaScript and CSP remain unchanged. Live deployment and browser appearance were not verified at the time of these checks.
