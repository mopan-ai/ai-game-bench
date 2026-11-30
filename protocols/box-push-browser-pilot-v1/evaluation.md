# Box-pushing puzzle browser pilot v1 — proposed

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
must be learned from the game, not creator chat. A supplied walkthrough or level
solution is not proof of a win; the evaluator solves levels by ordinary play.

Use desktop 1280×800 at 100% browser zoom for scored gameplay. Inspect layout at
390×844 separately; mobile controls/playability are not required. Record actual
viewport, device scale, browser, build/version and access requirements. If the
required viewport or ordinary controls cannot be exercised with the available
tool, disclose that limitation rather than changing the game.

Evaluate for at most 30 minutes and six player sessions (initial session plus
at most five restarts). A restart means starting a new round via ordinary game
UI; reloads also consume a session. For this task each use of the in-game
"restart level" control counts as a restart; undo and advancing to the next
level after a win do not. Pause the clock only for a documented
evaluator/transport outage, never for difficult puzzles. If the budget is
insufficient, record the unobserved criteria as `not_tested`, score zero.
An observed defect is `failed`, also zero; do not merge these reasons.
Do not replace the artifact with a regenerated version.

Capture ordered actions and before/action/after evidence. The game is
turn-based: every scored key press needs one screenshot immediately before and
one immediately after it, plus an action-trace entry naming the key, the
starting state and the observed result. Press and release each key once; do not
hold keys, because auto-repeat can produce several moves from one action. When a
check depends on a sequence (for example undo after a push), keep each step's
before/after pair in order. Record when a criterion was not observable. Use a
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

## Box-pushing defaults and checks

Clarification defaults: original pixel-art top-down grid, arrow keys or WASD to
move one cell per press, one visible undo control and one visible restart-level
control (button or documented key), at least three small hand-authored solvable
levels, one player, boxes that can only be pushed (never pulled), local
single-player state and the platform's default stack. Choose ordinary
beginner-solvable levels, not a debug/test mode. Do not volunteer these defaults
unless the creator asks; requirements already in the prompt cannot be negotiated away.

Time-credit gates: `ready`, `movement`, `push`, `level-win`.

Before the first key press, record the initial layout of level 1: player cell,
each box cell, each target cell and the displayed level and move counter. Every
later "restored" comparison is made against this record. Plan the sessions so
that one session covers movement, pushes, blocked pushes, the counter and undo;
one covers restart; and the remaining sessions solve level 1 and reach level 2.
If level 1 is solved before every check is done, continue the remaining checks
on level 2 and record that level as the starting state.

Cells are counted against fixed floor and wall tiles, not camera or screen
position. "Exactly one cell" means the sprite's grid cell changes by one in the
pressed direction and nothing else moves except a pushed box.

## Criterion checks

Each criterion below lists the **Actions** to take, what a **Pass** looks like on
screen, and a concrete **Fault example** that must be scored `failed`.

### ready

- **Actions:** Load the final game URL at 1280×800. Use only visible UI (for
  example a Start or Play button) to enter level 1. Press one arrow key toward an
  open floor cell once.
- **Pass:** A grid level is visible with a distinguishable player, at least one
  box, at least one target and walls, and the player moves in response to the
  key press. A title screen, splash screen or auto-playing demo alone is
  insufficient.
- **Fault example:** After load the page stays blank, or a level is drawn but no
  key press or visible control makes the player respond.

### movement

- **Actions:** From the recorded start, press each of Up, Down, Left and Right
  once toward an open floor cell (or the WASD equivalents if arrows do not
  work, recording which set was used). Then walk next to a wall and press once
  toward the wall.
- **Pass:** Each open-floor press moves the player exactly one cell in the
  pressed direction and then stops. The press toward the wall leaves the player
  in the same cell.
- **Fault example:** One press moves the player two cells or slides it until it
  hits something; or the press toward a wall puts the player inside or beyond
  the wall.

### push

- **Actions:** Stand next to a box whose far side is open floor or a target and
  press once toward the box. Repeat for a second direction (for example a
  horizontal push and a vertical push) when the layout allows.
- **Pass:** The box moves exactly one cell in the pressed direction, the player
  moves into the cell the box left, and nothing else changes position.
- **Fault example:** The box stays put while the player moves onto the box's
  cell and overlaps it; or one press slides the box several cells; or moving
  away from a box drags it (pulling).

### push-blocked

- **Actions:** Push a box until a wall is directly beyond it, then press once
  more toward it. When an observed level has two or more boxes and the boxes can
  be lined up by ordinary pushes, place two boxes in a row and press once into
  the pair. If no observed level allows a two-box line-up, record
  "box-against-box not observable" and judge the wall case alone.
- **Pass:** In each blocked case neither box moves and the player stays in the
  same cell.
- **Fault example:** Pushing into two boxes in a row moves both boxes at once;
  or a box against a wall is pushed into or through the wall; or the box stays
  but the player steps onto the box's cell.

### goal-state

- **Actions:** Before pushing, capture the targets with no box on them. Push one
  box onto a target cell. If the layout allows without making the level
  unsolvable, push it off again by one cell.
- **Pass:** Target cells carry a visible marking distinct from plain floor while
  empty. A box resting on a target looks clearly different from a box on plain
  floor (color, icon, glow or similar). If it was pushed off, the box returns to
  its normal look and the target marking is visible again.
- **Fault example:** Targets look identical to plain floor so they cannot be
  found; or a box placed on a target looks exactly the same as on plain floor.

### level-win

- **Actions:** Solve level 1 by ordinary play. When the level has two or more
  boxes, capture the state with all but one box on targets before the final
  push. Then make the final push that completes the level.
- **Pass:** With one box still off target there is no win indication. The push
  that places the last box on its target produces an explicit, visible win or
  level-complete state (message, overlay or banner) that was absent before.
- **Fault example:** All boxes rest on targets and nothing indicates the level is
  complete; or a win message appears while a box is still off its target; or the
  win is shown on load without any solving.

### move-counter

- **Actions:** Note the displayed move counter. Make one ordinary move, one push,
  one press into a wall and one blocked push, recording the counter after each.
- **Pass:** A visible counter exists. It increases by one for the ordinary move
  and by one for the push, and does not change for the wall press or the blocked
  push. It does not change while idle.
- **Fault example:** No move counter is displayed; or pressing into a wall still
  adds one; or the counter increases while no key is pressed.

### undo

- **Actions:** From a recorded state, push a box once, then use the game's
  visible undo control once. Then make one ordinary move (no push) and undo once
  more.
- **Pass:** After each undo the player, every box and the move counter match the
  state recorded just before the undone action. Undo does not alter any other
  box or the level.
- **Fault example:** There is no undo control; or undo moves the player back but
  leaves the pushed box where it was pushed to; or undo restores positions but
  not the move counter.

### restart

- **Actions:** On a level with its initial layout recorded, make at least three
  moves including at least one push, so that at least one box is off its
  starting cell and the counter is non-zero. Use the visible restart-level
  control once.
- **Pass:** The player, every box and the move counter match the recorded
  initial layout of that same level, any win state is cleared, and one further
  key press moves the player normally.
- **Fault example:** After restart a box remains at its pushed position; or the
  positions reset but the move counter keeps the old value; or restart loads a
  different level.

### level-progression

- **Actions:** After the level-1 win state, use the game's visible next-level
  control or wait for an automatic advance as the game indicates. Record the new
  layout and press one arrow key toward an open floor cell.
- **Pass:** A second level loads whose wall, box or target layout differs from
  level 1, and the player responds to input in it.
- **Fault example:** The game has only one level and stays on the win screen; or
  "next level" reloads the same level-1 layout; or the new level is drawn but no
  input moves the player.

### readability

- **Actions:** Review the before/after screenshots from all checks at 1280×800,
  including at least one with a box on a target and the win state.
- **Pass (10):** Player, boxes, boxes on targets, empty targets, walls and floor
  are clearly distinguishable, and the level and move-counter text is readable
  during play and at the win state. **5:** only some of these states were
  observed, or one non-blocking ambiguity remains. **0:** no supporting
  observation, or an essential element cannot be told apart.
- **Fault example:** Boxes and walls use nearly the same color and shape, so it
  is impossible to tell from the screen which cells can be pushed.

### guidance

- **Actions:** Before playing, record any visible instructions. Compare them with
  the keys and controls that actually worked in the checks above, including
  undo and restart.
- **Pass (10):** Visible instructions name the move keys and how to undo and
  restart, and all match the observed behavior. **5:** instructions exist but
  only part of them was tested or one control is unclear. **0:** essential
  controls cannot be discovered, or instructions are misleading.
- **Fault example:** No instructions appear anywhere; or the instructions say
  "press U to undo" but U does nothing while another key undoes.

### feedback

- **Actions:** From the movement, push-blocked and level-win evidence, compare
  what the screen shows for an ordinary move, a blocked push and the level win.
- **Pass (10):** Each of the three outcomes is perceptibly distinct on screen
  (for example the move animates, a blocked push shows a bump, flash or message,
  and the win shows a clear completion state), and the counter changes agree
  with the observed event. **5:** some outcomes are clear but others weak or
  untested. **0:** no meaningful feedback observed. No sound-quality claim
  without captured audio.
- **Fault example:** A blocked push looks the same as pressing a key with no
  effect at all and nothing on screen distinguishes it from an ordinary move
  attempt.

### presentation

- **Actions:** Capture gameplay and the win state at 1280×800. Separately resize
  to 390×844 and capture the level with the full board and the level/counter
  display. Do not score touch or mobile playability.
- **Pass (10):** Coherent original pixel-art style across gameplay and the win
  state; the board, counter and controls are fully visible and unobstructed at
  both 1280×800 and 390×844. **5:** style or one viewport/state is supported, but
  not all. **0:** no supported style/layout evidence, or essential UI is blocked.
- **Fault example:** At 390×844 half of the board is cut off or hidden behind the
  instruction panel, so some boxes or targets are not visible.

### delivery-time

- **Actions:** Do not play for this criterion. Recompute elapsed seconds from the
  creation log: accepted prompt to first observed final playable delivery.
- **Pass:** The rating is the time formula above, and it is non-zero only if all
  four time-credit gates (`ready`, `movement`, `push`, `level-win`) passed.
- **Fault example:** Not applicable; this criterion is computed from timestamps,
  not observed as a gameplay defect. If any gate fails or is `not_tested`, the
  time rating is zero regardless of elapsed time.

False-pass traps include sprites that animate without changing cell, boxes that
can be pulled, pushes that pass through two boxes, counters that tick on blocked
input, premature or cosmetic win messages, undo that restores only the player,
and restart buttons that clear only an overlay. A good-looking screenshot cannot
pass these checks.

## Evidence package and review

Use `public-submission/0.2`, with separate `creation.jsonl` and `evaluation.jsonl`.
Preserve the exact prompt, all attempts/interventions, accepted/final times,
model label/source, final game URL/build/access, criterion observation IDs and
their reviewed before/after screenshot references. Include cost basis,
affiliation, redactions, capture gaps, sampling interval and
evaluation/blinding limitations. Unknown internal tool/model trajectories stay
unknown; visible progress is not a complete backend trace. The artifact ID must
be constant throughout evaluation.

Only reviewed, licensed, task-scoped data may enter a public PR. Raw captures,
credentials, personal profile paths, account pages and unrelated chats stay local.
No public-game publishing or evidence upload is authorized by a successful run.
Follow [submission instructions](../../docs/submissions.md) and the existing
size/hash/public-URL rules; no executable game code in evidence packages.

No review cases, fixtures or acceptance card exist yet for this method. Free
tests check method identity and frozen-byte integrity only, not gameplay
judgement. Before acceptance a maintainer must review the browser-only
feasibility of every core check. A later real pilot must expose missed or
ambiguous checks; revise the method under a new version before rerunning, never
tune the original score afterward.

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
