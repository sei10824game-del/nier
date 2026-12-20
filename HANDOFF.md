# HANDOFF (read this first)

Minecraft 1.20.1 / Forge 47.3.0 mod adding NieR:Automata + NieR Replicant units as entities (~128 entity types, 30 boss sigils).
Owner prefs: Japanese, terse answers, no preamble; fidelity to the originals (looks, every attack, forms); effects/animation must be elaborate.
Branch: push to the session's assigned `claude/*` branch (latest work: `claude/dazzling-hopper-g7fqyn`). Built jar is committed at `dist/nierautomata-0.1.0.jar` (refresh after every build: `cp build/libs/*.jar dist/ && git add -f dist/*.jar`).

## Build / verify (JDK 17 at /opt/jdk17; if missing, download Temurin 17 from api.adoptium.net. Gradle wrapper 8.1.1; `--offline` only when ~/.gradle cache exists)
    export JAVA_HOME=/opt/jdk17; ./gradlew build --no-daemon --offline -q     # must print nothing
    python3 tools/check.py                                                    # asset consistency (egg/sigil models, ja lang, textures)
    # dedicated-server start MUST be checked after adding any module (client classes loaded server-side crash it):
    rm -rf run/world; timeout 150 ./gradlew runServer --no-daemon --offline    # expect "Done (" and no FATAL
    # client screenshots under Xvfb (dev harness `PreviewDriver`, enabled by -Ppreview):
    tools/dev/runprev.sh "<id,id|empty=all>" <skillsPerUnit> <distanceFactor>  # writes run/preview/NN_<id>_{idle,sN_a,sN_b}.png
    python3 tools/dev/sheet.py "*_idle.png" <outPrefix>                        # contact sheets; tools/dev/zoom.py for crops
(runprev.sh expects `run/world` to exist: create it by starting the server once; it copies it to run/saves/preview.)

## Layout
- `core/`: `NierUnit` (skills, forms, factions, retarget, revives, boss bar+music, sounds, loot), `Skill`, `NierCombatGoal` (faces target before/while skills), `Fx` (slash/beam/shock/burst/pillar particles), `NierEvents`.
- `client/`: `NierModel` (bone binding by last path segment, AnimClip clips per skill id, idle breathing), `AnimClip`, `NierRenderer` (form->model, GlowLayer using `<tex>_glow.png`), `PreviewDriver` (dev only).
- `unit/yorha` 2B/9S/A2/2B Copy; `unit/ally` YoRHa soldiers/8B/22B/64B/heavy, Commander, Operators, Resistance, Anemone, Jackass, Pascal, Devola/Popola, Emil(+Hacked), Pod, Grimoires, Replicant humans (`ReplicantUnit` kits 0-6: Nier brother/father, Kaine, Emil, Shadowlords, King of Facade, Fyra...); `unit/boss` Adam, Eve, Engels, Marx, Hegel (9 spheres w/ own HP), Grun, Simone, Red Girls; `unit/machine` ~60 machine variants driven by `MachineVariant` (arch+size+weapon+skin) and `MachineModules`.
- Registration: `Modules.ALL` (add new modules there), `NierAutomata` (entities, eggs, sigils, Machine Core, spawn placement).
- Textures are GENERATED: `tools/gen/*.py` (machine.py = machine archetype specs -> `MachineGeo.java` + textures + lang; ally_common.py; boss_*.py; android_base.py), `tools/boxtex.py` (bevel/detail/face_detail/strands), then `tools/glow.py` (emissive maps) and `python3 tools/lang.py` (merge lang parts). Regenerate all: `cd tools/gen && for f in *.py; do python3 $f; done; cd ../..; python3 tools/glow.py; python3 tools/lang.py`.
- Data: biome modifiers `data/.../forge/biome_modifier/*.json` (natural spawns), sigil recipes `data/.../recipes/*_sigil.json` (verified loaded: 30).

## Adding a machine variant (fast path)
Skin: add to `MachineVariant.Skin`, palette in `SKINS` + `NEED` in `tools/gen/machine.py`; variant in `MachineModules` (+ list); name in `NAMES`; spawn-egg item model JSON; run machine.py + lang.py. Parts toggled in the model `idle()` by skin/weapon. Texture sheet too small -> raise arch size in `ARCH[...]`.

## Pitfalls learned
- Never reference client classes (NierRenderer, models) from a Module class body: put them in a `*Client` helper (dedicated server crashes otherwise).
- Every entity needs `models/item/<id>_spawn_egg.json` (check.py enforces) and ja/en lang parts.
- Skill ids must be unique per unit (skillById returns first). Clips are keyed by skill id; bone names must exist in the model (`bind(...)`).
- Preview harness: NoAI entities; it runs skill ticks manually; Fx particles are server-side only.
- JVM source encoding is ASCII: avoid non-ASCII literals in Java.

## Known gaps / ideas
Per-character hand-drawn textures and richer geometry (hair, skirts, armour); skill animation review from real play; Hansel/Gretel true look; Shahriyar split; Wendy/Hook/Goose exact shapes; dedicated music/sounds; combat balance and natural-spawn tuning (needs real play-testing); Administrators (Automata) and civilians not added.


Session log: added Hansel halberd/Gretel dark lance (+rear blind spot x1.5), Hook tail sweep, Goose shade volley, Shahriyar 50% split (small stubby x2). All attack kits are guesses (wiki has no move lists) and untested in-game; dedicated-server start not re-verified (needs run/eula.txt).

## Next session (needs Firecrawl MCP)
Goal: replace guessed attack kits with real ones from wikis/videos. Fandom (nier.fandom.com) blocks curl (Cloudflare) -> use firecrawl_scrape; Fextralife loops on redirects; nicovideo API works (snapshot.search.nicovideo.jp, ext.nicovideo.jp/api/getthumbinfo) but only titles/descriptions.
Targets (all in unit/machine): Hansel/Gretel (BipedUnit HALBERD / ORB_VOLLEY 'Dark Lance'; blind spot in MachineUnit.hurt), Hook (MonsterUnit TAIL), Goose (QuadUnit SHADE_VOLLEY), Wendy (SphereUnit WHIP), Shahriyar (split at 50% in MachineUnit.hurt -> 2x small stubby). Hansel = blue eyes (skin _silverb), Gretel = red (_silver); source: a niconico commentator's correction only.
Check skills with grep; build: JAVA_HOME=/opt/jdk17 ./gradlew build --no-daemon -q (no --offline unless cache exists); python3 tools/check.py; then cp build/libs/*.jar dist/ && git add -f dist. Server start verified OK (Done, no FATAL; eula accepted by user, run/eula.txt). runprev.sh needs run/world from that start; Gradle needs network (no --offline) and Maven Central may 429 -> retry.


Session 3: wiki (nier.fandom.com api.php works via curl; web pages 403) gave real kits only for Hook (shockwave+orbs), Jack (ground punch, chained orbs), Geppetto (homing rocket pairs, wave cannon), Ko-Shi/Ro-Shi (cone barrage, tracking missiles, rapid claws <25%HP), Louise (orbs, scream), Mourning Mother (songs). Automata bosses already match wiki notes. Goose/Wendy/Shahriyar/Hansel/Gretel: wiki has no move list -> still guesses. New skills (Hook 4-5, Jack 20-21, Mourning Mother 22-23, Louise 11-12, Geppetto 20-21, Ko-Shi/Ro-Shi 20-22) now have AnimClips (MachineClips.volley/rake helpers); not yet viewed in preview.

Preview check (session 3): new clips for Hook, Jack, Louise, Mourning Mother, Ko-Shi, Geppetto rockets confirmed visually; Geppetto Wave Cannon preview frames show sky (harness player gets knocked by beam), Ro-Shi not viewed.

Wendy (session 3): wiki achievement page "Scourge of The Aerie" -> eye weak point shielded 140/200 ticks (x0.2 dmg), Eye Beam below 60% HP opens eye; self-destruct removed for Wendy. Goose/Shahriyar/Hansel/Gretel: no source found (Fandom api.php, Steam guides checked) -> still guesses.

Video research (session 3): YouTube is bot-blocked; niconico videos download via yt-dlp (format video-h264-360p-lowest-0; venv at /tmp/yv, not persistent). Frames of sm38690828 (Goose), sm38620331 (Hansel&Gretel), sm38640292 (Shahriyar) -> Goose: red ground beam from face + rush + purple orbs (added Dark Beam); Hansel/Gretel: translucent energy bubble (added Energy Barrier x0.15 dmg, HP<70%) + Gretel spin (added Spinning Strike); Shahriyar: flying blue cubes + big slow pink orbs + block wall (added Cube Swarm, Pink Orb; Block Rain existed). Judged from 8s-interval frames, so timings/damage are still guesses.
