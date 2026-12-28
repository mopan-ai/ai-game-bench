# Tactical roguelike browser pilot v1 — proposed

Freeze the approved prompt, rubric and policy hash before generation. This is a
**contributor method proposal**, not an approved task or a calibrated game judge.
Use only the public repository and ordinary user interfaces. The method applies
to any compatible game-creation platform; no platform-specific API, private
script, admin dashboard or privileged usage report is required or permitted.

## Creation policy

- One fresh project, one generation, no prior chat, imported assets, templates,
  custom skills or repair prompts. Native platform defaults remain available.
- Use the run's explicitly authorized model; keep other settings at defaults.
  Record the visible label/source. Hidden backend identity, effort and child-model
  details stay unknown. A requested but unavailable model is a preflight blocker;
  do not silently substitute a model.
- Send exactly `instruction.md` (including its trailing newline when the UI
  preserves it), not this protocol, rubric or defect cases. Do not translate or
  augment it. Record the Send action and the accepted-message receipt separately.
- Answer only actual clarification questions, using the task defaults below.
  A required build confirmation is allowed; unsolicited hints, extensions,
  retries and requests to fix a delivered game are not. Log each question,
  answer, reason and any human intervention.
- At most 60 minutes from accepted prompt to first observed final playable
  delivery. Require a completion signal, no active generation/Stop state and an
  accessible final artifact. Record the last still-working observation and first
  final observation; sampled delivery time is not exact model compute time.
- Capture visible progress scoped to the task at least every 30 seconds when the
  connection permits, plus model selection, acceptance, questions, errors and
  delivery. Record actual timestamps and gaps; never backfill missing frames.
- Use only the owner's confirmed browser profile and authorized account.
  No purchases, account-setting changes, public-game publishing, reverse
  engineering, private APIs or admin access. Never switch profiles silently.

## Evaluation boundary and budget

Use only the final game-only surface, this task and the rubric, with ordinary
visible mouse/keyboard actions. DOM may target visible controls; do not inspect
source or hidden game state, invoke game functions, inject inputs through game
internals, or change the clock, RNG, storage or artifact. An unfamiliar control
must be learned from the game, not creator chat. A supplied debug command or
god-mode shortcut is not proof of combat or progression; the evaluator plays
through ordinary controls only.

Use desktop 1280×800 at 100% browser zoom for scored gameplay. Inspect layout at
390×844 separately; mobile controls/playability are not required. Record actual
viewport, device scale, browser, build/version and access requirements. If the
required viewport or ordinary controls cannot be exercised with the available
tool, disclose that limitation rather than changing the game.

Evaluate for at most 30 minutes and six player sessions (initial session plus
at most five restarts). A restart means starting a new run via ordinary game
UI; page reloads also consume a session. Descending to floor 2 via the in-game
exit does not consume a session. Pause the clock only for a documented
evaluator/transport outage, never for difficult encounters. If the budget is
insufficient, record the unobserved criteria as `not_tested`, score zero.
An observed defect is `failed`, also zero; do not merge these reasons.
Do not replace the artifact with a regenerated version.

Capture ordered actions and before/action/after evidence. Because the game is
turn-based, every scored player turn needs one screenshot immediately before the
input and one immediately after the enemy turn settles, plus an action-trace
entry naming the key or clicked control, the prior state (player cell, enemy
positions, HP, floor, turn counter) and the observed post-turn state. Press and
release each key once; do not hold keys, because auto-repeat can trigger several
turns from one press. Record when a criterion was not observable. Use a
credential-free isolated browser for maintainer replay when the URL allows it; a
shared URL is not byte-frozen content.

Evaluation should not receive creation chat, model labels or billing. If the
same agent/operator creates and tests, record `creation_context_hidden: false`
and the affiliation. Separate files or tabs are not independent/blind review.

## Scoring and costs

Core = 60, observable experience/visuals = 10, delivery time = 30. All criterion
ratings use 0–10; core ratings are binary 0/10. The four experience criteria allow
partial credit with 0/5/10 anchors below; intermediate values (at most one decimal)
need an explicit observation-based reason. Anchor judgement and precision are
maintainer-review gates, not automated semantic checks. Do not drop or
renormalize missing criteria. This pilot scale is not the historical website's
40/20/20/20 scale. Equal weights do not make different game difficulties comparable.

Verdict reasons stay separate: `failed` means a defect was observed;
`not_tested` means the check was not reached within the budget or was not
observable. Both score zero, but record which applies and why.
Infrastructure errors (evaluator, browser or transport failures) are not game
verdicts and are not scored.

The numeric total is `sum(weight × score / 10)`. Time rating is
`round(10 × clamp((3600 − elapsed_seconds) / 3300, 0, 1), 6)`: at most 5 minutes
earns 10, 32.5 minutes earns 5, 60 minutes earns 0. Use accepted prompt to first
observed final delivery, never an intermediate preview or an optimistic midpoint.
The gameplay gates listed below must all pass for any time credit.
Setup, evaluator time and packaging time are separate.

Build failure earns zero. A generation timeout also earns zero: the prompt was
accepted but no final game arrived within 60 minutes under functioning capture.
Record the accepted receipt, elapsed budget and terminal observation. With no
final artifact, criteria are `not_tested` (zero), not fabricated gameplay defects.
A capture/evaluator outage is `infrastructure_error`, never a generation timeout.
Authentication and infrastructure errors have null totals; retain their counts
and exclude them explicitly from valid-measurement denominators. Do not silently
drop any attempt, including timeout, when selecting a comparison.

Record costs but do not score them: user-facing task charges/credits, documented
public-price valuations and any user-visible model usage are separate bases.
Use unknown, not zero, when unavailable; no private backend-cost supplement in
this external-contributor pilot. Public currency conversions need rate, date
and source. Keep creator, operator and evaluator accounting separate.

## Tactical roguelike defaults and checks

Clarification defaults: original pixel-art top-down 2D dungeon grid, arrow keys
or WASD for one-cell orthogonal movement, bump-to-attack or documented melee
attack key, enemy turns executing right after each valid player action, at least
one active tactical option (wait/defend, cooldown skill, ranged attack or healing
pickup), at least two distinct dungeon floors linked by visible stairs or a
portal, visible HP/floor/turn HUD, local single-player state and the platform's
default stack. Do not volunteer these defaults unless the creator asks;
requirements already in the prompt cannot be negotiated away.

Time-credit gates: `ready`, `grid-movement`, `enemy-turn`, `combat-attack`.

Before the first action on floor 1, record the initial state: player cell,
visible enemy cells and HP values, exit cell (if visible), player HP, floor
number and turn counter. Plan sessions so that one run verifies movement, wall
blocking, turn counter, combat, enemy damage, enemy defeat, tactical ability and
floor progression, while another session intentionally lets enemies reduce player
HP to zero to verify `loss-restart`.

Cells are counted against fixed dungeon floor and wall tiles, not screen pixels.
"One cell" means the entity's grid coordinate changes by one orthogonal tile per
valid turn.

## Criterion checks

Each criterion below lists the **Actions** to take, what a **Pass** looks like on
screen, and a concrete **Fault example** that must be scored `failed`.

### ready

- **Actions:** Load the final game URL at 1280×800. Use only visible UI (such as
  a Start or Enter Dungeon button) to enter floor 1. Press one movement key
  toward an open floor cell once.
- **Pass:** A grid dungeon floor is visible with a distinguishable player, walls,
  at least one enemy, and visible HP, floor and turn indicators, and the player
  responds to the key press. A title screen or non-interactive demo is
  insufficient.
- **Fault example:** The page stays blank, freezes on a title screen with no
  working start button, or draws a map where no input moves the player.

### grid-movement

- **Actions:** Press each of Up, Down, Left and Right once toward an open floor
  cell (or WASD equivalents, recording which set worked). Then stand next to a
  wall tile and press once toward the wall.
- **Pass:** Each open-floor press moves the player exactly one grid cell in the
  pressed direction and stops. Pressing toward a wall keeps the player on the
  same cell.
- **Fault example:** One press moves the player continuously or across multiple
  cells; or pressing into a wall moves the player onto or through the wall tile.

### enemy-turn

- **Actions:** Record enemy grid positions before taking two consecutive valid
  player actions (open-floor moves or a wait action). Observe enemy positions
  and actions after each player turn settles.
- **Pass:** At least one enemy visibly moves on the grid or performs a visible
  attack/telegraphed action after the player acts, and enemies do not move
  continuously in real time while the player is idle for 3 seconds.
- **Fault example:** Enemies never move or act after multiple player turns; or
  enemies run in real time independent of player turns while the player is idle.

### combat-attack

- **Actions:** Move adjacent to (or within documented attack range of) an enemy.
  Record the enemy's visible HP or presence, then bump into the enemy or press
  the documented attack control.
- **Pass:** The attack visibly affects the targeted enemy: its HP bar/number
  decreases, damage feedback appears, or a one-hit enemy is defeated on that
  turn.
- **Fault example:** Pressing into an adjacent enemy does nothing, moves the
  player onto the enemy tile without combat, or never reduces enemy HP across
  repeated attacks.

### enemy-damage

- **Actions:** Stand adjacent to an active enemy (or inside its telegraphed
  attack cell) and take turns until the enemy attacks during an enemy turn.
  Record player HP before and after the enemy turn.
- **Pass:** Player HP visibly decreases on an enemy attack (for example from
  20/20 to 17/20), accompanied by an enemy turn rather than an idle timer.
- **Fault example:** An adjacent enemy stands still indefinitely, or attacks
  with an animation while player HP never decreases.

### enemy-defeat

- **Actions:** Continue attacking a damaged enemy until its HP reaches zero.
  After it disappears, press once to move the player into the cell the enemy
  previously occupied (when safe/reachable).
- **Pass:** The defeated enemy is removed from the grid (no longer blocks or
  attacks), and the player can step into its former cell.
- **Fault example:** An enemy drops to 0 HP (or negative HP) but remains on the
  tile blocking movement or continuing to attack.

### tactical-ability

- **Actions:** Trigger one documented tactical action or item pickup provided by
  the game (such as Wait/Defend, a cooldown skill/spell, a ranged attack, or
  stepping onto a healing potion/buff tile). Record HUD and grid state before
  and after use.
- **Pass:** The tactical action or pickup produces an observable mechanical
  change: cooldown starts/ticks, shield/defense state activates, ranged damage
  hits a non-adjacent enemy, or player HP/stats increase and the pickup is
  consumed.
- **Fault example:** No secondary tactical action or pickup exists; or pressing
  the listed skill key produces no mechanical effect on cooldown, HP, shield or
  enemies.

### turn-counter

- **Actions:** Record the displayed turn counter. Make one valid open-floor
  move, one attack or wait turn, one blocked press into a wall, and wait 3
  seconds idle. Record the counter after each step.
- **Pass:** A visible turn counter exists. It increments by 1 on each valid
  action, does not change on the blocked wall press, and does not tick while
  idle.
- **Fault example:** No turn counter is shown; or bumping into a wall increments
  the turn counter and gives enemies free attacks; or the counter ticks on a
  wall-clock timer while idle.

### floor-progression

- **Actions:** Locate the visible exit stairs/portal on floor 1 (defeating any
  required floor enemies if locked), move onto or activate the exit, record the
  new floor number and dungeon layout, and press one movement key toward open
  floor.
- **Pass:** Floor indicator advances (for example Floor 1 → Floor 2), the new
  floor has a different wall/room/enemy layout from floor 1, and the player
  responds to movement input on floor 2.
- **Fault example:** There is no exit; or stepping onto the exit reloads the
  exact same floor 1 layout without advancing; or floor 2 freezes input.

### loss-restart

- **Actions:** In a dedicated session (or after reaching floor 2), take enemy
  hits until player HP reaches 0. Capture the defeat/game-over state, then use
  the visible restart control and press one movement key.
- **Pass:** Reaching 0 HP triggers an explicit visible defeat/game-over state
  that halts further normal moves on the dead run. Using restart clears the
  overlay, restores floor 1, full starting HP and initial turn counter, and
  subsequent movement input works normally.
- **Fault example:** Player HP goes to 0 or negative while the player keeps
  walking; or restart dismisses the game-over banner while leaving player HP at
  0, turn counter non-zero, or the player stuck on floor 2.

### readability

- **Actions:** Review screenshots from all checks at 1280×800, including combat,
  a floor transition and the defeat state.
- **Pass (10):** Player, enemies, walls, floor, exit, pickups/effects, HP values
  and floor/turn HUD are clearly distinguishable throughout play and end states.
  **5:** most elements are readable but one non-blocking ambiguity remains.
  **0:** essential board elements or HP/floor readouts cannot be told apart.
- **Fault example:** Enemies and walls or empty floor use nearly identical
  colors/tiles, or enemy HP cannot be read before/after combat.

### guidance

- **Actions:** Before playing, record all visible control instructions. Compare
  them against the keys and buttons that actually worked for movement, attack,
  tactical action and restart.
- **Pass (10):** Visible instructions accurately cover movement, combat,
  tactical action and restart, matching observed behavior. **5:** partial
  instructions are present or one control is unclear. **0:** essential controls
  cannot be discovered or instructions contradict actual controls.
- **Fault example:** Instructions claim "Press F to cast fireball" while F does
  nothing and another undocumented key triggers the skill.

### feedback

- **Actions:** Compare before/after screenshots across movement, player attacks,
  enemy attacks, tactical ability use and floor/defeat transitions.
- **Pass (10):** Moves, hits/damage, enemy turns and floor/defeat transitions
  each produce clear, distinct visual feedback (combat log, damage numbers,
  flash, HP bar update or transition banner) consistent with HUD values.
  **5:** some events have clear feedback while others are weak or unobserved.
  **0:** no meaningful feedback observed. Do not claim sound quality without
  captured audio.
- **Fault example:** Combat occurs silently with no HP change indication, flash
  or log until an entity abruptly vanishes.

### presentation

- **Actions:** Capture active gameplay and the defeat state at 1280×800.
  Separately resize to 390×844 and capture the dungeon board alongside the
  HP/floor/turn HUD. Do not score touch or mobile playability.
- **Pass (10):** Coherent original pixel-art dungeon aesthetic across gameplay
  and overlays; the primary grid, HP/floor/turn HUD and controls remain visible
  and unobstructed at both 1280×800 and 390×844. **5:** style or one viewport is
  supported, but not all. **0:** broken layout or blocked essential UI.
- **Fault example:** At 390×844 the HUD overlaps the grid or clips off the
  player HP and floor readout.

### delivery-time

- **Actions:** Do not play for this criterion. Recompute elapsed seconds from the
  creation log: accepted prompt to first observed final playable delivery.
- **Pass:** The rating follows the time formula above and is non-zero only when
  all four time-credit gates (`ready`, `grid-movement`, `enemy-turn`,
  `combat-attack`) passed.
- **Fault example:** Not applicable; computed from creation timestamps. If any
  time-credit gate fails or is `not_tested`, the time rating must be zero.

False-pass traps include real-time enemies that ignore turn structure, wall
bumps that waste turns and trigger enemy hits, dead enemies stuck at 0 HP on the
board, cosmetic ability keys with no state change, exits that reload floor 1
unchanged, and restart buttons that only hide the defeat overlay without
resetting HP, floor or turn count.

## Evidence package and review

Use `public-submission/0.2`, with separate `creation.jsonl` and `evaluation.jsonl`.
Preserve the exact prompt, all attempts/interventions, accepted/final times,
model label/source, final game URL/build/access, criterion observation IDs and
their reviewed before/after screenshot references. Include cost basis,
affiliation, redactions, capture gaps, sampling interval and
evaluation/blinding limitations. Unknown internal tool/model trajectories stay
unknown; visible progress is not a complete backend trace. The artifact ID must
be constant throughout evaluation.

Only reviewed, licensed data scoped to the task may enter a public PR. Raw captures,
credentials, personal profile paths, account pages and unrelated chats stay local.
No public-game publishing or evidence upload is authorized by a successful run.
Follow [submission instructions](../../docs/submissions.md) and the existing
size/hash/public-URL rules; no executable game code in evidence packages.

Hypothetical examples are listed in `review-cases.json`; no live fixtures, pilot
runs or calibrated gameplay judges exist yet for this method. Free tests verify
method identity, frozen-byte integrity and export-schema arithmetic only. Before
acceptance a maintainer must review the browser-only feasibility of every core
check. A later real pilot must expose missed or ambiguous checks; revise the
method under a new version before rerunning, never tune the original score
afterward.

## Measurement contract

All ten core criteria must pass for `core_success`; passing only the time-credit
gates is insufficient. Report this binary outcome beside, not instead of, the
weighted score. A build failure or generation timeout counts as unsuccessful for
both delivery and core success. Evaluator errors are invalid measurements, never
game failures. This remains a proposed method, not permission for a live run.

Record `result.configuration`: evaluator harness version, effort, public evaluator
instructions file/hash, tool names/versions, access mode, browser/version, scored
viewport and clock. The evaluator model is in `result.model`. Unknown versions
remain null, not guessed. Do not publish private provider/system prompts; the
instructions file is the protocol-specific public evaluation instruction you control.
Human review may have no instruction file or agent tooling; state that route.

Allowed access modes are `screenshot_only` and `visible_ui`; record the actual
route. Source, hidden state and state injection are not permitted. The clock is
real time; the scored viewport is 1280x800. Capture mobile layout separately.
Evaluation budget remains 1800 seconds / six sessions. Those limits are reviewed
from the action trail; metadata validation is not automatic budget enforcement.

Use the [measurement guide](../../docs/measurement.md) to summarize an explicit
set with its expected attempt count. Configuration gaps, invalid measurements,
non-blind review and synthetic data must remain visible. Summary arithmetic does
not certify evidence or calibrate the judge.
