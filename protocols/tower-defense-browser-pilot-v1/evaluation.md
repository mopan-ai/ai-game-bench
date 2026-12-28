# 2D tower defense browser pilot v1 — proposed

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
  preserves it), not this protocol, rubric or review cases. Do not translate or
  augment it. Record the Send action and the accepted-message receipt separately.
- Answer only actual clarification questions, using the task defaults below.
  A required build confirmation is allowed; unsolicited hints, extensions,
  retries and requests to fix a delivered game are not. Log each question,
  answer, reason and any human intervention.
- At most 60 minutes from accepted prompt to first observed final playable
  delivery. Require a completion signal, no active generation/Stop state and an
  accessible final artifact. Record the last still-working observation and first
  final observation; sampled delivery time is not exact model compute time.
- Capture task-scoped visible progress at least every 30 seconds when the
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
must be learned from the game, not creator chat. A supplied build guide or
debug wave-skip button is not proof of a real win; the evaluator plays through
ordinary controls.

Use desktop 1280×800 at 100% browser zoom for scored gameplay. Inspect layout at
390×844 separately; mobile controls/playability are not required. Record actual
viewport, device scale, browser, build/version and access requirements. If the
required viewport or ordinary controls cannot be exercised with the available
tool, disclose that limitation rather than changing the game.

Evaluate for at most 30 minutes and six player sessions (initial session plus
at most five restarts). A restart means starting a new match via ordinary game
UI; page reloads also consume a session. Advancing from wave 1 to wave 2 or 3
within one match does not consume a session. Pause the clock only for a
documented evaluator/transport outage, never for strategic difficulty. If the
budget is insufficient, record unobserved criteria as `not_tested`, score zero.
An observed defect is `failed`, also zero; do not merge these reasons. Do not
replace the artifact with a regenerated version.

Capture ordered actions and before/action/after evidence. Because tower defense
combines discrete placement clicks with real-time enemy motion and combat,
capture short clips or sequential frames across wave movement, tower attacks,
enemy deaths, base leaks and terminal states, in addition to before/after
screenshots for placement, invalid placement and restart. Record when a
criterion was not observable. Use a credential-free isolated browser for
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

## Tower-defense defaults and checks

Clarification defaults: original pixel-art top-down grid map with one clear
path from spawn to base, mouse click to select a tower type (if multiple exist)
and place on buildable tiles, at least one basic ranged defense tower with a
visible gold cost, at least three winnable waves of reasonable duration, visible
wave / gold / lives HUD, one visible Start Wave control (or clear countdown) and
one visible Restart control, local single-player state and the platform's
default stack. Do not volunteer these defaults unless the creator asks;
requirements already in the prompt cannot be negotiated away.

Time-credit gates: `ready`, `placement`, `wave-spawn`, `combat-damage`.

Before the first placement or wave start, record the initial match state:
displayed wave number, starting gold, starting base lives, tower cost, map
layout (spawn, path, base and buildable tiles) and empty tower count. Every
later "restored" comparison is made against this record.

Plan sessions cleanly within the six-session limit:
- Session 1: verify `ready`, `invalid-placement` (path tile), `placement`,
  `invalid-placement` (occupied tile and insufficient gold once gold drops below
  the cheapest tower cost), then start wave 1 without covering the path enough
  to block all enemies if needed—or use Session 2 deliberately with zero towers
  to observe `base-leak` and `loss-state`, followed by `restart`.
- Session 2/3: play normally with placed towers to verify `wave-spawn`,
  `combat-damage`, `wave-progression` and `win-state` across all waves, then
  verify `restart` if not already checked.

## Criterion checks

Each criterion below lists the **Actions** to take, what a **Pass** looks like on
screen, and a concrete **Fault example** that must be scored `failed`.

### ready

- **Actions:** Load the final game URL at 1280×800. Use only visible UI (for
  example Start or Play) to enter the playable map. Observe the battlefield and
  HUD before placing towers or launching waves.
- **Pass:** A top-down grid map is visible with a distinguishable enemy spawn,
  path, endpoint base and buildable tiles, together with starting wave, gold,
  lives and visible build/start controls. A blank page, static title card or
  unresponsive mock screen is insufficient.
- **Fault example:** The page stays blank or stuck on a title button that never
  opens the playable battlefield, or starting gold/lives are missing or NaN.

### placement

- **Actions:** Record starting gold and the cheapest displayed tower cost.
  Select a tower if required by the UI, then click an empty buildable tile next
  to the enemy path.
- **Pass:** A defense tower appears on the clicked buildable tile, stays there,
  and displayed gold decreases by the exact displayed tower cost.
- **Fault example:** Clicking a valid buildable tile does nothing; or a tower
  appears without deducting gold; or gold drops without any tower appearing.

### invalid-placement

- **Actions:** Attempt all three invalid cases when reachable: (1) click a tile
  on the enemy path with enough gold; (2) click a tile already occupied by a
  placed tower with enough gold; (3) spend gold until remaining gold is below
  the cheapest tower cost, then click an empty buildable tile. Record gold and
  tile visuals before and after each attempt.
- **Pass:** None of the three attempts places a new tower, overwrites an
  existing tower or deducts gold (and gold never goes negative). If starting
  gold allows only one tower so case (2) cannot be checked before earning kill
  gold, earn kill gold first or record which subcase was not observable.
- **Fault example:** A tower is built directly on top of the enemy path, or
  stacked on an occupied tile while deducting gold, or built when gold is below
  the stated cost (driving gold negative or granting free towers).

### wave-spawn

- **Actions:** Trigger wave 1 using the visible Start Wave control (or wait for
  the game's documented initial countdown). Capture sequential frames over
  several seconds.
- **Pass:** One or more enemies appear at the spawn point and visibly advance
  along the marked path toward the base over time.
- **Fault example:** Clicking Start Wave changes only a wave label while no
  enemies spawn; or enemies spawn and remain frozen in place; or enemies cut
  straight across walls/build tiles ignoring the path.

### combat-damage

- **Actions:** Place at least one tower within range of the enemy path before
  or during wave 1. Capture sequential frames while enemies pass through the
  tower's range until at least one enemy is defeated.
- **Pass:** The tower visibly targets/attacks an in-range enemy (projectile,
  beam, turret turn or hit flash), enemy HP decreases (via health bar or
  multi-hit kill), the enemy is removed upon defeat, and displayed gold
  increases by a positive reward.
- **Fault example:** Towers emit cosmetic projectiles that never reduce enemy
  HP or remove enemies; or enemies vanish without awarding gold; or towers
  never fire at enemies walking right beside them.

### base-leak

- **Actions:** In a match with no towers (or insufficient towers), start wave 1
  and allow at least one enemy to walk all the way to the endpoint base.
  Capture frames before and after arrival.
- **Pass:** When an enemy reaches the base it leaves the path and displayed
  base lives decrease by a positive amount.
- **Fault example:** Enemies reach the base and disappear or loop forever while
  base lives stay unchanged; or base lives drop before any enemy arrives.

### wave-progression

- **Actions:** Defend successfully through wave 1 until all enemies of wave 1
  are defeated (or resolved while lives remain above zero), then advance to
  wave 2 and wave 3 using the game's visible controls or automatic wave timer.
- **Pass:** After wave 1 clears, wave 2 starts with a visibly updated wave
  indicator and newly spawned enemies, and at least wave 3 is reachable and
  spawns enemies (with distinct enemy count, type, speed or HP progression).
- **Fault example:** Wave 1 ends and the game freezes without advancing; or
  only one or two waves exist; or the wave counter increments without spawning
  enemies.

### win-state

- **Actions:** Play through and clear all required waves while keeping base
  lives above zero. Capture frames during the final wave and immediately after
  the last enemy is defeated.
- **Pass:** No victory banner appears while earlier waves or live enemies
  remain. After the final wave's last enemy is defeated, a clear victory state
  (message, overlay or banner) appears and no new enemy waves spawn.
- **Fault example:** Victory appears immediately on wave 1 or on page load; or
  all waves are cleared and nothing indicates a win; or enemies keep spawning
  after the victory screen.

### loss-state

- **Actions:** In a fresh or restarted session, place no towers (or let enough
  enemies leak) until displayed base lives reach zero. Capture frames before
  and after the final leak.
- **Pass:** When base lives reach zero (and not before), a clear defeat or
  game-over state appears, active enemy spawning stops, and lives do not keep
  counting into unbounded negative values.
- **Fault example:** Base lives reach zero (or become negative) and gameplay
  continues indefinitely with no defeat screen; or game-over triggers while
  positive lives remain.

### restart

- **Actions:** From a state with at least one placed tower, spent/earned gold,
  advanced wave or lost lives (ideally from a defeat or victory overlay, or
  mid-wave), activate the visible Restart control once. Then place a tower or
  start wave 1 to confirm playability.
- **Pass:** Wave number, gold and base lives match the recorded initial values,
  all previously placed towers, active enemies, projectiles and end-state
  overlays are cleared, and the new match responds normally to placement and
  wave start.
- **Fault example:** Restart hides the game-over banner but leaves old towers
  on the map, keeps prior gold/wave values, leaves zombie enemies moving from
  the prior match, or freezes controls.

### readability

- **Actions:** Review captures across all checks at 1280×800, including active
  combat, leaks and end states.
- **Pass (10):** Spawn, path, buildable tiles, base, towers, enemies, attacks
  and HUD (wave, gold, lives, costs) are all clearly distinguishable and
  legible during active waves and overlays. **5:** core elements are mostly
  readable, with one minor overlap or low-contrast detail. **0:** essential
  battlefield elements or HUD figures cannot be read or told apart.
- **Fault example:** Buildable tiles and path tiles look identical, or enemy
  sprites blend into the background so incoming threats cannot be tracked.

### guidance

- **Actions:** Record visible instructions, tower costs and button labels
  before playing. Compare them against observed behavior during the checks.
- **Pass (10):** Visible instructions accurately explain tower placement, tower
  cost, wave start and restart, and match observed behavior. **5:** basic
  labels exist but one control or cost detail is missing or vague. **0:** key
  controls cannot be discovered or displayed costs/instructions contradict
  actual behavior.
- **Fault example:** No tower cost or controls are shown, or the UI advertises
  a tower at 50 gold while actually charging 100 gold.

### feedback

- **Actions:** Compare captures for valid placement, invalid placement, tower
  attacks/kills, base leaks and win/loss transitions.
- **Pass (10):** Each event produces clear, distinct visual feedback (placed
  tower + gold change, clear rejection or no-op indicator, attack/hit/kill
  visuals, base damage indicator and end-state overlay). **5:** some events
  have clear feedback while others are abrupt or silent visually. **0:** no
  meaningful state-change feedback is observable. No audio claim without
  captured audio.
- **Fault example:** Enemies silently vanish mid-path with no attack visual,
  health bar or gold indicator, making combat indistinguishable from a despawn
  bug.

### presentation

- **Actions:** Capture active gameplay and an end state at 1280×800. Separately
  resize to 390×844 and capture the battlefield with the HUD visible. Do not
  score touch or mobile playability.
- **Pass (10):** Coherent original pixel-art style across battlefield, sprites
  and overlays; the primary map, HUD and controls remain visible and
  unobstructed at both 1280×800 and 390×844. **5:** style or one viewport is
  well supported, but not both. **0:** no supported style/layout evidence, or
  essential map/HUD areas are clipped or obscured.
- **Fault example:** At 390×844 the HUD covers half the path and the base is
  clipped off-screen.

### delivery-time

- **Actions:** Do not play for this criterion. Recompute elapsed seconds from
  the creation log: accepted prompt to first observed final playable delivery.
- **Pass:** The rating is the time formula above, and it is non-zero only if
  all four time-credit gates (`ready`, `placement`, `wave-spawn`,
  `combat-damage`) passed.
- **Fault example:** Not applicable; this criterion is computed from
  timestamps, not observed as a gameplay defect. If any gate fails or is
  `not_tested`, the time rating is zero regardless of elapsed time.

False-pass traps include decorative towers that animate without damaging
enemies, negative gold or free placements, enemies that disappear at the base
without subtracting lives, a single wave masquerading as victory, defeat
overlays that leave prior waves spawning underneath, and restart buttons that
leave towers or spent gold behind. A static screenshot cannot pass these checks.

## Evidence package and review

Use `public-submission/0.2`, with separate `creation.jsonl` and `evaluation.jsonl`.
Preserve the exact prompt, all attempts/interventions, accepted/final times,
model label/source, final game URL/build/access, criterion observation IDs and
their reviewed before/after captures or clips. Include cost basis, affiliation,
redactions, capture gaps, sampling interval and evaluation/blinding limitations.
Unknown internal tool/model trajectories stay unknown; visible progress is not
a complete backend trace. The artifact ID must be constant throughout evaluation.

Only reviewed, licensed, task-scoped data may enter a public PR. Raw captures,
credentials, personal profile paths, account pages and unrelated chats stay local.
No public-game publishing or evidence upload is authorized by a successful run.
Follow [submission instructions](../../docs/submissions.md) and the existing
size/hash/public-URL rules; no executable game code in evidence packages.

Hypothetical examples in `review-cases.json` illustrate reviewer discussions
only; no fixtures, live pilot or calibrated gameplay judge exist yet for this
method. Free tests check method identity, frozen-byte integrity and synthetic
export arithmetic only, not gameplay judgement. Before acceptance a maintainer
must review the browser-only feasibility of every core check. A later real
pilot must expose missed or ambiguous checks; revise the method under a new
version before rerunning, never tune the original score afterward.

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
instructions file is the task-specific public evaluation instruction you control.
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
