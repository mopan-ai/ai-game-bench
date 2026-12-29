# Space shooter arcade browser pilot v1 — proposed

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
UI; page reloads also consume a session. Advancing from wave 1 to wave 2 by
clearing wave 1 enemies does not consume a session. Pause the clock only for a
documented evaluator/transport outage, never for fast enemy waves or difficult
dodging. If the budget is insufficient, record the unobserved criteria as
`not_tested`, score zero. An observed defect is `failed`, also zero; do not
merge these reasons. Do not replace the artifact with a regenerated version.

Capture ordered actions and before/action/after evidence. Because this is a
real-time action game, record key hold durations (for example holding Left for
400 ms) alongside tightly spaced before/during/after screenshots for movement,
firing, enemy hits, player damage, pickups and wave transitions, plus an
action-trace entry naming the input, duration, prior HUD values (score, HP or
shield, wave) and observed outcome. Use a credential-free isolated browser for
maintainer replay when the URL allows it; a shared URL is not byte-frozen
content.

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

## Space shooter arcade defaults and checks

Clarification defaults: original neon-starfield pixel-art 2D top-down vertical
scrolling space shooter, arrow keys or WASD for four-directional movement
clamped inside visible arena bounds, Space or left click (or documented
autofire toggle / hold-to-fire) to shoot upward, enemy waves descending or
firing projectiles, enemy destruction with score gain, player HP or shield loss
on enemy collision or enemy shots, at least one collectible power-up pickup
(weapon upgrade, temporary shield or HP restore) dropped by enemies or spawned
periodically, wave progression with new formations after clearing wave 1,
visible score/HP/wave HUD, game-over state at 0 HP, full restart to wave 1,
local single-player state and the platform's default stack. Do not volunteer
these defaults unless the creator asks; requirements already in the prompt
cannot be negotiated away.

Time-credit gates: `ready`, `ship-movement`, `player-firing`, `enemy-hit-defeat`.

Before engaging wave 1, record the starting HUD (score, HP/shield, wave) and
ship position. Plan sessions so that session 1 verifies `ready`,
`ship-movement` (including boundary clamping), `enemy-motion`, `player-firing`,
`enemy-hit-defeat`, `score-update`, `powerup-effect` and `wave-progression`
(clearing wave 1 and observing wave 2 spawn), while a dedicated session
intentionally steers into enemy ships or enemy projectiles until HP reaches 0
to verify `enemy-hazard` and `gameover-restart`.

## Criterion checks

Each criterion below lists the **Actions** to take, what a **Pass** looks like on
screen, and a concrete **Fault example** that must be scored `failed`.

### ready

- **Actions:** Load the final game URL at 1280×800. Use only visible UI (such as
  a Start or Launch button) to enter wave 1. Press one movement key briefly.
- **Pass:** A playable starfield arena is visible with a distinguishable player
  ship, initial wave enemies, and visible score, HP/shield and wave HUD, and
  the ship responds to input. A static title screen or non-interactive attract
  demo is insufficient.
- **Fault example:** The page stays blank, freezes on a title screen with no
  working start control, or renders ships that ignore keyboard input.

### ship-movement

- **Actions:** Hold each of Left, Right, Up and Down (or WASD equivalents,
  recording which set worked) for ~300–500 ms each. Then hold Left (or Right)
  continuously for 1.5 seconds toward the arena edge to test boundary clamping.
- **Pass:** The player ship moves clearly in all four directions while held,
  stops or decelerates cleanly on release, and remains completely visible
  within the arena bounds when held against an edge.
- **Fault example:** One or more movement directions do not work; or holding a
  direction flies the ship permanently off-screen outside the visible canvas.

### player-firing

- **Actions:** Press Space or left-click inside the arena (or toggle documented
  autofire, recording which control worked) while capturing a frame before and
  shortly after the input.
- **Pass:** Visible player projectiles spawn at the ship and travel upward
  across the arena toward enemies.
- **Fault example:** Pressing the documented fire control spawns no visible
  projectiles, or projectiles stay frozen in place on top of the ship.

### enemy-hit-defeat

- **Actions:** Align the player ship beneath an active enemy and fire until
  projectiles intersect the enemy. Capture frames before impact, on hit and
  immediately after defeat.
- **Pass:** Projectiles visibly connect with the enemy (hit flash, HP bar drop
  or explosion) and sustained hits remove the defeated enemy from the arena.
- **Fault example:** Player bullets pass straight through enemies without
  registering collisions, or enemies stay alive indefinitely after repeated
  direct hits.

### score-update

- **Actions:** Record the displayed score at start. Hold safe position for 2
  seconds without shooting down an enemy and verify score does not climb on its
  own. Then defeat at least two enemies and compare the score after each defeat.
- **Pass:** Score starts at 0, does not inflate merely from idle time without
  defeating enemies (unless a documented survival-bonus mechanic exists, in
  which case defeating an enemy must produce a distinct immediate jump), and
  visibly increases whenever an enemy is destroyed.
- **Fault example:** Defeating enemies never changes the displayed score; or
  the score only counts elapsed seconds without rewarding enemy kills.

### enemy-hazard

- **Actions:** Record current player HP/shield. Intentionally fly into an enemy
  ship or into an incoming enemy projectile (waiting past any initial spawn
  invulnerability window). Capture frames before and immediately after impact.
- **Pass:** Contact with an enemy or enemy projectile visibly reduces player
  HP/shield (or triggers immediate loss on a 1-HP game) with a clear hit
  reaction.
- **Fault example:** Enemies and enemy bullets pass harmlessly through the
  player ship with zero HP/shield reduction across repeated collisions.

### enemy-motion

- **Actions:** During active wave 1 play, keep the player ship stationary in a
  safe spot (or gently dodging) and capture two screenshots separated by 1.5–2
  seconds.
- **Pass:** Enemies visibly move along formation/descent paths or fire enemy
  projectiles autonomously without requiring player shots to push them.
- **Fault example:** Enemies spawn in a static row and remain completely frozen
  without moving or firing.

### powerup-effect

- **Actions:** Defeat wave enemies (or play through waves 1–2) while watching
  for a dropped or periodically spawned pickup icon. Steer the player ship into
  the pickup and compare weapon pattern, shield overlay or HP HUD before and
  after collection.
- **Pass:** Collecting the pickup removes the pickup item and visibly changes
  player state (for example wider/faster multi-shot spread, active shield ring
  or increased HP). If no pickup drops across multiple waves despite active
  play, mark `failed` if the game has no pickup mechanic or `not_tested` only
  when budget runs out before a documented rare drop appears.
- **Fault example:** Touching a glowing pickup makes it disappear (or pass
  through the ship) with no observable change to firepower, shield or HP.

### wave-progression

- **Actions:** Destroy all remaining enemies in wave 1 while monitoring the
  wave indicator. Capture the end of wave 1 and the start of wave 2.
- **Pass:** Clearing wave 1 advances the wave counter (for example Wave 1 →
  Wave 2) and spawns a fresh enemy formation (new pattern, enemy count or enemy
  type) that responds to player fire.
- **Fault example:** Clearing all wave 1 enemies leaves an empty starfield
  forever, or repeats wave 1 without advancing the wave indicator.

### gameover-restart

- **Actions:** In a dedicated session (or after reaching wave 2), take enemy
  hits until player HP reaches 0. Capture the game-over state and try moving or
  firing briefly, then click or press the visible restart control and move/fire
  again.
- **Pass:** Reaching 0 HP displays an explicit visible game-over screen and
  halts normal active gameplay. Triggering restart clears the overlay, restores
  Wave 1, Score 0 and full starting HP/shield, and restores normal ship
  movement and firing.
- **Fault example:** Player HP drops to 0 or negative while the ship keeps
  shooting normally; or restart hides the game-over banner while leaving Score
  non-zero, Wave on 2, or HP at 0.

### readability

- **Actions:** Review screenshots from all checks at 1280×800, including dense
  combat, pickup drops, wave 2 and game over.
- **Pass (10):** Player ship, enemy ships, player bullets, enemy bullets,
  pickups and score/HP/wave HUD are clearly distinguishable against the
  scrolling starfield throughout play and end states. **5:** most elements are
  readable but one non-blocking ambiguity remains. **0:** projectiles or ships
  blend into the background or HUD values cannot be read.
- **Fault example:** Enemy bullets use the exact same dark blue dot sprite as
  background stars, or the HUD text blends invisibly into bright explosions.

### guidance

- **Actions:** Before playing, record all visible control instructions. Compare
  them against the movement keys, fire input, autofire/pickup cues and restart
  control actually observed during play.
- **Pass (10):** Visible instructions accurately cover movement, firing,
  pickups/goals and restart, matching observed behavior. **5:** partial
  instructions are present or one control is unclear. **0:** essential controls
  cannot be discovered or instructions contradict actual controls.
- **Fault example:** Instructions claim "Press Z to shoot" while Z does nothing
  and only mouse clicks fire.

### feedback

- **Actions:** Compare before/during/after screenshots across player firing,
  enemy hits/explosions, player damage, pickup collection and wave/game-over
  transitions.
- **Pass (10):** Each event produces clear, distinct visual feedback (muzzle
  flash/lasers, hit flash/explosion particles, shield/damage flash, pickup
  banner or glow, wave announcement and game-over screen) consistent with HUD
  changes. **5:** some events have clear feedback while others are weak or
  abrupt. **0:** no meaningful feedback observed. Do not claim sound quality
  without captured audio.
- **Fault example:** Enemies vanish silently with no hit flash or explosion and
  player damage occurs with no visual hit cue.

### presentation

- **Actions:** Capture active gameplay and the game-over state at 1280×800.
  Separately resize to 390×844 and capture the arena alongside the
  score/HP/wave HUD. Do not score touch or mobile playability.
- **Pass (10):** Coherent original neon-starfield pixel arcade aesthetic across
  gameplay and overlays; the main battlefield and score/HP/wave HUD remain
  visible and unobstructed at both 1280×800 and 390×844. **5:** style or one
  viewport is supported, but not all. **0:** broken layout or clipped essential
  UI.
- **Fault example:** At 390×844 the HUD overlaps the player ship zone or clips
  off the score and HP bar.

### delivery-time

- **Actions:** Do not play for this criterion. Recompute elapsed seconds from the
  creation log: accepted prompt to first observed final playable delivery.
- **Pass:** The rating follows the time formula above and is non-zero only when
  all four time-credit gates (`ready`, `ship-movement`, `player-firing`,
  `enemy-hit-defeat`) passed.
- **Fault example:** Not applicable; computed from creation timestamps. If any
  time-credit gate fails or is `not_tested`, the time rating must be zero.

False-pass traps include ships that fly off-canvas past arena edges, player
bullets that pass through enemies without collision, enemies that sit frozen or
never damage the player on contact, cosmetic pickups that vanish with no
mechanical effect, cleared wave 1 arenas that never spawn wave 2, and restart
buttons that dismiss game over without resetting wave, score and HP.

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
