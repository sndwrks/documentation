#!/usr/bin/env python3
"""Screenshots of the device adoption flow.

Kept out of manifest.py because these shots cannot be captured on demand.
Adoption requests only appear in the discovered devices table while a device
is actually sitting in the adoption queue, and approving one is a one-shot
action that empties the queue again — so the state has to be staged by hand
immediately before a run.

Run them on their own:

    uv run --group screenshots scripts/screenshots/capture_adoption.py

Everything else about a Shot works exactly as it does in manifest.py.
"""

from manifest import DISCOVERED_ROWS, SOFTWARE, Shot
from steps import button, click, click_sel, gone, selector, text

# Adoption requests sit at the top of the discovered devices table with an
# "Adoption request" badge. The badge is a plain span, so its text is the
# stable anchor.
ADOPTION_ROW = f"{DISCOVERED_ROWS}:has(span:text-is('Adoption request'))"

STAGED = (
    "A device parked in the adoption queue. Power on an unadopted sndwrks "
    "sensor and leave it un-approved. Without a pending request there is no "
    "adoption row in the discovered devices table. A sensor with the serial "
    "of one already adopted shows Re-adopt instead of Adopt."
)

ADOPTION_SHOTS = [
    Shot(
        name="adoption_discovered-table",
        doc=SOFTWARE + "device-adoption.mdx",
        alt="The discovered devices table on the devices page",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click("Discovered devices", exact=False),
            selector(ADOPTION_ROW),
            button("Adopt"),
        ],
        needs=STAGED,
    ),
    # Opens the drawer only. Never add a step that clicks Approve — that adopts
    # a real device and clears the queue this whole file depends on.
    Shot(
        name="adoption_drawer",
        doc=SOFTWARE + "device-adoption.mdx",
        alt="The adopt device drawer",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click("Discovered devices", exact=False),
            click_sel(ADOPTION_ROW),
            text("Adopt device"),
            button("Approve"),
        ],
        needs=STAGED,
    ),
]
