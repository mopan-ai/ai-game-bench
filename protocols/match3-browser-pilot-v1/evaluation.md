# Match-3 tile puzzle browser pilot v1 — proposed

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
god-mode shortcut is not proof of matching or progression; the evaluator plays
through ordinary controls only.

Use desktop 1280×800 at 100% browser zoom for scored gameplay. Inspect layout at
390×844 separately; mobile controls/playability are not required. Record actual
viewport, device scale, browser, build/version and access requirements. If the
required viewport or ordinary controls cannot be exercised with the available
tool, disclose that limitation rather than changing the game.

Evaluate for at most 30 minutes and six player sessions (initial session plus
at most five restarts). A restart means starting a new run via ordinary game
UI; page reloads also consume a session. Advancing from level 1 to level 2 via
the normal target-score progression does not consume a session. Pause the clock
only for a documented evaluator/transport outage, never for hard boards or bad
tile RNG. If the budget is insufficient, record the unobserved criteria as
`not_tested`, score zero. An observed defect is `failed`, also zero; do not
merge these reasons. Do not replace the artifact with a regenerated version.

Capture ordered actions and before/action/after evidence. Because tile clears
and cascades settle over short animations, capture one screenshot immediately
before a swap, one after the swap or bounce-back, and one after gravity and
any cascade have completely settled, plus an action-trace entry naming the
clicked or dragged cell coordinates `(row, col)`, the prior HUD values (score,
target score, level, remaining moves) and the settled post-move state. Wait for
tile refill animations to finish before dispatching the next swap. Use a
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

## Match-3 tile puzzle defaults and checks

Clarification defaults: original colorful gem or candy pixel-art 2D tile grid,
mouse click-to-select two orthogonally adjacent tiles or drag-to-swap (optional
keyboard cursor support allowed), non-matching swaps reverting without losing a
move, 3+ horizontal/vertical matches clearing with score gain, gravity dropping
upper tiles and refilling from the top with cascade scoring, visible special
tile (line clear or bomb) or combo bonus on 4+ matches or cascades, at least
two levels with different target scores or board layouts, visible HUD for
score/target/level/remaining moves, loss screen at 0 moves below target,
restart to level 1, local single-player state and the platform's default stack.
Do not volunteer these defaults unless the creator asks; requirements already
in the prompt cannot be negotiated away.

Time-credit gates: `ready`, `tile-swap`, `match-clear`, `gravity-refill`.

Before the first move on level 1, record the initial board layout, score,
target score, level number and starting moves. Plan sessions so that session 1
verifies `ready`, `tile-swap`, `invalid-swap-reject`, `match-clear`,
`gravity-refill`, `move-counter`, `special-or-combo` and `level-progression`
(aiming for 4+ setups and clearing level 1 to inspect level 2), while a
separate session intentionally makes low-value moves (or stalls below target on
a level) until remaining moves reach 0 to verify `loss-state` and
`restart-reset`.

Grid cells are indexed by fixed `(row, col)` grid slots, not raw pixel offsets.
Two tiles are orthogonally adjacent if they differ by 1 in row or 1 in column,
never diagonally.

## Criterion checks

Each criterion below lists the **Actions** to take, what a **Pass** looks like on
screen, and a concrete **Fault example** that must be scored `failed`.

### ready

- **Actions:** Load the final game URL at 1280×800. Use only visible UI (such as
  a Start or Play button) to enter level 1. Click one tile on the grid.
- **Pass:** A populated 2D tile grid with distinct tile types is visible along
  with current score, target score, level indicator and remaining moves, and
  clicking a tile visibly selects or responds to input. A static title screen
  or non-interactive board is insufficient.
- **Fault example:** The page stays blank, freezes on a start screen, renders
  an empty grid, or ignores clicks on grid tiles.

### tile-swap

- **Actions:** Identify two orthogonally adjacent tiles on the board (for
  example `(r, c)` and `(r, c+1)`) that form a valid 3+ match. Click the first
  tile then the second tile (or drag from the first to the second, recording
  which input method worked). Also attempt clicking two non-adjacent tiles
  (diagonal or separated by a cell) to confirm non-adjacent swapping is blocked.
- **Pass:** The two orthogonally adjacent tiles visibly exchange positions to
  trigger the swap; non-adjacent clicks shift selection or do nothing instead
  of swapping across the board.
- **Fault example:** Clicking or dragging adjacent tiles never swaps them; or
  clicking two distant non-adjacent tiles swaps them directly.

### invalid-swap-reject

- **Actions:** Record the tile types at two orthogonally adjacent cells that do
  not produce any 3+ horizontal or vertical match when swapped, plus the
  current score and remaining moves. Perform the swap and wait 1 second.
- **Pass:** Both tiles revert to their original cells, no tiles are cleared,
  and the remaining move counter and score remain unchanged.
- **Fault example:** The non-matching tiles stay swapped on the board; or the
  swap reverts while still deducting 1 from remaining moves.

### match-clear

- **Actions:** Record the board cells and score before performing a valid swap
  that creates a horizontal or vertical line of 3 or more identical tiles.
  Observe the matched cells and HUD score after the swap resolves.
- **Pass:** All tiles in the 3+ line are removed from the grid and the score
  visibly increases above its prior value.
- **Fault example:** Three or more identical tiles align after a swap without
  clearing, or the tiles disappear while the displayed score stays at 0.

### gravity-refill

- **Actions:** Immediately after a valid match clears tiles in the middle or
  bottom half of the board, capture the board once animations settle. Compare
  the columns above the cleared cells before and after the clear, then try
  selecting a newly dropped tile.
- **Pass:** Tiles that were above the cleared cells visibly drop down into the
  vacated slots, new tiles appear at the top of the affected columns so the
  grid has no permanent empty holes, and the refilled board remains responsive
  to input.
- **Fault example:** Cleared cells stay permanently blank, upper tiles hang in
  mid-air without falling, or the board locks up after the first cascade.

### move-counter

- **Actions:** Record the displayed remaining moves. Perform one valid matching
  swap, one invalid non-matching swap, and wait 3 seconds idle without input.
  Record remaining moves after each step.
- **Pass:** A visible remaining-move counter exists. It decreases by exactly 1
  on the valid matching swap, does not change on the invalid swap, and does not
  tick down while idle.
- **Fault example:** No move counter is displayed; or a cascade from one valid
  swap deducts multiple moves; or an invalid swap consumes a move.

### special-or-combo

- **Actions:** During normal play across sessions, create a 4-in-a-row / 5-in-a-row
  / L- or T-shape match or trigger a multi-step gravity cascade. Capture the
  board and HUD during and after resolution. If a special tile spawns, activate
  it on a subsequent move.
- **Pass:** Creating a 4+ match spawns a visually distinct special tile (such
  as a striped row/column clearer or bomb) whose activation clears extra tiles,
  or a 4+ match / cascade displays clear combo-multiplier or bonus-score
  feedback beyond a single basic 3-match.
- **Fault example:** Forming a 4-in-a-row match or a multi-step cascade clears
  only like a plain 3-match with no special tile spawned and no observable
  combo or bonus feedback.

### level-progression

- **Actions:** Make valid matches on level 1 until current score reaches or
  exceeds the displayed target score before moves reach 0. Use any visible
  "Next Level" button if prompted, capture level 2's HUD and grid, and make one
  valid or selection input on level 2.
- **Pass:** Reaching the target score completes level 1 and transitions to
  level 2 with an updated level indicator (for example Level 1 → Level 2), a
  changed target score or board layout, refreshed move budget and responsive
  board input.
- **Fault example:** Passing the target score never ends level 1; or advancing
  reloads level 1 unchanged with the same target and level number; or level 2
  freezes input.

### loss-state

- **Actions:** In a dedicated session (or on a level where score remains below
  target), make valid low-value swaps until remaining moves reach 0 while score
  is still below the target score. Capture the resulting screen and attempt one
  board tile swap.
- **Pass:** Reaching 0 remaining moves below target displays an explicit
  visible failure/game-over state and prevents further normal swaps on the
  ended board.
- **Fault example:** Remaining moves go to 0 or negative while the player can
  keep swapping tiles indefinitely; or 0 moves below target shows a victory
  screen.

### restart-reset

- **Actions:** From the loss/game-over state (or after reaching level 2), click
  the visible restart control. Capture the board and HUD after restart, then
  perform one tile selection or swap.
- **Pass:** The end overlay clears, the level resets to Level 1, the score
  resets to 0 (initial score), remaining moves return to the full starting
  value, and the freshly populated board responds normally to input.
- **Fault example:** Restart dismisses the failure banner while leaving moves
  at 0, score unreset, or the game stuck on Level 2.

### readability

- **Actions:** Review screenshots from all checks at 1280×800, including tile
  selection, a cascade, level 2 and the loss screen.
- **Pass (10):** All tile types are easily distinguishable by both color and
  shape/icon; selection highlight, special tiles (if present), score, target,
  level and remaining moves remain legible throughout play and overlays.
  **5:** most elements are readable but one non-blocking ambiguity remains.
  **0:** tile types cannot be reliably told apart or essential HUD values are
  unreadable.
- **Fault example:** Two gem types share nearly identical silhouettes and hues,
  or floating score text permanently obscures the move counter.

### guidance

- **Actions:** Before playing, record all visible control and rule instructions.
  Compare them against the swap controls, win/loss conditions, special/combo
  rules and restart button actually observed during play.
- **Pass (10):** Visible instructions accurately cover how to swap tiles, reach
  the level target within moves, trigger specials/combos and restart, matching
  observed behavior. **5:** partial instructions are present or one mechanic is
  unclear. **0:** controls or goals cannot be discovered or contradict actual
  behavior.
- **Fault example:** Instructions tell the player to right-click tiles to swap
  while only left-click dragging works.

### feedback

- **Actions:** Compare before/action/after screenshots across tile selection,
  valid clears, rejected swaps, gravity refills, special/combo triggers and
  level/loss transitions.
- **Pass (10):** Each event produces clear, distinct visual feedback (selection
  ring, swap/bounce animation, clear burst, score/combo popups, level-clear and
  game-over banners) consistent with HUD numbers. **5:** some events have clear
  feedback while others are abrupt or weak. **0:** no meaningful feedback
  observed. Do not claim sound quality without captured audio.
- **Fault example:** Swaps silently teleport tiles with no selection highlight,
  no bounce-back cue on rejection and no visual transition between levels.

### presentation

- **Actions:** Capture active gameplay and the loss state at 1280×800.
  Separately resize to 390×844 and capture the tile grid alongside the
  score/target/level/moves HUD. Do not score touch or mobile playability.
- **Pass (10):** Coherent original gem or candy pixel-art aesthetic across grid
  tiles and overlays; the primary board and HUD remain visible and unobstructed
  at both 1280×800 and 390×844. **5:** style or one viewport is supported, but
  not all. **0:** broken layout or clipped essential UI.
- **Fault example:** At 390×844 the rightmost columns of the grid are clipped
  off-screen or the HUD overlaps the top row of tiles.

### delivery-time

- **Actions:** Do not play for this criterion. Recompute elapsed seconds from the
  creation log: accepted prompt to first observed final playable delivery.
- **Pass:** The rating follows the time formula above and is non-zero only when
  all four time-credit gates (`ready`, `tile-swap`, `match-clear`,
  `gravity-refill`) passed.
- **Fault example:** Not applicable; computed from creation timestamps. If any
  time-credit gate fails or is `not_tested`, the time rating must be zero.

False-pass traps include non-matching swaps that stay swapped or still deduct a
move, matches of 3+ tiles that vanish without incrementing score, cleared slots
that stay blank instead of refilling from above, cascades that deduct multiple
moves for one swap, 4+ matches with no special tile or combo feedback, level
transitions that reload level 1 unchanged, and restart buttons that hide the
loss overlay while leaving moves at 0 or level on 2.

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
