#!/usr/bin/env python3
"""Declarative list of every screenshot the documentation needs.

This is the file you edit. capture.py just executes it.

Each Shot names an output PNG in src/assets/screenshots/, the doc page it
belongs to, a route to navigate to, readiness gates to wait on, and optional
interaction steps. Selectors are written against the sndwrks Local frontend
(../sndwrks-local/local-frontend).

Naming follows the newer `<page>_<thing>.png` convention already used by
router_message-routing.png, macros_panels-layout.png and haze-watch_live-tab.png.

Entries marked CALIBRATE use a selector inferred from the docs prose rather than
read off the app's route table — expect to adjust those on the first run using
the HTML dumps in .debug/.
"""

from dataclasses import dataclass, field

from steps import (
    button,
    check,
    click,
    click_if,
    click_sel,
    click_text,
    click_node,
    dialog,
    fill,
    fill_sel,
    gone,
    heading,
    hover,
    node_edit,
    open_combobox,
    press,
    row_menu,
    scroll_to,
    searchbox,
    select,
    selector,
    sleep,
    text,
    textbox,
)

# ── Show-file bindings ───────────────────────────────────────────────
# These name real objects in your screenshot show file. Rename them to match
# whatever you actually build, rather than editing every Shot below.

DEMO_MACRO = "Console to Playback"
OSC_TRIGGER = "Console Go"
SACN_TRIGGER = "House Lights Up"
CLOCK_TRIGGER = "Half Hour Call"
SHARED_TRIGGER = "Stage Manager Go"
OCA_COMMAND = "10D Chan A Mute"
RAW_TCP_COMMAND = "Projector Shutter Open"
EMAIL_COMMAND = "Email Production Team"
MAP_NODE = "Map"
EDGE_DETECT_NODE = "Edge Detect"
# A chat channel that exists in the show file. "General" was a guess and no
# such channel exists — these are the names ChatChannelList actually renders.
DEMO_CHANNEL = "Automation"
# A second, disposable human user. The permission editor must not be opened on
# your own account — editing your own permissions down raises a confirmation
# dialog over the drawer.
PERMISSIONS_USER = "Cassandra"
# An address offered by the Available Networks accordion on /utility/network.
# The scan shots add it to the include list themselves — Start Scan is disabled
# until at least one include network is set. Keep it a /24: the confirm modal
# prints a duration estimate, and a /16 makes that estimate read as nonsense.
SCAN_NETWORK = "10.101.31.1/24"
# AvailableNetworks.tsx renders each address as a span + "Add to Scan" button in
# a hashed-class div, so the address text is the only stable way in.
ADD_TO_SCAN = f"div:has(> span:text-is('{SCAN_NETWORK}')) button"

# Router matrix cells (RouterMatrixCrosspoint.tsx) — state lives in the
# accessible name, not in a class or testid.
CROSSPOINT = "[aria-label^='Crosspoint from source to destination']"
CROSSPOINT_CONNECTED = "[aria-label*='Connected and enabled']"

# The PSN tab still uses the matrix pattern, with its own label prefix. sACN
# no longer does — it is an engines table now (SacnEnginesPage.tsx), so its
# shots gate on the toolbar search box and real table rows instead.
PSN_CROSSPOINT = "[aria-label^='PSN crosspoint from']"
SACN_ENGINE_ROW = "table tbody tr"

# Overview tab chiclets (Overview.tsx) — keys are camelCase, labels are not.
OVERVIEW_TAB = "[data-testid='overview-tab-%s']"

# A Linea Research Tipi device command set to Set Input Gain, and a Show
# Technologies Combo 8 device command set to Set Output / Output 1 / On. Both
# need their device in the show file and macro-enabled — the Device picker
# lists nothing else — but neither needs the device to be reachable.
TIPI_COMMAND = "Front Fills Trim"
COMBO8_COMMAND = "Cue Light 1 On"
# Accessible name of the Active Patterns stop button for the pattern the
# destructive test-pattern shot starts: "Stop <type label> on U<start>-<end>".
SACN_TEST_PATTERN_STOP = "Stop Chase on U21-22"

# A d&b AES70 device whose drawer shows the fixed monitoring hint. Pick one
# with no saved monitor, or one whose saved monitor is the AES70 query type.
DND_DEVICE = "Main PA"
# An adopted sndwrks sensor. Its Network section only renders once the
# sensor has reported in.
SENSOR_DEVICE = "Stage Left Sensor"
# The devices table search box (DevicesPage.tsx:264). The table paginates, so
# a shot that needs a row past the first page filters to it first.
DEVICE_SEARCH = "input[aria-label='Search devices']"
# Device tags. TAGGED_DEVICE carries FILTER_TAG and DELETE_TAG. Two more tags
# starting with TAG_QUERY exist and are NOT on TAGGED_DEVICE, and no tag is
# named exactly TAG_QUERY, so typing it lists both plus the Add tag row.
TAGGED_DEVICE = DND_DEVICE
FILTER_TAG = "FOH"
DELETE_TAG = "Rental"
TAG_QUERY = "Stage"
# DeviceTagPicker.tsx: the combobox input inside the picker field.
TAG_PICKER_INPUT = "[data-testid='device-tag-picker'] input"
EDIT_TAGS_DIALOG = "[data-testid='edit-tags-dialog']"
# A surface bridge device with at least one deck attached.
BRIDGE_DEVICE = "FOH Stream Deck"
# The service user a panel acts as.
SERVICE_USER = "stream deck"
# The key the surface shots select. Keys are labelled zero-based, so this is
# the top-left key.
SURFACE_KEY = "Key 0,0"
# Example out-of-subnet address for the warning dialog. It must not be on any
# subnet the server is on, and the gateway must sit inside it.
OUT_OF_SUBNET_ADDRESS = "10.99.0.50/24"
OUT_OF_SUBNET_GATEWAY = "10.99.0.1"
# The discovered devices table body has a fixed id, so this cannot collide
# with the devices table.
DISCOVERED_ROWS = "#discovered-devices-body tbody tr"

# ── docs-refresh demo data (specs/docs-refresh/00-overview.md §3.1) ──
# Built through the app's UI and exported as a .sdwx, never seeded by script.
# A Clear-Com Arcadia device with username "demo" and monitoring on. Only its
# drawer is opened; nothing is saved.
# The show's real, connected Arcadia, so the Health and Beltpacks sections
# and the command editor's role list have something in them.
ARCADIA_DEVICE = "Comm Main"
# A Show Technologies Combo 8 device. It does not have to be reachable.
COMBO8_DEVICE = "Cue Light Relays"
# A Monitor trigger on DND_DEVICE, transition "Down".
MONITOR_TRIGGER = "Main PA Offline"
# A Server Event trigger set to Show Start.
SERVER_EVENT_TRIGGER = "Top of Show"
# An OSC input with one address: key "fader", /demo/fader, Float arg "level".
OSC_INPUT = "Console Fader"
# A PSN input on tracker 1.
PSN_INPUT = "Performer Tracker"
# An sACN output on universe 20 with pan, tilt and dimmer channels. Enabled on
# John's say-so (00 §5.15); it sits on universe 20 because universe 1 is live on
# the rig. No shot changes its state.
SACN_OUTPUT = "Followspot DMX"
# A device command on ARCADIA_DEVICE, command Call Role.
ARCADIA_COMMAND = "Call Stage Management"
# Performer Tracker -> Map -> Followspot DMX.
TRACKER_MACRO = "Followspot Tracking"
# Winch Position -> Track -> Portal Position (an OSC output with x, y, z args).
# The Track demo: one number in, a point along a 3D path out.
PORTAL_MACRO = "Flown Portal Tracking"
# The macros the part-editor shots open first, so the canvas behind each
# editor shows the part where it is actually used rather than whatever macro
# happened to be selected.
SHOW_START_MACRO = "Show Start Sequence"  # Top of Show, Cue Light 1 On, Call Stage Management
SHARED_MACRO = "Scene Change Audio"  # one of the two macros on SHARED_TRIGGER
MUTE_MACRO = "Intermission PA Mute"  # SACN_TRIGGER -> OCA_COMMAND. Left disabled: it mutes a real amp.
CLOCK_MACRO = "Half Hour Shutter Open"  # CLOCK_TRIGGER -> RAW_TCP_COMMAND
PSN_MACRO = "Flying Warning Light"  # PSN_TRIGGER -> COMBO8_COMMAND
# A saved PSN trigger: tracker 1, axis Z, above 2 m.
PSN_TRIGGER = "Performer Above 2m"
# Console Fader -> Map -> Media Server Level, and -> Edge Detect -> Front Fills Trim.
FADER_MACRO = "Fader to Media Server"
# Main PA Offline -> Email Production Team.
MONITOR_MACRO = "PA Offline Alert"
# Node label of the Track transformer inside PORTAL_MACRO.
TRACK_NODE = "Track"
# Every Multicast and mDNS interface shot needs sndwrks system control connected,
# otherwise the page shows a "not connected" note in place of the interfaces.
SYSTEM_CONTROL_NEEDS = (
    "sndwrks system control has to be connected (the interface list comes "
    "from it), with the interface list populated."
)

# Network topology. The graph view was removed from the app (2026-10); only
# the tree is left, and it renders every card as a real element. The app
# strips the old ui-mode parameter, so the second %s is inert and is kept
# only so the existing shots' goto tuples still format.
TOPOLOGY = "/network-topology?view-mode=%s&ui-mode=%s"
TOPOLOGY_TREE_NODE = "[data-testid='topology-tree-node']"
# Shots written for the graph waited on its <canvas>. There is no canvas any
# more, so "the view has drawn" now means "a tree card exists".
TOPOLOGY_CANVAS = TOPOLOGY_TREE_NODE
# a card with no expand/collapse toggle, i.e. a leaf
TOPOLOGY_TREE_LEAF = TOPOLOGY_TREE_NODE + ":not(:has(button[aria-expanded]))"
TOPOLOGY_EXPAND = TOPOLOGY_TREE_NODE + " button[aria-label^='expand ']"
# the summary badges only render once a live snapshot lands, so this doubles
# as "the topology has actually loaded"
TOPOLOGY_FACTS = "[data-testid='topology-status-strip'] :text-matches('^segments [0-9]+$')"
# the header row (status strip + actions) has a hashed class; reach it
# through the strip it contains
TOPOLOGY_HEADER = (
    "[data-testid='network-topology-tab'] > div:has([data-testid='topology-status-strip'])"
)
TOPOLOGY_LEGEND_OPEN = (
    "[data-testid='topology-legend'] button[aria-label='legend'][aria-expanded='true']"
)
# the legend's collapsed state is a per-browser preference the saved session
# can carry; force it open before the app reads it
LEGEND_EXPANDED = (
    "try { localStorage.setItem('sndwrks.networkTopology.legendCollapsed', 'false'); }"
    " catch (e) {}"
)
TOPOLOGY_NEEDS = (
    "Network topology available, the account holding its view permission, "
    "and a live snapshot with at least one switch and a handful of devices."
)

SOFTWARE = "products/sndwrks-local/software/"


@dataclass
class Shot:
    name: str
    doc: str
    alt: str
    goto: str = "/"
    ready: list = field(default_factory=list)
    steps: list = field(default_factory=list)
    clip: str = None
    full_page: bool = False
    context: str = "app"  # "app" (signed in) | "anon" (signed out)
    app_ready: bool = True  # wait for the signed-in app shell before starting
    block: list = field(default_factory=list)  # URL globs to abort
    settle_ms: int = 400
    destructive: bool = False  # changes server state; needs --include-destructive
    needs: str = None  # what the show file must contain for this to work
    # undo steps, run after capture even when the shot fails, so a destructive
    # shot never leaves the server in the state it staged (e.g. screens locked)
    after: list = field(default_factory=list)
    reduced_motion: bool = False  # emulate prefers-reduced-motion for canvas animations
    init_script: str = None  # JS run before the app loads, e.g. to stub a browser API

    @property
    def filename(self):
        return f"{self.name}.png"


APP_SHELL_MISSING = "Server disconnected"


def macros_ready():
    """Readiness gates shared by every /macros shot (a fresh list each call)."""
    return [
        gone("loading canvas..."),
        # "loading canvas..." detaches before the toolbar and the sidebar list
        # actually mount, so steps that reach for a sidebar row race the render
        selector("button[title='new macro']"),
        selector(".react-flow__pane"),
        sleep(400),
    ]


def edit_part(name, *waits):
    """Open a saved macro part's editor from its sidebar row menu.

    The sidebar filter narrows the list to one row first (a long list scrolls
    the row out from under the hover) and is cleared again once the editor is
    open, as macros_command-device-oca does. Saved parts only: nothing is
    typed into the editor and nothing is saved.
    """
    return [
        click_if("open sidebar"),
        fill("filter...", name),
        row_menu("[draggable='true']", name),
        click_text("Edit"),
        fill("filter...", ""),
        *waits,
    ]


def on_macro(name):
    """Select the macro a part lives in before opening the part's editor, so
    the canvas behind the drawer shows that part in use. Never enables it."""
    return [
        select("select macro", name),
        gone("select a macro to view its canvas"),
        sleep(500),
    ]


def open_macro(name, *waits):
    """Select a saved macro by name on the canvas, sidebar closed. Never enables it."""
    return [
        click_if("close sidebar"),
        select("select macro", name),
        gone("select a macro to view its canvas"),
        *waits,
    ]



SHOTS = [
    # ── Auth & connection ────────────────────────────────────────────
    # AuthGate wraps the app outside the router, so the login screen renders at
    # whatever URL is in the bar. Nothing to navigate to.
    Shot(
        name="auth_sign-in",
        doc=SOFTWARE + "users-and-permissions.mdx",
        alt="The sndwrks sign-in screen",
        goto="/",
        context="anon",
        app_ready=False,
        ready=[heading("Sign in"), text("Sign in to access this sndwrks server.")],
    ),
    Shot(
        name="auth_register",
        doc=SOFTWARE + "users-and-permissions.mdx",
        alt="The register form with the magic code field",
        goto="/",
        context="anon",
        app_ready=False,
        ready=[text("Sign in to access this sndwrks server.")],
        steps=[
            click("Register"),
            text("Enter the magic code from your administrator to join."),
        ],
    ),
    Shot(
        name="auth_server-disconnected",
        doc=SOFTWARE + "quick-setup.mdx",
        alt="The server disconnected screen",
        goto="/",
        app_ready=False,
        # ServerDisconnectedGate swaps in the whole screen after a 1000ms grace
        # period with no socket. Blocking socket.io is the reliable way to force it.
        block=["**/socket.io/**"],
        ready=[text("Server disconnected"), text("Trying to reconnect")],
        settle_ms=800,
    ),
    # ── Overview ─────────────────────────────────────────────────────
    # The overview is a tabbed dashboard now (Overview.tsx): analytics →
    # device monitoring → macro buttons. The tabs are react-tabs, NOT routes,
    # so these click rather than navigate. Every tab needs to be available
    # on the server AND permitted, and an unavailable tab is absent from the DOM
    # rather than disabled — so a missing tab here means the signed-in account
    # or the server build lacks it, not a broken selector.
    Shot(
        name="overview_analytics",
        doc=SOFTWARE + "overview.mdx",
        alt="The analytics tab on the overview page",
        goto="/",
        # analytics is the first visible tab, so it is already selected
        ready=[
            selector(OVERVIEW_TAB % "analytics"),
            selector("[data-testid='analytics-tab']"),
            selector("[data-testid='stat-tile-messages-per-second']"),
        ],
        # the analytics subscription only starts once the tab is visible, so
        # the tiles and graphs need a beat to take on real values
        settle_ms=2_000,
        needs="A server that has been passing traffic for a few minutes, so the "
        "graphs are not flat and the tiles are not all zero.",
    ),
    Shot(
        name="overview_stat-tiles",
        doc=SOFTWARE + "overview.mdx",
        alt="The analytics stat tiles row",
        goto="/",
        ready=[selector("[data-testid='stat-tile-messages-per-second']")],
        # no testid on the row itself, so it is reached through a known tile
        clip="div:has(> [data-testid='stat-tile-messages-per-second'])",
        settle_ms=2_000,
        needs="Live traffic, otherwise every tile reads zero.",
    ),
    Shot(
        name="overview_network-stats",
        doc=SOFTWARE + "overview.mdx",
        alt="The network stats section of the analytics tab",
        goto="/",
        ready=[selector("[data-testid='network-stats-section']")],
        clip="[data-testid='network-stats-section']",
        settle_ms=2_000,
        needs="The network stats feature enabled and the account holding its "
        "view permission — the section is absent otherwise.",
    ),
    Shot(
        name="overview_device-monitoring",
        doc=SOFTWARE + "overview.mdx",
        alt="The device monitoring tab on the overview page",
        goto="/",
        ready=[selector(OVERVIEW_TAB % "deviceMonitoring")],
        steps=[
            click_sel(OVERVIEW_TAB % "deviceMonitoring"),
            selector("[data-testid^='device-cell-']"),
        ],
        needs="At least three devices with monitoring enabled, ideally a mix of "
        "connected and disconnected so the cell colours differ.",
    ),
    Shot(
        name="overview_macro-buttons",
        doc=SOFTWARE + "overview.mdx",
        alt="The macro buttons tab on the overview page",
        goto="/",
        ready=[selector(OVERVIEW_TAB % "macroButtons")],
        steps=[
            click_sel(OVERVIEW_TAB % "macroButtons"),
            text("macro buttons"),
        ],
        needs="At least three macro buttons configured — the panel reads "
        "'no macro buttons configured' otherwise.",
    ),
    Shot(
        name="overview_edit-modal",
        doc=SOFTWARE + "overview.mdx",
        alt="The Edit Macro Buttons modal",
        goto="/",
        ready=[selector(OVERVIEW_TAB % "macroButtons")],
        # icon-only button, named via its title attribute
        steps=[
            click_sel(OVERVIEW_TAB % "macroButtons"),
            click("edit macro buttons"),
            text("selected buttons (drag to reorder)"),
        ],
        needs="Several macros defined so 'available macros' is not empty.",
    ),
    Shot(
        name="overview_device-health",
        doc=SOFTWARE + "overview.mdx",
        alt="The monitoring drawer for a Clear-Com Arcadia, opened from its tile on the device monitoring tab",
        goto="/",
        ready=[selector(OVERVIEW_TAB % "deviceMonitoring")],
        # tiles are role=button divs (MonitoredDeviceCell.tsx:117-124), named by
        # the device name; the drawer is read-only (MonitoredDeviceDrawer.tsx)
        steps=[
            click_sel(OVERVIEW_TAB % "deviceMonitoring"),
            click_sel(f"[data-testid^='device-cell-']:has-text('{ARCADIA_DEVICE}')"),
            selector("[data-testid='monitored-device-body']"),
            # telemetry arrives after the drawer mounts; an empty state is fine
            sleep(1_200),
        ],
        after=[press("Escape")],
        needs=f'A device named "{ARCADIA_DEVICE}" (Clear-Com Arcadia) with '
        "monitoring on, so it has a tile on the device monitoring tab. It does "
        "not have to be reachable; without telemetry the health section is empty.",
    ),
    Shot(
        name="overview_help-menu",
        doc=SOFTWARE + "overview.mdx",
        alt="The help menu opened from the question mark in the header",
        goto="/",
        ready=[selector("button[title='help']")],
        # HeaderHelpMenu.tsx:61 — icon button, title and aria-label "help".
        # Its items are role=menuitem; none is clicked (Confetti would fire).
        steps=[
            click("help"),
            selector("[role='menuitem']:has-text('Confetti')"),
            sleep(300),
        ],
        after=[press("Escape")],
        needs="Nothing staged: the help button is in the header of every page.",
    ),
    # ── Network topology ─────────────────────────────────────────────
    Shot(
        name="overview_network-topology-tree",
        doc=SOFTWARE + "network-topology.mdx",
        alt="The network topology tree view with one branch expanded",
        goto=TOPOLOGY % ("physical", "b"),
        init_script=LEGEND_EXPANDED,
        ready=[selector(TOPOLOGY_FACTS), selector(TOPOLOGY_TREE_NODE), sleep(500)],
        # server interfaces start expanded and everything under them collapsed.
        # Expanding a branch holds the camera still, so refit afterwards.
        steps=[
            click_sel(TOPOLOGY_EXPAND),
            sleep(400),
            click("fit to view"),
            sleep(800),
        ],
        needs=TOPOLOGY_NEEDS + " At least one switch or segment with devices "
        "under it, so there is a collapsed branch to open.",
    ),
    Shot(
        name="overview_network-topology-virtual",
        doc=SOFTWARE + "network-topology.mdx",
        alt="The network topology graph view in the virtual layout, grouped by segment",
        goto=TOPOLOGY % ("virtual", "a"),
        init_script=LEGEND_EXPANDED,
        ready=[selector(TOPOLOGY_FACTS), selector(TOPOLOGY_CANVAS)],
        settle_ms=2_500,
        needs=TOPOLOGY_NEEDS + " More than one segment (VLAN) so the virtual "
        "layout differs visibly from the physical one.",
    ),
    Shot(
        name="overview_network-topology-status-strip",
        doc=SOFTWARE + "network-topology.mdx",
        alt="The network topology status strip and header controls",
        goto=TOPOLOGY % ("physical", "a"),
        ready=[selector(TOPOLOGY_FACTS), selector(TOPOLOGY_CANVAS)],
        clip=TOPOLOGY_HEADER,
        settle_ms=800,
        needs=TOPOLOGY_NEEDS,
    ),
    Shot(
        name="overview_network-topology-filter",
        doc=SOFTWARE + "network-topology.mdx",
        alt="The network topology view filter, with interface and IP range options",
        goto=TOPOLOGY % ("physical", "a"),
        init_script=LEGEND_EXPANDED,
        ready=[selector(TOPOLOGY_FACTS), selector(TOPOLOGY_CANVAS)],
        steps=[
            click_sel("[data-testid='topology-view-filter-trigger']"),
            dialog("topology view filter"),
            sleep(300),
        ],
        settle_ms=1_500,
        needs=TOPOLOGY_NEEDS + " Two or more server interfaces, so the "
        "interfaces list is not a single checkbox.",
    ),
    Shot(
        name="overview_network-topology-node-drawer",
        doc=SOFTWARE + "network-topology.mdx",
        alt="The node details drawer for a device on the network topology",
        # tree view, not graph: graph nodes are canvas pixels, tree cards are
        # real elements
        goto=TOPOLOGY % ("physical", "b"),
        init_script=LEGEND_EXPANDED,
        ready=[selector(TOPOLOGY_FACTS), selector(TOPOLOGY_TREE_NODE), sleep(500)],
        # the first leaf card — normally a device directly on a server interface
        steps=[
            click_sel(TOPOLOGY_TREE_LEAF),
            selector("[role='dialog'][data-kit-modal]"),
            sleep(400),
        ],
        needs=TOPOLOGY_NEEDS + " At least one device attached directly under a "
        "server interface, so a leaf card is visible without expanding anything.",
    ),
    Shot(
        name="overview_network-topology-baseline",
        doc=SOFTWARE + "network-topology.mdx",
        alt="The network topology compared against a stored baseline",
        goto=TOPOLOGY % ("physical", "a"),
        init_script=LEGEND_EXPANDED,
        ready=[
            selector(TOPOLOGY_FACTS),
            selector(TOPOLOGY_CANVAS),
            selector("[data-testid='topology-baseline-select']"),
        ],
        # picking a baseline is a read — nothing is stored. Option 0 is
        # "none"; option 1 is the first stored baseline.
        steps=[
            open_combobox("stored baseline"),
            click_sel("[role='option']", nth=1),
            selector("[data-testid='topology-status-baseline-diff']"),
            sleep(600),
        ],
        settle_ms=2_500,
        needs=TOPOLOGY_NEEDS + " Topology history on, and at least one stored "
        "baseline that differs from the live network, so the diff shows. This "
        "shot never stores one.",
    ),
    # ── Header status ────────────────────────────────────────────────
    Shot(
        name="overview_status-bar",
        doc=SOFTWARE + "overview.mdx",
        alt="The status menu opened from the server clock in the header",
        goto="/analytics",
        ready=[selector("[data-testid='clock-aggregate-led']")],
        # a hover tooltip on the clock, 300ms open delay
        steps=[
            hover("[data-testid='clock-aggregate-led']"),
            selector("[data-testid='clock-status-menu']"),
            # integrity joins the list once its first status response lands
            selector("[data-testid='clock-status-menu'] :text-is('Integrity')"),
            sleep(300),
        ],
    ),
    # ── Analytics graph cards ────────────────────────────────────────
    Shot(
        name="overview_message-volume",
        doc=SOFTWARE + "overview.mdx",
        alt="The message volume graph on the analytics tab",
        goto="/analytics",
        ready=[selector("[data-testid='message-volume-graph'] canvas")],
        clip="[data-testid='message-volume-graph']",
        settle_ms=2_000,
        needs="A server that has been passing traffic for a few minutes, so the "
        "bars are not flat.",
    ),
    Shot(
        name="overview_active-connections",
        doc=SOFTWARE + "overview.mdx",
        alt="The active connections graph on the analytics tab",
        goto="/analytics",
        ready=[selector("[data-testid='active-connections-graph'] canvas")],
        clip="[data-testid='active-connections-graph']",
        settle_ms=2_000,
        needs="Several clients connected over the last few minutes, so the line "
        "is not flat.",
    ),
    # ── Devices ──────────────────────────────────────────────────────
    Shot(
        name="devices_list",
        doc=SOFTWARE + "devices.mdx",
        alt="The devices page",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        needs="A spread of device types with presentable names — they also show "
        "up in the router matrix. Tags on several of them, so the Tags column "
        "is not empty.",
    ),
    Shot(
        name="devices_new-device",
        doc=SOFTWARE + "devices.mdx",
        alt="New device page showing device creation in progress",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        # An untouched New Device form is entirely blank, which does not match
        # "in progress" or the numbered steps in devices.mdx.
        steps=[
            click("New Device"),
            button("Save"),
            fill("IP Address", "10.0.10.42"),
            check("Enabled"),
            sleep(300),
        ],
    ),
    Shot(
        name="devices_editor-router-enabled",
        doc=SOFTWARE + "devices.mdx",
        alt="The device editor with Router enabled, revealing transport and message type",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[click("New Device"), button("Save"), check("Router"), sleep(300)],
    ),
    Shot(
        name="devices_monitoring-options",
        doc=SOFTWARE + "devices.mdx",
        alt="The device monitoring options",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        # The four options only exist inside the open Radix popup, which
        # portals to <body> — so this cannot be clipped to the drawer.
        steps=[
            click("New Device"),
            button("Save"),
            check("Monitoring"),
            sleep(300),
            open_combobox("Monitor Type"),
            text("OSC Ping/Pong"),
            sleep(300),
        ],
    ),
    Shot(
        name="devices_delete-confirm",
        doc=SOFTWARE + "devices.mdx",
        alt="Confirming deletion of a device",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click_sel("table tbody tr", nth=0),
            button("Save"),
            click("Delete"),
            text("Confirm Delete"),
        ],
        needs="At least one existing device to open.",
    ),
    Shot(
        name="devices_discovered-table",
        doc=SOFTWARE + "devices.mdx",
        alt="The discovered devices table open above the devices list",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            # the toggle's name carries a live count, "Discovered devices (N)"
            click("Discovered devices", exact=False),
            gone("Loading…"),
            selector(DISCOVERED_ROWS),
            sleep(300),
        ],
        needs="The discovered devices feature enabled on the server, and a few "
        "mDNS services on the network that are not already devices: ideally one "
        "d&b unit, one other AES70 unit and one unrecognised service.",
    ),
    # Add on a d&b or "Generic AES70" row creates a device the moment it is
    # clicked. Only an "Other" row opens the type picker, so this selector
    # must stay pinned to the Other badge.
    Shot(
        name="devices_add-from-discovered",
        doc=SOFTWARE + "devices.mdx",
        alt="The Add Device from Scan dialog opened from a discovered device",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click("Discovered devices", exact=False),
            selector(DISCOVERED_ROWS),
            click_sel(f"{DISCOVERED_ROWS}:has(span:text-is('Other')) button"),
            dialog("Add Device from Scan"),
            sleep(300),
        ],
        # Escape is the dialog's Cancel. Add Device is never pressed.
        after=[press("Escape")],
        needs="The discovered devices feature enabled, and at least one "
        "discovered service the app does not recognise (badged Other).",
    ),
    Shot(
        name="devices_monitoring-fixed",
        doc=SOFTWARE + "devices.mdx",
        alt="Monitoring on a d&b device, where the monitor type is fixed",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click_sel(f"table tbody tr:has-text('{DND_DEVICE}')"),
            button("Save"),
            # no-op if the device already has a monitor
            check("Monitoring"),
            text("Monitored via an AES70/OCA device query."),
            scroll_to("span:text-is('Monitored via an AES70/OCA device query.')"),
            sleep(300),
        ],
        # never saved. Escape discards a dirty drawer and closes a clean one
        after=[press("Escape")],
        needs=f'A d&b AES70 device named "{DND_DEVICE}". If it already has a '
        "saved monitor, that monitor must be the AES70 query type.",
    ),
    Shot(
        name="devices_sensor-network",
        doc=SOFTWARE + "devices.mdx",
        alt="The Network section of an adopted sensor",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            # the devices table paginates; search so the sensor's row is on screen
            fill_sel(DEVICE_SEARCH, SENSOR_DEVICE),
            sleep(400),
            click_sel(f"table tbody tr:has-text('{SENSOR_DEVICE}')"),
            button("Save"),
            # rendered only once the sensor has reported its network state
            selector("[data-testid='device-network-dhcp4']"),
            scroll_to("[data-testid='device-network-apply']"),
            sleep(400),
        ],
        after=[press("Escape")],
        needs=f'An adopted, online sndwrks sensor named "{SENSOR_DEVICE}", with '
        "sensor network management enabled on the server.",
    ),
    # Applies a real network change to the sensor. The countdown dialog cannot
    # be dismissed while the change is pending, so there is no undo step.
    # Stops at the warning. Apply Anyway is never pressed, and nothing reaches
    # the sensor until it is.
    Shot(
        name="devices_sensor-network-outside-subnet",
        doc=SOFTWARE + "devices.mdx",
        alt="The warning shown before moving a sensor outside the server's subnets",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            # the devices table paginates; search so the sensor's row is on screen
            fill_sel(DEVICE_SEARCH, SENSOR_DEVICE),
            sleep(400),
            click_sel(f"table tbody tr:has-text('{SENSOR_DEVICE}')"),
            button("Save"),
            selector("[data-testid='device-network-dhcp4']"),
            click_sel("[data-testid='device-network-dhcp4']"),
            textbox("IP Address (CIDR)"),
            fill("IP Address (CIDR)", OUT_OF_SUBNET_ADDRESS),
            # the leased gateway would fail the inside-the-subnet check and
            # keep Apply disabled
            fill("Gateway", OUT_OF_SUBNET_GATEWAY),
            # inputs commit on a 300ms debounce
            sleep(500),
            click_sel("[data-testid='device-network-apply']"),
            dialog("Address Outside This Server"),
            sleep(300),
        ],
        # Escape is the warning's Cancel, then discards the drawer
        after=[press("Escape"), press("Escape")],
        needs=f'An adopted, online sensor named "{SENSOR_DEVICE}" on DHCP, and '
        f"a server with no interface in {OUT_OF_SUBNET_ADDRESS}.",
    ),
    Shot(
        name="devices_filter-popover",
        doc=SOFTWARE + "devices.mdx",
        alt="The devices filter popover",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[click("Toggle filters"), dialog("Device filters"), sleep(300)],
        after=[press("Escape")],
    ),
    # ── Device tags ──────────────────────────────────────────────────
    # None of these save anything: every shot backs out with Escape.
    Shot(
        name="devices_tags-picker",
        doc=SOFTWARE + "devices.mdx",
        alt="The Tags field on a device, with the tag list open and an Add tag row",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click_sel(f"table tbody tr:has-text('{TAGGED_DEVICE}')"),
            button("Save"),
            click_sel(TAG_PICKER_INPUT),
            fill_sel(TAG_PICKER_INPUT, TAG_QUERY),
            # DeviceTagPicker.tsx: the create row reads `Add tag "<query>"`
            text(f'Add tag "{TAG_QUERY}"'),
            sleep(300),
        ],
        # close the list, then discard the drawer
        after=[press("Escape"), press("Escape")],
        needs=f'"{TAGGED_DEVICE}" tagged "{FILTER_TAG}" and "{DELETE_TAG}", plus '
        f'tags "{TAG_QUERY} Left" and "{TAG_QUERY} Right" that are not on it. '
        f'No tag named exactly "{TAG_QUERY}".',
    ),
    Shot(
        name="devices_edit-tags",
        doc=SOFTWARE + "devices.mdx",
        alt="The Edit tags dialog with a new color picked for a tag",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click_sel(f"table tbody tr:has-text('{TAGGED_DEVICE}')"),
            button("Save"),
            click("Edit tags"),
            selector(EDIT_TAGS_DIALOG),
            # TagColorPicker.tsx: swatches are buttons named by color. A pending
            # color change lights up Discard and Save; it is never saved.
            # click_sel takes the first match: the first tag's swatch
            click_sel(f"{EDIT_TAGS_DIALOG} button[aria-label='Purple']"),
            sleep(300),
        ],
        # Escape drops the pending change with the dialog, then the drawer
        after=[press("Escape"), press("Escape")],
        needs="At least four tags, and the first one in the list not already purple.",
    ),
    Shot(
        name="devices_edit-tags-delete-confirm",
        doc=SOFTWARE + "devices.mdx",
        alt="The confirmation shown before deleting a tag, with its device count",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click_sel(f"table tbody tr:has-text('{TAGGED_DEVICE}')"),
            button("Save"),
            click("Edit tags"),
            selector(EDIT_TAGS_DIALOG),
            click(f"Delete tag {DELETE_TAG}"),
            # the dialog's Save carries a ⏎ hint in its name, so match by text
            click_sel(f"{EDIT_TAGS_DIALOG} button:has-text('Save')"),
            dialog("Delete 1 tag?"),
            sleep(300),
        ],
        # cancel the confirmation, close the dialog, discard the drawer
        after=[press("Escape"), press("Escape"), press("Escape")],
        needs=f'A tag named "{DELETE_TAG}" on two or more devices. It is marked '
        "for deletion but the confirmation is cancelled.",
    ),
    Shot(
        name="devices_tags-filter",
        doc=SOFTWARE + "devices.mdx",
        alt="The devices table filtered to one tag, with the Tags column",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click("Toggle filters"),
            dialog("Device filters"),
            # FilterPopover.tsx: each tag checkbox is named "Filter by <tag>"
            check(f"Filter by {FILTER_TAG}"),
            click("Apply"),
            sleep(400),
        ],
        needs=f'Several devices tagged "{FILTER_TAG}", and at least one device '
        "with more than three tags so the +N overflow shows.",
    ),
    Shot(
        name="devices_type-picker",
        doc=SOFTWARE + "devices.mdx",
        alt="The Device Type list open on a new device",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        # DeviceIdentitySection.tsx:53-66, a Radix Select labelled "Device Type".
        # Options portal to <body>. Nothing is picked.
        steps=[
            click("New Device"),
            button("Save"),
            open_combobox("Device Type"),
            text("Clear-Com Arcadia"),
            sleep(300),
        ],
        # close the list, then the clean new-device drawer
        after=[press("Escape"), press("Escape")],
        needs="Every device type available, so the list shows all of "
        "them (Clear-Com Arcadia is the last creatable entry).",
    ),
    Shot(
        name="devices_editor-arcadia",
        doc=SOFTWARE + "devices.mdx",
        alt="The device editor for a Clear-Com Arcadia, with its credentials and monitoring",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click_sel(f"table tbody tr:has-text('{ARCADIA_DEVICE}')"),
            button("Save"),
            # DeviceConnectionSection.tsx:316-330 and DeviceMonitoringFields.tsx:110
            textbox("Arcadia Username"),
            text("Monitored via the Clear-Com Arcadia session"),
            scroll_to("span:text-matches('Monitored via the Clear-Com Arcadia session')"),
            sleep(400),
        ],
        after=[press("Escape")],
        needs=f'A Clear-Com Arcadia device named "{ARCADIA_DEVICE}" with '
        "monitoring on and a username set (any throwaway password). It does "
        "not have to be reachable.",
    ),
    Shot(
        name="devices_editor-combo8",
        doc=SOFTWARE + "devices.mdx",
        alt="The device editor for a Show Technologies Combo 8, with the subscribe control",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click_sel(f"table tbody tr:has-text('{COMBO8_DEVICE}')"),
            button("Save"),
            # DeviceConnectionSection.tsx:195-211 — the label flips to
            # "Unsubscribe" once subscribed. Never clicked.
            selector("button:text-matches('Subscribe to Combo 8|Unsubscribe')"),
            sleep(400),
        ],
        after=[press("Escape")],
        needs=f'A Show Technologies Combo 8 device named "{COMBO8_DEVICE}", '
        "with Combo 8 available (the subscribe control is absent without it).",
    ),
    Shot(
        name="devices_editor-dnb",
        doc=SOFTWARE + "devices.mdx",
        alt="The device editor for a d&b audiotechnik amplifier, with the Wink button",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click_sel(f"table tbody tr:has-text('{DND_DEVICE}')"),
            button("Save"),
            # DeviceConnectionSection.tsx:214-218. Wink is never clicked. The
            # paused / Retry connection block (:219-231) shows only if the
            # session has paused, so it is not waited on.
            button("Wink"),
            sleep(400),
        ],
        after=[press("Escape")],
        needs=f'A d&b audiotechnik device named "{DND_DEVICE}" with monitoring '
        "on. If its AES70 session has paused, the Retry connection button shows "
        "in the same row, which is fine.",
    ),
    # ── Control surfaces ─────────────────────────────────────────────
    # The surface editor is a modal dialog opened from a bridge's device
    # drawer. Key bindings stay a browser-side draft until Save, which no shot
    # presses. Use Escape, never click("Discard"): with the editor open, the
    # drawer's Discard button behind it is matched first.
    Shot(
        name="surfaces_device-drawer",
        doc=SOFTWARE + "control-surfaces.mdx",
        alt="A Boop device's drawer with the Surface section",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click_sel(f"table tbody tr:has-text('{BRIDGE_DEVICE}')"),
            button("Save"),
            button("Configure Buttons"),
            sleep(300),
        ],
        after=[press("Escape")],
        needs=f'A surface bridge device named "{BRIDGE_DEVICE}", with control '
        "surfaces enabled on the server.",
    ),
    Shot(
        name="surfaces_editor",
        doc=SOFTWARE + "control-surfaces.mdx",
        alt="The surface editor with a key selected",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click_sel(f"table tbody tr:has-text('{BRIDGE_DEVICE}')"),
            button("Save"),
            click("Configure Buttons"),
            selector("[aria-label='Surface buttons']"),
            click_sel(f"[aria-label='{SURFACE_KEY}']"),
            selector("#surface-binding-action"),
            sleep(400),
        ],
        after=[press("Escape"), press("Escape")],
        needs=f'A deck attached through "{BRIDGE_DEVICE}", with a few keys '
        f"already bound (labels and colours), including {SURFACE_KEY}.",
    ),
    Shot(
        name="surfaces_binding-chat",
        doc=SOFTWARE + "control-surfaces.mdx",
        alt="Binding a key to a chat message, with the speed button import menu open",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click_sel(f"table tbody tr:has-text('{BRIDGE_DEVICE}')"),
            button("Save"),
            click("Configure Buttons"),
            selector("[aria-label='Surface buttons']"),
            click_sel(f"[aria-label='{SURFACE_KEY}']"),
            select("Action", "Send a chat message"),
            click("Import from my speed buttons"),
            selector("[role='menuitem']"),
            sleep(300),
        ],
        # close the menu, discard the draft, close the editor
        after=[press("Escape"), press("Escape"), press("Escape")],
        needs=f'A deck on "{BRIDGE_DEVICE}" whose acting user may send chat, '
        "surface chat actions enabled, and speed buttons owned by the signed-in "
        "account. The import button is hidden when you have none.",
    ),
    Shot(
        name="surfaces_binding-estop",
        doc=SOFTWARE + "control-surfaces.mdx",
        alt="Binding a key to disengage the emergency stop",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click_sel(f"table tbody tr:has-text('{BRIDGE_DEVICE}')"),
            button("Save"),
            click("Configure Buttons"),
            selector("[aria-label='Surface buttons']"),
            click_sel(f"[aria-label='{SURFACE_KEY}']"),
            select("Action", "Emergency stop"),
            select("E-stop direction", "Disengage — hold to restart"),
            selector("#surface-binding-estop-hold"),
            sleep(300),
        ],
        after=[press("Escape"), press("Escape")],
        needs=f'A deck attached through "{BRIDGE_DEVICE}", surface e-stop '
        "actions enabled, and e-stop disengage held by both you and the panel's "
        "acting user.",
    ),
    # Cancel only clears the pending pick; the panel's user changes on
    # "Attach user" alone. Never press Enter here, because Enter confirms.
    Shot(
        name="surfaces_acts-as-confirm",
        doc=SOFTWARE + "control-surfaces.mdx",
        alt="Confirming a change to the user a panel acts as",
        goto="/devices",
        ready=[gone("Loading devices..."), button("New Device")],
        steps=[
            click_sel(f"table tbody tr:has-text('{BRIDGE_DEVICE}')"),
            button("Save"),
            click("Configure Buttons"),
            selector("[aria-label='Surface buttons']"),
            select("Attached user", PERMISSIONS_USER),
            dialog("Change this panel"),
            sleep(300),
        ],
        # Escape is the confirm's Cancel, then closes the editor
        after=[press("Escape"), press("Escape")],
        needs=f'A deck on "{BRIDGE_DEVICE}" currently attached to someone other '
        f'than "{PERMISSIONS_USER}", and an account allowed to change who a '
        "panel acts as.",
    ),
    # ── Router ───────────────────────────────────────────────────────
    # The matrix is a div grid, not a <table> (RouterMatrix.tsx). Every cell is
    # a button carrying its state in the accessible name, which makes
    # "a crosspoint that is actually wired up" directly selectable — clicking
    # an empty cell only selects it, so the editor would open blank.
    Shot(
        name="router_message-routing",
        doc=SOFTWARE + "router.mdx",
        alt="The message routing matrix",
        goto="/router/routing",
        ready=[selector(CROSSPOINT), sleep(500)],
        needs="A populated crosspoint matrix — several routed devices with a mix "
        "of on, off and filtered crosspoints so the legend is meaningful.",
    ),
    Shot(
        name="router_crosspoint-editor",
        doc=SOFTWARE + "router.mdx",
        alt="The crosspoint editor",
        goto="/router/routing",
        ready=[selector(CROSSPOINT_CONNECTED), sleep(500)],
        steps=[click_sel(CROSSPOINT_CONNECTED), text("destination"), sleep(400)],
        needs="At least one connected, enabled crosspoint.",
    ),
    Shot(
        name="router_crosspoint-filters",
        doc=SOFTWARE + "router.mdx",
        alt="Crosspoint filters",
        goto="/router/routing",
        ready=[selector(CROSSPOINT_CONNECTED), sleep(500)],
        # Nothing in the DOM marks which crosspoint carries filters — the
        # aria-label only distinguishes connected/enabled/disabled, and the
        # "filters on" state lives purely in a styled-components class. So this
        # indexes into the connected cells. Probed 2026-08-19: index 1 is
        # "Qlab Backup In -> Qlab Backup Out", the only one with filters.
        # Re-probe if the show file's routing changes.
        steps=[
            click_sel(CROSSPOINT_CONNECTED, nth=1),
            gone("No filters configured"),
            sleep(400),
        ],
        needs="Filters configured on the SECOND connected crosspoint in the "
        "matrix (reading order top-left to bottom-right). The capture asserts "
        "the filter list is non-empty and fails loudly if it is not.",
    ),
    # sACN is an engines table, not a matrix. The drawer is non-modal, so a full
    # page shot still shows the table behind it. Never match a Combobox by
    # accessible name while its popup is open — the trigger and the filter input
    # share the label (Combobox.tsx).
    Shot(
        name="router_sacn-engines",
        doc=SOFTWARE + "router.mdx",
        alt="The sACN engines table",
        goto="/router/sacn",
        ready=[searchbox("Search engines"), selector(SACN_ENGINE_ROW), sleep(500)],
        needs="At least two sACN engines — the tab shows 'No engines yet' until "
        "one exists. Ideally one in Backup mode with two or more inputs, and two "
        "engines sharing an output so the duplicate-output warning icon shows.",
    ),
    Shot(
        name="router_sacn-engine-drawer",
        doc=SOFTWARE + "router.mdx",
        alt="The sACN engine editor",
        goto="/router/sacn",
        ready=[searchbox("Search engines"), selector(SACN_ENGINE_ROW), sleep(500)],
        steps=[click_sel(SACN_ENGINE_ROW), heading("Merge"), sleep(400)],
        needs="At least one sACN engine with several inputs, so the Inputs "
        "section is not a single row.",
    ),
    Shot(
        name="router_sacn-bulk-create",
        doc=SOFTWARE + "router.mdx",
        alt="Bulk creating sACN engines",
        goto="/router/sacn",
        # the toolbar is there whether or not any engines exist, and the modal
        # opens empty, so this one needs no staged data at all
        ready=[searchbox("Search engines"), sleep(500)],
        # The modal opens empty and shows a validation error until it is filled,
        # so the shot has to walk the same worked example the docs describe.
        # Interfaces are whatever the capture host actually has; probed
        # 2026-08-19 as utun11 / vlan0 / vlan1.
        steps=[
            click("Bulk Create"),
            text("Bulk Create Engines"),
            fill("Base Name", "Stage"),
            select("Source Interface", "vlan0"),
            fill("Source Universe Range", "1-8"),
            select("Destination Interface", "vlan1"),
            fill("Destination Universe Range", "101-108"),
            gone("Give the engines a base name."),
            sleep(400),
        ],
        needs="Nothing staged, but the capture host must expose the interfaces "
        "named in the steps above.",
    ),
    Shot(
        name="router_psn",
        doc=SOFTWARE + "router.mdx",
        alt="PSN routing",
        goto="/router/psn",
        ready=[selector(PSN_CROSSPOINT), sleep(500)],
        needs="PSN routing configured between at least two endpoints.",
    ),
    Shot(
        name="router_messages",
        doc=SOFTWARE + "router.mdx",
        alt="The router messages tab with live traffic",
        goto="/router/messages",
        ready=[searchbox("Search messages")],
        settle_ms=1500,
        needs="Live message traffic flowing so the list is not empty.",
    ),
    # ── Macros ───────────────────────────────────────────────────────
    # MacroCanvasToolbar's sidebar toggle flips its title between
    # "open sidebar" and "close sidebar", so click_if only fires when collapsed.
    Shot(
        name="macros_panels-layout",
        doc=SOFTWARE + "macros.mdx",
        alt="The macros page: controls along the top, nodes down the side, canvas in the middle",
        goto="/macros",
        ready=[
            gone("loading canvas..."),
            # "loading canvas..." detaches before the toolbar and the
            # sidebar list actually mount, so steps that reach for a
            # sidebar row race the render without these
            selector("button[title='new macro']"),
            selector(".react-flow__pane"),
            sleep(400),
        ],
        steps=[
            click_if("open sidebar"),
            select("select macro", DEMO_MACRO),
            gone("select a macro to view its canvas"),
            sleep(600),
        ],
        needs=f'A macro named "{DEMO_MACRO}" with a clean trigger to command flow.',
    ),
    Shot(
        name="macros_canvas-example",
        doc=SOFTWARE + "macros.mdx",
        alt="A completed macro on the canvas",
        goto="/macros",
        ready=[
            gone("loading canvas..."),
            # "loading canvas..." detaches before the toolbar and the
            # sidebar list actually mount, so steps that reach for a
            # sidebar row race the render without these
            selector("button[title='new macro']"),
            selector(".react-flow__pane"),
            sleep(400),
        ],
        steps=[
            click_if("close sidebar"),
            select("select macro", DEMO_MACRO),
            gone("select a macro to view its canvas"),
            sleep(600),
        ],
        needs=f'A macro named "{DEMO_MACRO}".',
    ),
    Shot(
        name="macros_trigger-editor-osc",
        doc=SOFTWARE + "macros.mdx",
        alt="The OSC trigger editor showing match type",
        goto="/macros",
        ready=[
            gone("loading canvas..."),
            # "loading canvas..." detaches before the toolbar and the
            # sidebar list actually mount, so steps that reach for a
            # sidebar row race the render without these
            selector("button[title='new macro']"),
            selector(".react-flow__pane"),
            sleep(400),
        ],
        # clicking the sidebar row only selects it — the editor is behind the
        # row's "actions" dropdown (MacroCanvasSidebarItem.tsx:67)
        steps=[
            *on_macro(DEMO_MACRO),
            click_if("open sidebar"),
            row_menu("[draggable='true']", OSC_TRIGGER),
            click_text("Edit"),
            text("Match Type"),
            sleep(400),
        ],
        needs=f'A custom OSC trigger named "{OSC_TRIGGER}".',
    ),
    Shot(
        name="macros_trigger-editor-sacn",
        doc=SOFTWARE + "macros.mdx",
        alt="The sACN trigger editor",
        goto="/macros",
        ready=[
            gone("loading canvas..."),
            # "loading canvas..." detaches before the toolbar and the
            # sidebar list actually mount, so steps that reach for a
            # sidebar row race the render without these
            selector("button[title='new macro']"),
            selector(".react-flow__pane"),
            sleep(400),
        ],
        steps=[
            *on_macro(MUTE_MACRO),
            click_if("open sidebar"),
            row_menu("[draggable='true']", SACN_TRIGGER),
            click_text("Edit"),
            text("Universe"),
            sleep(400),
        ],
        needs=f'An sACN trigger named "{SACN_TRIGGER}".',
    ),
    Shot(
        name="macros_trigger-editor-wall-clock",
        doc=SOFTWARE + "macros.mdx",
        alt="The wall clock trigger editor",
        goto="/macros",
        ready=[
            gone("loading canvas..."),
            # "loading canvas..." detaches before the toolbar and the
            # sidebar list actually mount, so steps that reach for a
            # sidebar row race the render without these
            selector("button[title='new macro']"),
            selector(".react-flow__pane"),
            sleep(400),
        ],
        steps=[
            *on_macro(CLOCK_MACRO),
            click_if("open sidebar"),
            row_menu("[draggable='true']", CLOCK_TRIGGER),
            click_text("Edit"),
            text("Timezone"),
            sleep(400),
        ],
        needs=f'A wall clock trigger named "{CLOCK_TRIGGER}".',
    ),
    Shot(
        name="macros_trigger-editor-psn",
        doc=SOFTWARE + "macros.mdx",
        alt="The PSN trigger editor with tracker, axis, threshold and direction set",
        goto="/macros",
        ready=[
            gone("loading canvas..."),
            # "loading canvas..." detaches before the toolbar and the
            # sidebar list actually mount, so steps that reach for a
            # sidebar row race the render without these
            selector("button[title='new macro']"),
            selector(".react-flow__pane"),
            sleep(400),
        ],
        # the saved trigger, opened on the macro that uses it
        steps=on_macro(PSN_MACRO) + edit_part(
            PSN_TRIGGER,
            textbox("Tracker ID"),
            text("Threshold (m)"),
            sleep(400),
        ),
        after=[press("Escape")],
        needs=f'A saved PSN trigger named "{PSN_TRIGGER}" (tracker 1, axis Z, '
        f'above 2 m) used by the "{PSN_MACRO}" macro. A PSN source sending '
        "trackers is optional — it adds the Discovered Trackers picker above "
        "Tracker ID.",
    ),
    Shot(
        name="macros_trigger-editor-monitor",
        doc=SOFTWARE + "macros.mdx",
        alt="The Monitor trigger editor with a device and a transition",
        goto="/macros",
        ready=macros_ready(),
        # MonitorTriggerConfig.tsx:82-110 — Device combobox and Transition select
        steps=on_macro(MONITOR_MACRO) + edit_part(
            MONITOR_TRIGGER,
            selector("#monitor-trigger-direction"),
            text("Transition"),
            sleep(400),
        ),
        after=[press("Escape")],
        needs=f'A saved Monitor trigger named "{MONITOR_TRIGGER}" on '
        f'"{DND_DEVICE}" (monitoring on), transition Down. The Monitor trigger '
        "needs monitoring and the Monitor trigger available.",
    ),
    Shot(
        name="macros_trigger-editor-server-event",
        doc=SOFTWARE + "macros.mdx",
        alt="The Server Event trigger editor with Show Start selected",
        goto="/macros",
        ready=macros_ready(),
        # ServerEventTriggerConfig.tsx:38-60
        steps=on_macro(SHOW_START_MACRO) + edit_part(
            SERVER_EVENT_TRIGGER,
            selector("#server-event-trigger-event"),
            sleep(400),
        ),
        after=[press("Escape")],
        needs=f'A saved Server Event trigger named "{SERVER_EVENT_TRIGGER}" '
        "set to Show Start.",
    ),
    Shot(
        name="macros_input-osc",
        doc=SOFTWARE + "macros.mdx",
        alt="The OSC input editor with one address and a float argument",
        goto="/macros",
        ready=macros_ready(),
        # OscInputConfig.tsx:80-141 (heading "OSC Addresses", ids osc-input-address-N-*)
        steps=on_macro(FADER_MACRO) + edit_part(
            OSC_INPUT,
            selector("#osc-input-address-0-address"),
            sleep(400),
        ),
        after=[press("Escape")],
        needs=f'A saved OSC input named "{OSC_INPUT}" with one address '
        "(key fader, /demo/fader, Float argument level).",
    ),
    Shot(
        name="macros_input-psn",
        doc=SOFTWARE + "macros.mdx",
        alt="The PSN input editor with a tracker selected",
        goto="/macros",
        ready=macros_ready(),
        # PsnInputConfig.tsx:44-54 (Tracker ID field)
        steps=on_macro(TRACKER_MACRO) + edit_part(
            PSN_INPUT,
            selector("#psn-input-tracker-id"),
            sleep(400),
        ),
        after=[press("Escape")],
        needs=f'A saved PSN input named "{PSN_INPUT}" on tracker 1. A live PSN '
        "source adds the Discovered Trackers picker above Tracker ID.",
    ),
    Shot(
        name="macros_output-sacn",
        doc=SOFTWARE + "macros.mdx",
        alt="The sACN output editor with interface, universe and channels",
        goto="/macros",
        ready=macros_ready(),
        # SacnOutputConfig.tsx:169-252; the Output Type select is
        # OutputPanel.tsx:181. Only opened, never saved.
        steps=on_macro(TRACKER_MACRO) + edit_part(
            SACN_OUTPUT,
            selector("#sacn-output-interface"),
            selector("#sacn-output-universe"),
            sleep(500),
        ),
        after=[press("Escape")],
        needs=f'A saved sACN output named "{SACN_OUTPUT}" (universe 20, pan, tilt '
        "and dimmer channels). sACN macro output needs the "
        "sACN router and sACN macro output available.",
    ),
    Shot(
        name="macros_macros-using-this-trigger",
        doc=SOFTWARE + "macros.mdx",
        alt="The Macros using this trigger section of the trigger editor",
        goto="/macros",
        ready=[
            gone("loading canvas..."),
            # "loading canvas..." detaches before the toolbar and the
            # sidebar list actually mount, so steps that reach for a
            # sidebar row race the render without these
            selector("button[title='new macro']"),
            selector(".react-flow__pane"),
            sleep(400),
        ],
        steps=[
            *on_macro(SHARED_MACRO),
            click_if("open sidebar"),
            row_menu("[draggable='true']", SHARED_TRIGGER),
            click_text("Edit"),
            text("macros using this trigger"),
            sleep(400),
        ],
        # the box is a plain div whose heading is an h3 — the CSS-module class
        # is hashed, so anchor on the heading text instead
        clip="div:has(> h3:text-is('Macros using this trigger'))",
        needs=f'A trigger named "{SHARED_TRIGGER}" used by two or more macros.',
    ),
    Shot(
        name="macros_command-device-oca",
        doc=SOFTWARE + "macros.mdx",
        # Not the object tree: a d&b target renders DnbCommandConfig's channel
        # picker (Channel -> Ch D -> Mute/Unmute, with the resolved OcaMute -
        # Config / Mute path underneath). macros.mdx:145 describes browsing the
        # object tree itself, which needs a non-d&b AES70 device to illustrate.
        alt="A d&b device command muting an OCA channel",
        goto="/macros",
        ready=[
            gone("loading canvas..."),
            # "loading canvas..." detaches before the toolbar and the
            # sidebar list actually mount, so steps that reach for a
            # sidebar row race the render without these
            selector("button[title='new macro']"),
            selector(".react-flow__pane"),
            sleep(400),
        ],
        steps=[
            *on_macro(MUTE_MACRO),
            click_if("open sidebar"),
            # This one sits far enough down the sidebar list that hovering it
            # times out, unlike the shorter-named commands above. The sidebar's
            # filter box narrows the list to a single row first; it is cleared
            # again once the editor is open so the sidebar looks normal in the
            # shot.
            fill("filter...", OCA_COMMAND),
            row_menu("[draggable='true']", OCA_COMMAND),
            click_text("Edit"),
            fill("filter...", ""),
            text("Command Type"),
            sleep(1200),
        ],
        needs=f'A device command named "{OCA_COMMAND}" pointing at a reachable '
        "AES70/OCA device, so the object tree actually populates. The command "
        "cannot even be saved without one — a target is required, the target "
        "picker only fills from a live device, and the server rejects the save "
        "with 'Please fix validation errors before saving.' Note the Device "
        "picker lists only macro-enabled devices, and a d&b device renders "
        "DnbCommandConfig's target picker rather than the AES70 object tree.",
    ),
    Shot(
        name="macros_command-raw-tcp",
        doc=SOFTWARE + "macros.mdx",
        alt="The raw TCP command editor",
        goto="/macros",
        ready=[
            gone("loading canvas..."),
            # "loading canvas..." detaches before the toolbar and the
            # sidebar list actually mount, so steps that reach for a
            # sidebar row race the render without these
            selector("button[title='new macro']"),
            selector(".react-flow__pane"),
            sleep(400),
        ],
        steps=[
            *on_macro(CLOCK_MACRO),
            click_if("open sidebar"),
            row_menu("[draggable='true']", RAW_TCP_COMMAND),
            click_text("Edit"),
            text("Framing Type"),
            sleep(400),
        ],
        needs=f'A raw TCP command named "{RAW_TCP_COMMAND}".',
    ),
    Shot(
        name="macros_command-email",
        doc=SOFTWARE + "macros.mdx",
        alt="The email command editor",
        goto="/macros",
        ready=[
            gone("loading canvas..."),
            # "loading canvas..." detaches before the toolbar and the
            # sidebar list actually mount, so steps that reach for a
            # sidebar row race the render without these
            selector("button[title='new macro']"),
            selector(".react-flow__pane"),
            sleep(400),
        ],
        steps=[
            *on_macro(MONITOR_MACRO),
            click_if("open sidebar"),
            row_menu("[draggable='true']", EMAIL_COMMAND),
            click_text("Edit"),
            text("Subject"),
            sleep(400),
        ],
        needs=f'An email command named "{EMAIL_COMMAND}".',
    ),
    Shot(
        name="macros_command-device-tipi",
        doc=SOFTWARE + "macros.mdx",
        alt="A Linea Research Tipi device command setting an input gain",
        goto="/macros",
        ready=[
            gone("loading canvas..."),
            # "loading canvas..." detaches before the toolbar and the
            # sidebar list actually mount, so steps that reach for a
            # sidebar row race the render without these
            selector("button[title='new macro']"),
            selector(".react-flow__pane"),
            sleep(400),
        ],
        # An existing saved command rather than a new one: the Command picker's
        # labels come from the server's device definitions. Filtered first, as
        # in macros_command-device-oca.
        steps=[
            *on_macro(FADER_MACRO),
            click_if("open sidebar"),
            fill("filter...", TIPI_COMMAND),
            row_menu("[draggable='true']", TIPI_COMMAND),
            click_text("Edit"),
            fill("filter...", ""),
            text("Command Type"),
            # only renders once the device definition has resolved and the
            # command type is set_input_gain
            text("Gain (dB)"),
            sleep(600),
        ],
        needs=f'A device command named "{TIPI_COMMAND}" targeting a Linea '
        "Research Tipi device, command Set Input Gain, with an input and a gain "
        "set. The device must be in the show file and macro-enabled; it does "
        "not have to be reachable.",
    ),
    Shot(
        name="macros_command-device-combo8",
        doc=SOFTWARE + "macros.mdx",
        alt="A Show Technologies Combo 8 device command switching Output 1 on",
        goto="/macros",
        ready=[
            gone("loading canvas..."),
            # "loading canvas..." detaches before the toolbar and the
            # sidebar list actually mount, so steps that reach for a
            # sidebar row race the render without these
            selector("button[title='new macro']"),
            selector(".react-flow__pane"),
            sleep(400),
        ],
        steps=[
            *on_macro(SHOW_START_MACRO),
            click_if("open sidebar"),
            fill("filter...", COMBO8_COMMAND),
            row_menu("[draggable='true']", COMBO8_COMMAND),
            click_text("Edit"),
            fill("filter...", ""),
            text("Command Type"),
            # the Output / State pair only renders for the setOutput command
            selector("#show-technologies-combo8-output-channel"),
            selector("#show-technologies-combo8-state"),
            sleep(600),
        ],
        needs=f'A device command named "{COMBO8_COMMAND}" targeting a Show '
        "Technologies Combo 8, command Set Output, Output 1, state On. The "
        "device must be in the show file and macro-enabled; it does not have "
        "to be reachable.",
    ),
    Shot(
        name="macros_command-device-arcadia",
        doc=SOFTWARE + "macros.mdx",
        alt="A Clear-Com Arcadia device command calling a role",
        goto="/macros",
        ready=macros_ready(),
        # ClearcomArcadiaCommandConfig.tsx:51 -> CallRoleFields.tsx (#clearcom-call-text)
        steps=on_macro(SHOW_START_MACRO) + edit_part(
            ARCADIA_COMMAND,
            text("Command Type"),
            selector("#clearcom-call-text"),
            sleep(600),
        ),
        after=[press("Escape")],
        needs=f'A device command named "{ARCADIA_COMMAND}" targeting '
        f'"{ARCADIA_DEVICE}", command Call Role. The device must be in the '
        "show file and macro-enabled; it does not have to be reachable (the "
        "editor then shows a not-connected banner and no roles).",
    ),
    Shot(
        name="macros_transformer-map",
        doc=SOFTWARE + "macros.mdx",
        alt="The Map transformer editor",
        goto="/macros",
        ready=[
            gone("loading canvas..."),
            # "loading canvas..." detaches before the toolbar and the
            # sidebar list actually mount, so steps that reach for a
            # sidebar row race the render without these
            selector("button[title='new macro']"),
            selector(".react-flow__pane"),
            sleep(400),
        ],
        steps=[
            click_if("close sidebar"),
            select("select macro", FADER_MACRO),
            gone("select a macro to view its canvas"),
            node_edit(MAP_NODE),
            sleep(600),
        ],
        needs=f'The "{FADER_MACRO}" macro must contain a Map transformer node.',
    ),
    Shot(
        name="macros_transformer-edge-detect",
        doc=SOFTWARE + "macros.mdx",
        alt="The Edge Detect transformer editor",
        goto="/macros",
        ready=[
            gone("loading canvas..."),
            # "loading canvas..." detaches before the toolbar and the
            # sidebar list actually mount, so steps that reach for a
            # sidebar row race the render without these
            selector("button[title='new macro']"),
            selector(".react-flow__pane"),
            sleep(400),
        ],
        steps=[
            click_if("close sidebar"),
            select("select macro", FADER_MACRO),
            gone("select a macro to view its canvas"),
            node_edit(EDGE_DETECT_NODE),
            sleep(600),
        ],
        needs=f'The "{FADER_MACRO}" macro must contain an Edge Detect transformer node.',
    ),
    Shot(
        name="macros_transformer-track",
        doc=SOFTWARE + "macros.mdx",
        alt="The Track transformer editor with waypoints and targets",
        goto="/macros",
        ready=macros_ready(),
        # the label filter of node_edit("Track") would also match the input node
        # "Performer Tracker", so scope to the transformer node class instead.
        # TransformerNode.tsx:215 title="edit"; TrackInputSettings.tsx:146
        steps=open_macro(
            PORTAL_MACRO,
            selector(f".react-flow__node-transformer:has-text('{TRACK_NODE}')"),
        ) + [
            click_sel(
                f".react-flow__node-transformer:has-text('{TRACK_NODE}') "
                "button[title='edit']"
            ),
            selector("#track-input-mode"),
            # the 3D plot mounts after the form
            sleep(1_200),
        ],
        # Save leaves this editor open and is never pressed; Escape closes it
        after=[press("Escape")],
        needs=f'The "{PORTAL_MACRO}" macro, holding a Track transformer '
        "with three waypoints and targets for the x, y and z of an OSC output.",
    ),
    Shot(
        name="macros_canvas-streaming",
        doc=SOFTWARE + "macros.mdx",
        alt="A macro that streams a PSN tracker through a Map into an sACN output",
        goto="/macros",
        ready=macros_ready(),
        steps=open_macro(
            TRACKER_MACRO,
            selector(".react-flow__node-output"),
            selector(".react-flow__node-transformer"),
            sleep(800),
        ),
        needs=f'The "{TRACKER_MACRO}" macro: '
        f'"{PSN_INPUT}" -> Map -> "{SACN_OUTPUT}".',
    ),
    Shot(
        name="macros_canvas-fader-follow",
        doc=SOFTWARE + "macros.mdx",
        alt="A macro that follows an OSC fader through Map and Edge Detect",
        goto="/macros",
        ready=macros_ready(),
        steps=open_macro(
            FADER_MACRO,
            selector(".react-flow__node-input"),
            selector(".react-flow__node-transformer"),
            sleep(800),
        ),
        needs=f'The "{FADER_MACRO}" macro: "{OSC_INPUT}" -> Map -> an OSC '
        "output, and the input -> Edge Detect -> a device command.",
    ),
    Shot(
        name="macros_canvas-monitor-alert",
        doc=SOFTWARE + "macros.mdx",
        alt="A macro that sends an email when a monitored device goes down",
        goto="/macros",
        ready=macros_ready(),
        steps=open_macro(
            MONITOR_MACRO,
            selector(".react-flow__node-trigger"),
            selector(".react-flow__node-command"),
            sleep(800),
        ),
        needs=f'The "{MONITOR_MACRO}" macro: "{MONITOR_TRIGGER}" -> an email command.',
    ),
    # ── Haze Watch ───────────────────────────────────────────────────
    Shot(
        name="haze-watch_live-tab",
        doc=SOFTWARE + "haze-watch.mdx",
        alt="The Haze Watch live tab",
        goto="/haze-watch/live",
        ready=[text("Current Average")],
        settle_ms=1500,
        needs="Sensors reporting, with enough history for the moving average "
        "graph to draw a real line.",
    ),
    Shot(
        name="haze-watch_triggers",
        doc=SOFTWARE + "haze-watch.mdx",
        alt="The Haze Watch triggers tab",
        goto="/haze-watch/triggers",
        ready=[gone("Loading triggers...")],
        needs="At least two configured haze triggers.",
    ),
    Shot(
        name="haze-watch_trigger-editor",
        doc=SOFTWARE + "haze-watch.mdx",
        alt="The Haze Watch trigger editor",
        goto="/haze-watch/triggers",
        ready=[gone("Loading triggers...")],
        steps=[click_sel("table tbody tr", nth=0), sleep(400)],
        needs="At least one configured haze trigger.",
    ),
    Shot(
        name="haze-watch_commands",
        doc=SOFTWARE + "haze-watch.mdx",
        alt="The Haze Watch commands tab",
        goto="/haze-watch/commands",
        ready=[gone("Loading commands...")],
        needs="At least two configured haze commands.",
    ),
    Shot(
        name="haze-watch_command-editor",
        doc=SOFTWARE + "haze-watch.mdx",
        alt="The Haze Watch command editor with above, below and E-Stop messages",
        goto="/haze-watch/commands",
        ready=[gone("Loading commands...")],
        steps=[click_sel("table tbody tr", nth=0), sleep(400)],
        needs="At least one haze command with above, below and E-Stop messages set.",
    ),
    # ── Chat ─────────────────────────────────────────────────────────
    Shot(
        name="chat_overview",
        doc=SOFTWARE + "chat.mdx",
        alt="The chat page",
        goto="/chat",
        ready=[button("new channel")],
        settle_ms=800,
        needs="Three or four channels with message history at mixed priorities "
        "(info, attention, urgent) so the styling differences are visible.",
    ),
    Shot(
        name="chat_channel-row-menu",
        doc=SOFTWARE + "chat.mdx",
        alt="The channel list with the row menu open",
        goto="/chat",
        ready=[button("new channel")],
        steps=[
            row_menu("[class*='channelRow']", DEMO_CHANNEL),
            text("OSC API"),
        ],
        needs=f'A channel named "{DEMO_CHANNEL}".',
    ),
    Shot(
        name="chat_speed-buttons-dialog",
        doc=SOFTWARE + "chat.mdx",
        alt="The speed buttons dialog",
        goto="/chat",
        ready=[button("new channel")],
        steps=[click("Manage speed buttons"), dialog("Speed Buttons")],
        needs="A few speed buttons already configured, at least one with confetti.",
    ),
    Shot(
        name="chat_osc-api-dialog",
        doc=SOFTWARE + "chat.mdx",
        alt="The OSC API dialog for a chat channel",
        goto="/chat",
        ready=[button("new channel")],
        steps=[
            row_menu("[class*='channelRow']", DEMO_CHANNEL),
            # SndwrksDropdownMenu items are role="menuitem", not buttons.
            click_text("OSC API"),
            dialog("OSC API"),
        ],
        needs=f'A channel named "{DEMO_CHANNEL}".',
    ),
    Shot(
        name="chat_popout",
        doc=SOFTWARE + "chat.mdx",
        alt="The chat pop-out window with just channels and messages",
        # the pop-out route has no nav sidebar or header, so the app-shell
        # wait (which looks for the Settings nav link) is skipped
        goto="/chat-popout",
        app_ready=False,
        ready=[
            button("new channel"),
            selector(f"[class*='channelRow']:has-text('{DEMO_CHANNEL}')"),
        ],
        # the pop-out opens with nothing selected
        steps=[
            click_sel(f"[class*='channelRow']:has-text('{DEMO_CHANNEL}') button", nth=0),
            gone("select a channel to start chatting"),
            sleep(400),
        ],
        settle_ms=800,
        needs=f'A channel named "{DEMO_CHANNEL}" with some message history.',
    ),
    # ── Utility ──────────────────────────────────────────────────────
    Shot(
        name="utility_network-scan-config",
        doc=SOFTWARE + "utility.mdx",
        alt="The network scan configuration panel",
        goto="/utility/network",
        ready=[text("Scan Speeds")],
        needs="Interfaces configured so the available networks accordion has "
        "real subnets in it.",
    ),
    Shot(
        name="utility_scan-confirm",
        doc=SOFTWARE + "utility.mdx",
        alt="The Start Network Scan confirmation summary",
        goto="/utility/network",
        ready=[text("Scan Speeds")],
        steps=[
            click_sel(ADD_TO_SCAN),
            click("Start Scan"),
            text("Start Network Scan?"),
        ],
        needs="A small include range preloaded so the estimate reads sensibly. "
        "Start Scan stays disabled until at least one valid include network is "
        "set. If a previous scan's results are still on screen, press New Scan "
        "first — ScanResults renders in place of the config form.",
    ),
    Shot(
        name="utility_scan-progress",
        doc=SOFTWARE + "utility.mdx",
        alt="A network scan in progress",
        goto="/utility/network",
        ready=[text("Scan Speeds")],
        steps=[
            click_sel(ADD_TO_SCAN),
            click("Start Scan"),
            text("Start Network Scan?"),
            # ScanConfirmModal's primary action is "Confirm", and its label
            # wraps a <Kbd>, so the accessible name is "Confirm \u23ce".
            click("Confirm", exact=False),
            button("Cancel Scan"),
        ],
        # Do NOT raise settle_ms here. The confirm modal estimates ~13s for a
        # /24 at cruise, but the mocked scanner ignores speed and returns in
        # about a second — a 4s settle lands on ScanResults with the
        # "Network scan complete" toast still up. The default 400ms is the only
        # window ScanRunning is actually on screen, so this shot reads
        # "0% — 0 devices found — Elapsed: 0s". That is the honest running
        # state; against a real scanner it will fill in on its own.
        destructive=True,
        needs="Nothing preloaded — the shot scans SCAN_NETWORK itself.",
    ),
    Shot(
        name="utility_scan-results",
        doc=SOFTWARE + "utility.mdx",
        alt="Network scan results",
        goto="/utility/network",
        ready=[text("Scan Speeds")],
        # scanStatus and currentNetworkScan live in the frontend store, and
        # NetworkScan only renders ScanResults while hasResults is true. Nothing
        # rehydrates that on load, so a scan run in an earlier session is gone by
        # the time this navigates — the shot has to run its own scan and sit
        # through it. "New Scan" is ScanResults' action bar, i.e. the completion
        # signal; the timeout covers the scan itself, not just a render.
        steps=[
            click_sel(ADD_TO_SCAN),
            click("Start Scan"),
            text("Start Network Scan?"),
            click("Confirm", exact=False),
            button("New Scan", timeout=120_000),
        ],
        destructive=True,
        needs="Nothing preloaded — the shot scans SCAN_NETWORK itself. Keep that "
        "a /24 at cruise speed so the wait stays inside the timeout.",
    ),
    Shot(
        name="utility_events",
        doc=SOFTWARE + "utility.mdx",
        alt="The events tab",
        goto="/utility/events",
        ready=[gone("Loading events...")],
        needs="Enough server history that the events list is full.",
    ),
    Shot(
        name="utility_syslog",
        doc=SOFTWARE + "utility.mdx",
        alt="The syslog tab",
        goto="/utility/syslog",
        ready=[gone("Loading syslog messages...")],
        needs="A device shipping syslog to the server on UDP 1514.",
    ),
    Shot(
        name="utility_psn-monitor",
        doc=SOFTWARE + "utility.mdx",
        alt="The PSN monitor",
        goto="/utility/psn",
        settle_ms=1500,
        needs="A PSN source sending trackers, otherwise this shows the "
        "'No PSN trackers are currently being received.' empty state. The tab "
        "only exists when PSN routing is available.",
    ),
    Shot(
        name="utility_sacn-monitor",
        doc=SOFTWARE + "utility.mdx",
        alt="The sACN monitor with a universe selected",
        goto="/utility/sacn",
        ready=[selector("[data-testid^='universe-row-']")],
        steps=[
            click_sel("[data-testid^='universe-row-']", nth=0),
            click_sel("[data-testid^='source-button-']", nth=0),
            selector("[data-testid='sacn-dmx-grid']"),
        ],
        needs="A live sACN source transmitting on at least one universe.",
    ),
    Shot(
        name="utility_sacn-test-patterns",
        doc=SOFTWARE + "utility.mdx",
        alt="The sACN test pattern form under the monitor",
        goto="/utility/sacn",
        ready=[selector("#test-pattern-type")],
        # Form only — Start is never pressed, so nothing is output. An
        # interface is picked because the form shows an error under an empty one.
        steps=[
            select("Pattern type", "Chase"),
            # 21-22: clear of universe 1, which is live on the capture rig
            fill("Universe end", "22"),
            fill("Universe start", "21"),
            open_combobox("Interface"),
            click_sel("[role='option']", nth=0),
            scroll_to("#test-pattern-duration"),
            sleep(400),
        ],
        needs="Test patterns enabled on the server, the signed-in account "
        "holding the test pattern view and run permissions, and at least one "
        "sACN interface. Nothing already running on universes 21-22.",
    ),
    Shot(
        name="utility_sacn-test-patterns-active",
        doc=SOFTWARE + "utility.mdx",
        alt="A chase test pattern running, listed under Active Patterns",
        goto="/utility/sacn",
        ready=[selector("#test-pattern-type")],
        # LIVE DMX. This starts a real Chase on universes 21-22 and anything
        # patched to those universes will move. The E-Stop does not stop test
        # patterns; `after` stops it. Only run against a rig that is safe to drive.
        steps=[
            select("Pattern type", "Chase"),
            # 21-22: clear of universe 1, which is live on the capture rig
            fill("Universe end", "22"),
            fill("Universe start", "21"),
            open_combobox("Interface"),
            click_sel("[role='option']", nth=0),
            click("Start"),
            button(SACN_TEST_PATTERN_STOP),
            scroll_to("#test-pattern-duration"),
            sleep(600),
        ],
        destructive=True,
        after=[
            click_if(SACN_TEST_PATTERN_STOP),
            # let the stop request leave before the page closes
            sleep(800),
        ],
        needs="As utility_sacn-test-patterns, plus universes 21-22 safe to run "
        "a chase on, or nothing patched there at all.",
    ),
    # Multicast shots show the table and the drawer only. Start probe is never
    # pressed (00 §4.12, §5.5), so no shot is destructive.
    Shot(
        name="utility_multicast",
        doc=SOFTWARE + "utility.mdx",
        alt="The multicast diagnostics table, one row per network interface",
        goto="/utility/multicast",
        ready=[
            selector("[data-testid='multicast-diagnostics']"),
            selector("[data-testid='multicast-diagnostics'] table tbody tr"),
            sleep(500),
        ],
        settle_ms=800,
        needs=SYSTEM_CONTROL_NEEDS + " Without it the page shows a "
        "'not connected' note instead of the table.",
    ),
    Shot(
        name="utility_multicast-interface-drawer",
        doc=SOFTWARE + "utility.mdx",
        alt="The multicast interface drawer with its Dante readiness checks",
        goto="/utility/multicast",
        ready=[
            selector("[data-testid='multicast-diagnostics'] table tbody tr"),
            sleep(500),
        ],
        # the FIRST interface row, positional on purpose (00 §4.8). The drawer
        # holds a probe form; Start probe is not touched.
        steps=[
            click_sel("[data-testid='multicast-diagnostics'] table tbody tr", nth=0),
            selector("[data-testid='multicast-interface-drawer']"),
            selector("[data-testid='multicast-drawer-dante-readiness']"),
            sleep(500),
        ],
        after=[press("Escape")],
        needs=SYSTEM_CONTROL_NEEDS + " The shot opens the FIRST interface row, "
        "so that row should be an interesting one; the Dante readiness section "
        "needs Dante readiness available.",
    ),
    # ── Cloud ────────────────────────────────────────────────────────
    Shot(
        name="cloud_subscription-panel",
        doc=SOFTWARE + "cloud.mdx",
        alt="The Subscription panel in global settings",
        goto="/settings/global",
        ready=[
            heading("Global"),
            selector("[data-testid='subscription-status']"),
        ],
        # the section has no testid of its own; the status row is its direct child
        clip="div:has(> [data-testid='subscription-status'])",
        needs="The cloud subscription panel enabled on the server and a server "
        "that has checked in with the cloud, so Last verified is not 'Never'.",
    ),
    # ── Settings ─────────────────────────────────────────────────────
    # Every panel is a real route. Note hazeWatch and backupRestore are
    # camelCase while the top-level routes are kebab-case.
    Shot(
        name="settings_global",
        doc=SOFTWARE + "settings.mdx",
        alt="The global settings panel",
        goto="/settings/global",
        ready=[heading("Global")],
    ),
    Shot(
        name="settings_network-scan",
        doc=SOFTWARE + "settings.mdx",
        alt="The Network Scan section of the global settings, with excluded interfaces and IP ranges",
        goto="/settings/global",
        ready=[
            heading("Global"),
            selector("[data-testid='network-scan-section']"),
            text("Scan the network for devices"),
        ],
        steps=[scroll_to("[data-testid='network-scan-section']"), sleep(300)],
        clip="[data-testid='network-scan-section']",
        # the known-interface list arrives by a separate request after mount
        settle_ms=800,
        needs="Network topology available — the section is absent otherwise. "
        "Ideally one excluded interface and one excluded range (e.g. "
        "10.0.0.0/24) so neither list is empty.",
    ),
    Shot(
        name="settings_mdns-exclusions",
        doc=SOFTWARE + "settings.mdx",
        alt="The mDNS Discovery section of the global settings, listing interfaces that can be excluded",
        goto="/settings/global",
        ready=[
            heading("Global"),
            selector("[data-testid='mdns-discovery-section']"),
            # the checkboxes only render once system control reports interfaces
            selector("[data-testid='mdns-discovery-section'] [id^='global-mdns-exclude-']"),
        ],
        steps=[scroll_to("[data-testid='mdns-discovery-section']"), sleep(300)],
        clip="[data-testid='mdns-discovery-section']",
        settle_ms=800,
        needs=SYSTEM_CONTROL_NEEDS + " The section needs mDNS discovery available.",
    ),
    Shot(
        name="settings_server",
        doc=SOFTWARE + "settings.mdx",
        alt="The Server settings panel with its interface list and network parameters",
        goto="/settings/server",
        ready=[heading("Server")],
        needs="Interfaces configured with at least one VLAN, so the panel is not bare.",
    ),
    Shot(
        name="settings_profile",
        doc=SOFTWARE + "settings.mdx",
        alt="The profile settings panel",
        goto="/settings/profile",
        ready=[heading("Profile")],
    ),
    Shot(
        name="settings_users",
        doc=SOFTWARE + "settings.mdx",
        alt="The users settings panel",
        goto="/settings/users",
        ready=[heading("Users"), gone("No users yet.")],
        needs="Two or more users, so the list is not a single row.",
    ),
    Shot(
        name="settings_users-add",
        doc=SOFTWARE + "users-and-permissions.mdx",
        alt="The add user form",
        goto="/settings/users",
        ready=[heading("Users")],
        steps=[click("Add user"), sleep(400)],
    ),
    Shot(
        name="settings_users-permissions",
        doc=SOFTWARE + "users-and-permissions.mdx",
        alt="The permission editor for a user",
        goto="/settings/users",
        # UserSettings.tsx renders a div list of UserRow cards, not a table, and
        # the section heading carries a count ("Users (7)") so it will not match
        # exactly. The "New user defaults" title is the one fixed string here.
        ready=[text("New user defaults")],
        steps=[
            # UserRow's only named control is its dropdown trigger.
            click_sel(f"[aria-label='Actions for {PERMISSIONS_USER}']"),
            click_text("Permissions"),
            text(f"Permissions \u2014 {PERMISSIONS_USER}"),
            sleep(400),
        ],
        needs=f'A second human user named "{PERMISSIONS_USER}" to open, so you '
        "are not editing your own permissions. It must not be an isSndwrks "
        "user — their permissions are locked to full and the Permissions menu "
        "item renders disabled.",
    ),
    Shot(
        name="surfaces_service-user-permissions",
        doc=SOFTWARE + "control-surfaces.mdx",
        alt="The permission editor for a panel's service user",
        goto="/settings/users",
        ready=[text("New user defaults"), text("Service users")],
        steps=[
            click_sel(f"[aria-label='Actions for {SERVICE_USER}']"),
            # menu items are role="menuitem", not buttons
            click_sel("[role='menuitem']:has-text('Permissions')"),
            text(f"What this panel may do — {SERVICE_USER}"),
            sleep(400),
        ],
        after=[press("Escape")],
        needs=f'A service user named "{SERVICE_USER}".',
    ),
    Shot(
        name="settings_integrity",
        doc=SOFTWARE + "settings.mdx",
        alt="The Integrity settings panel with its status, operational settings and findings",
        goto="/settings/integrity",
        ready=[heading("Integrity"), heading("Findings")],
        settle_ms=800,
        needs="The account holding the integrity view permission. At least one "
        "finding, so the findings table is not 'No findings.'",
    ),
    # ── Lock screen ──────────────────────────────────────────────────
    # Everything here needs the lock screen available — with it
    # off the menu items and row buttons are absent from the DOM. The lock is
    # per user, so locking "my screens" also locks every other browser the
    # harness account is signed in on until `after` unlocks it.
    Shot(
        name="lock_profile-menu",
        doc=SOFTWARE + "users-and-permissions.mdx",
        alt="The account menu with the lock screen options",
        goto="/",
        steps=[
            # HeaderProfileMenu's trigger is icon-only with title="account"
            click("account"),
            text("Lock my screens", exact=True),
            sleep(300),
        ],
        needs="The lock screen available, and the signed-in account "
        "holding lockAll so both menu items show.",
    ),
    Shot(
        name="lock_screen",
        doc=SOFTWARE + "users-and-permissions.mdx",
        alt="The lock screen showing the show logo and show name",
        goto="/",
        steps=[
            click("account"),
            click_text("Lock my screens", exact=True),
            selector("[data-testid='lock-screen']"),
            # the logo is fetched after the gate swaps in
            sleep(1500),
        ],
        # ParticleNetworkBackground draws a static frame under reduced motion,
        # so the shot does not depend on where the dots drifted to
        reduced_motion=True,
        # headless firefox grants fullscreen at its own 1366x768 screen size,
        # which shrinks the takeover inside the 1600x1000 capture. Refusing it
        # also shows the "Enter fullscreen" button, which is what an
        # OSC-triggered lock looks like anyway.
        init_script="Element.prototype.requestFullscreen = () => Promise.reject(new Error('blocked for capture'));",
        settle_ms=800,
        destructive=True,
        after=[click_if("Unlock")],
        needs="The lock screen and files available, a show name set, "
        "and a show logo uploaded in Settings → Global → Show Information.",
    ),
    Shot(
        name="lock_users-panel",
        doc=SOFTWARE + "users-and-permissions.mdx",
        alt="The users panel with one user locked",
        goto="/settings/users",
        ready=[text("New user defaults")],
        steps=[
            click_sel(f"[aria-label='Lock screens for {PERMISSIONS_USER}']"),
            selector("[data-testid^='locked-badge-']"),
            sleep(300),
        ],
        destructive=True,
        after=[click_if(f"Unlock screens for {PERMISSIONS_USER}")],
        needs=f'The lock screen available and the human user "{PERMISSIONS_USER}".',
    ),
    Shot(
        name="settings_chat",
        doc=SOFTWARE + "settings.mdx",
        alt="The chat notification settings panel",
        goto="/settings/chat",
        ready=[heading("Chat")],
    ),
    Shot(
        name="settings_router",
        doc=SOFTWARE + "settings.mdx",
        alt="The router settings panel",
        goto="/settings/router",
        ready=[heading("Router")],
    ),
    Shot(
        name="settings_sacn",
        doc=SOFTWARE + "settings.mdx",
        alt="The sACN settings panel",
        goto="/settings/sacn",
        ready=[heading("sACN")],
    ),
    Shot(
        name="settings_psn",
        doc=SOFTWARE + "settings.mdx",
        alt="The PSN settings panel",
        goto="/settings/psn",
        ready=[heading("PSN")],
    ),
    Shot(
        name="settings_syslog",
        doc=SOFTWARE + "settings.mdx",
        alt="The syslog settings panel",
        goto="/settings/syslog",
        ready=[heading("Syslog")],
    ),
    Shot(
        name="settings_backup-restore",
        doc=SOFTWARE + "settings.mdx",
        alt="The backup and restore settings panel",
        goto="/settings/backupRestore",
        ready=[heading("Backup & Restore")],
    ),
    # Clicks nothing inside the section: Factory Reset is a confirm-and-wipe
    # (00 §4.3), and even its dialog is not opened.
    Shot(
        name="settings_factory-reset",
        doc=SOFTWARE + "settings.mdx",
        alt="The Factory Reset section of the backup and restore settings, with its warning",
        goto="/settings/backupRestore",
        ready=[
            heading("Backup & Restore"),
            selector("h4:text-is('Factory Reset')"),
        ],
        steps=[scroll_to("h4:text-is('Factory Reset')"), sleep(300)],
        # no testid; the section is the div that directly holds its h4
        # (FactoryResetSection.tsx:75-76)
        clip="div:has(> h4:text-is('Factory Reset'))",
        settle_ms=600,
        needs="Factory Reset available, so Backup & Restore "
        "renders the Factory Reset section.",
    ),
]


# Screenshots the docs reference that this harness deliberately does not take:
#
#   quick-setup.mdx — the browser's certificate-untrusted warning. That is
#   browser chrome, not page content, and page.screenshot() cannot reach it.


def by_name(name):
    for shot in SHOTS:
        if shot.name == name:
            return shot
    return None
