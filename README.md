# Stampede Dash

A 3D browser runner for workplace giving campaigns. Ride a pony through a western fair midway, then down 6 Ave SW in downtown Calgary and across the Peace Bridge. Dodge traffic, collect coins, and watch your team climb a leaderboard.

Pledges in the game are pretend points, not real money. The Donate buttons open https://calgaryunitedway.org/donate/.

## Play it

Open `index.html` in a browser, or host the folder on GitHub Pages (Settings > Pages > Deploy from branch > `main` / root).

## Controls

Arrow keys or WASD to switch lanes, jump and duck. Space jumps. M mutes. On a phone, swipe.

## What works where

| Feature | Claude artifact | GitHub Pages |
| --- | --- | --- |
| Game, intro, calculator | Yes | Yes |
| Shared team leaderboard | Yes | No, local demo board only |
| Leads inbox and Campaign stats (owner only) | Yes | No |
| Contact form | Saves to the inbox, plus email fallback | Email fallback only |

Shared scores, the leads inbox and the stats dashboard use the artifact's built-in database, so they only run on the Claude artifact. On GitHub Pages the game falls back to a local demo board, and nothing is tracked. To track visits there, add an analytics tool (for example Plausible or Google Analytics) to `index.html`.

## Tech

One HTML file. three.js r128 is loaded from cdnjs and fonts from Google Fonts. No build step.

## Notes

- Building names are plain-text signs. No company logos or car brands are used.
- Facts about United Way of Calgary and Area come from calgaryunitedway.org and should be re-checked each campaign season.
- `index.html` contains a workplace contact address. Keep the repo private, or change `LEAD_TO` before publishing.
