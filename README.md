# Stampede Dash

A 3D browser runner for workplace giving campaigns. Ride a pony through a western fair midway, then down 6 Ave SW in downtown Calgary and across the Peace Bridge. Dodge traffic, collect coins, and watch your team climb a leaderboard.

Pledges in the game are pretend points, not real money. The Donate buttons open https://calgaryunitedway.org/donate/.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The **public build**. No sign-in. Counts visits and clicks as anonymous totals with GoatCounter. This is the file to host. |
| `claude-artifact-version.html` | The version running on Claude (shared leaderboard, leads inbox and stats for signed-in people). Not for public hosting. |
| `make-public.py` | Rebuilds the public `index.html` from the Claude version: `python3 make-public.py claude-artifact-version.html index.html` |
| `thumb.jpg` | Preview image. |

## Turn on anonymous counting (about 5 minutes)

1. Create a free site at https://www.goatcounter.com. It uses no cookies and stores no personal data. Check that its free plan fits your use (it is for non-commercial use), or swap in the analytics tool United Way already uses.
2. The site code `stampede-dash` is already set in `index.html` (`window.SD_GC_CODE`). Change it if you use another GoatCounter site.
3. Host the folder. GitHub Pages works: Settings > Pages > Deploy from branch > `main` / root. Pages on a **private** repo needs a paid GitHub plan, otherwise make the repo public first (see the checklist below).

## What you'll see in GoatCounter

Visits and unique visitors for the page, plus these events (under Paths, starting `sd/`):

| Event | Meaning |
| --- | --- |
| `sd/q1` | Saw the intro |
| `sd/about`, `sd/q2` | Answered "Not really" / reached the leader question |
| `sd/campaign` | Said they lead at work |
| `sd/calc` | Used the calculator |
| `sd/contact` | Opened the contact form |
| `sd/lead` | Submitted the contact form (their email app opens with the message) |
| `sd/play` | Started a ride |
| `sd/donate-25`, `-50`, `-100`, `-365`, `-other` | Clicked a Donate amount |

These are anonymous totals. They can't tell you **who** clicked, and finished gifts happen on United Way's donate page, so match them against United Way's own donation reports (a UTM tracking link on the donate page helps).

## Before going public

- [ ] Privacy or communications team has read the "Your privacy" note in the game and the United Way wording.
- [ ] `LEAD_TO` in `index.html` is the address you want the public to see.
- [ ] Facts about United Way of Calgary and Area (270,000+ people, 500+ campaigns, $50M goal, 14-16% fundraising costs) are re-checked against calgaryunitedway.org.
- [ ] Decide whether you have permission to use United Way's logo and colours. None are used today.

## Controls

Arrow keys or WASD to switch lanes, jump and duck. Space jumps. M mutes. On a phone, swipe.

## Tech

One HTML file. three.js r128 from cdnjs, fonts from Google Fonts. No build step. Building names are plain-text signs. No company logos or car brands are used.
