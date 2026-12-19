# Stampede Dash · Astra Edition

**Created by Emmanuel Amaechi**  
Built with GPT-6.3 Astra (Medium)

[**Play Stampede Dash**](https://emma-amechi.github.io/stampede-dash/)

![Stampede Dash in Calgary](thumb.jpg)

Ride through Calgary’s midway, dodge traffic on 6 Ave SW and cross the Peace Bridge. Choose a workplace team, collect coins and stars, or select **Watch the ride** for a five-scene preview.

**[Give to United Way of Calgary and Area](https://calgaryunitedway.org/donate/)**

Playing is free. Your score is a pretend pledge. The game awards $0.25 per coin, $5 per star and $1 per full 100 metres. No ride triggers a payment. Donations are optional and completed on United Way’s site, where you choose the final amount. The game cannot confirm completed gifts.

## Astra Edition 3.0

[**See the 4K gallery**](https://emma-amechi.github.io/stampede-dash/gallery.html) · [Compare downtown in 2.4 and 3.0](Downtown-comparison.jpg)

The midway opens under a Calgary sunset with a lit entrance arch and strings of carnival lights. Downtown, warm shop windows and passing pedestrians reflect in the road. Follow the red arches of the Peace Bridge back toward the fair.

The gallery contains three 3840 × 2160 frames captured directly from the real-time Three.js preview on Ultra. The skyline is an original AI-generated background. Office glass and café interiors use generated textures on 3D buildings. The horse, rider, traffic, pedestrians and course geometry render in real time. This is a stylized interpretation of Calgary.

Use **Settings → Graphics quality → Ultra** for the maximum rendering resolution on capable displays. Auto lowers detail when the device struggles. Low skips the extra reflection camera and dynamic shadows. The gallery also works without WebGL.

## How a ride works

Watch the pony reach forward before landing and kick up snow as its hooves touch down. A gold line under the score traces each kilometre. When only one adjacent lane is open past a vehicle or barrel stack, the game points you toward it.

Each ride has three attempts. After the first two crashes, continue at the same distance with your coins, stars and pretend pledges. Each restart includes a countdown and three seconds of protection. After the third crash, your score is recorded once. Start a new ride at zero while keeping your team total and personal best.

- Brake lights, headlights and wet pavement have softer reflections. Snow leaves approaching vehicles and lane markings easier to see.
- Jump cues, immediate swipe recognition, a wider clearance window and buffered jumps help riders clear low obstacles. Vehicles and barrel stacks still require a lane change.
- The opening screen links directly to United Way. The results screen breaks down your score and offers five donation shortcuts.
- The game pauses when you switch apps. Auto adjusts to device performance. High and Ultra keep the rider at full detail. Ultra increases the shadow map to 2048 × 2048 and allows up to 4K rendering. Low favours speed. The browser remembers your selection.

## Controls

| Action | Keyboard | Touch |
| --- | --- | --- |
| Change lane | Left and right arrows or A and D | Swipe left or right |
| Jump a bale, cones or barricade | Up arrow, W or Space | Tap or swipe up |
| Duck a banner or overhead sign | Down arrow or S | Swipe down |
| Pause and resume | P | Pause button |
| Toggle sound | M | Speaker button |

## Run and publish

Open [index.html](index.html) in a browser with WebGL support. Three.js r128 and the fonts are embedded. No package installation or build step is required to play. For GitHub Pages, serve the repository root from the main branch. Keep gallery.html, the three 4K JPEGs, thumb.jpg and .nojekyll alongside the game for the full hosted site. The game itself embeds its rendering assets.

The source for this release is [astra-edition.html](astra-edition.html). Run the following command after editing the source to regenerate the public entry point.

```sh
python3 make-public.py astra-edition.html index.html
```

The public page explicitly selects public mode. Only use the signed-in variant with a compatible host providing the user and database APIs. The signed-in version supports a shared leaderboard, owner statistics and a legacy inbox. New contact messages use the visitor’s own email application in both versions.

## Campaign setup

The public team standings use demo starting amounts and scores saved in the current browser. They do not represent live donations. The calculator models 26 pay periods and an optional dollar-for-dollar employer match. The contact form requires consent and prepares an email to Emmanuel. The player chooses whether to send it.

Hosted public pages use the existing GoatCounter site code in SD_GC_CODE. Opening a local file skips the analytics script. Set the code to an empty string to disable hosted counting. The existing sd/ events cover intro choices, calculator use, contact preparation, play and Donate clicks. A contact event records preparation of an email, not delivery. Donate clicks are not receipts. Use United Way’s own reporting for confirmed donations.

Before promoting a campaign, verify the current campaign figures, consent and privacy wording, contact address and destination links with the campaign team. Check the hosted game signed out on target devices.
