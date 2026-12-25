# HANDOFF (read this first)

Minecraft 1.20.1 / Forge 47.3.0 mod adding NieR:Automata + NieR Replicant units as entities (~128 entity types, 30 boss sigils).
Owner prefs: Japanese, terse answers, no preamble; fidelity to the originals (looks, every attack, forms); effects/animation must be elaborate.
Branch: push to the session's assigned `claude/*` branch (latest work: `claude/dazzling-hopper-g7fqyn`). Built jar is committed at `dist/nierautomata-0.1.0.jar` (refresh after every build: `cp build/libs/*.jar dist/ && git add -f dist/*.jar`).

## Build / verify (JDK 17 at /opt/jdk17 or /tmp/jdk; if missing, download Temurin 17 from api.adoptium.net. Gradle wrapper 8.1.1; `--offline` only when ~/.gradle cache exists; Maven 429 -> retry)
    export JAVA_HOME=/opt/jdk17; ./gradlew build --no-daemon --offline -q     # must print nothing
    python3 tools/check.py                                                    # every mesh, texture, glow map, icon, sound and lang entry exists
    # dedicated-server start MUST be checked after adding any module (client classes loaded server-side crash it):
    rm -rf run/world; timeout 150 ./gradlew runServer --no-daemon --offline    # expect "Done (" and no FATAL (needs run/eula.txt, accepted by the owner)
    # client screenshots under Xvfb (dev harness `PreviewDriver`, enabled by -Ppreview; needs run/world from a server start):
    tools/dev/runprev.sh "ids=a,b;views=30,150;skills=12;frames=0.45;skill=20,21;dist=1;pitch=12"   # -> run/preview/NNN_<id>_{idle,sNN_k}.png, ~4 s per picture
    tools/dev/runprev.sh "fight=yorha_2b:boss_adam,a2:boss_eve;shots=10;every=14;hp=0.2"                   # real AI duels with HUD, boss gauge and effects
    python3 tools/dev/pose.py out.png calm|fight|run|fidget <ids> [views]      # offline view of the stances, seconds instead of minutes
    python3 tools/dev/sheet.py "*_idle.png" <outPrefix>                        # contact sheets; tools/dev/zoom.py for crops

## Layout
- `core/`: `NierUnit` (skills, forms, factions, retarget, revives, boss bar, `ambient()` client particles, burn-out death, loot), `Skill`, `NierCombatGoal` (faces target before/while skills), `Fx` (slash/beam/shock/burst/pillar/trail; `style()` maps every vanilla particle to `Glow`), `Net` (Fx packet), `Glow` (own particle: mote, spark, smoke), `Snd` (sound events).
- `client/`: `Meshes` (loads .nmsh into ModelParts, two LODs), `NierModel` (idle -> breathing -> `Stances` -> `AnimClip` -> `joints()` = spine/elbow flex + leg IK -> `after()` -> hurt -> `Physics` for cloth and hair; hit flash instead of vanilla red), `NierRenderer` (form -> model, GlowLayer), `Trails` (weapon trails), `Vfx` (big effect geometry, camera shake), `GlowParticle` + `shaders/core/soft*` (no vanilla alpha cut-off), `Hud` (NieR boss gauge, unit gauges, damage numbers, encounter title), `BossMusic`, `PreviewDriver` (dev only).
- `unit/yorha` 2B/9S/A2/2B Copy; `unit/ally` YoRHa soldiers/8B/22B/64B/heavy, Commander, Operators, Resistance, Anemone, Jackass, Pascal, Devola/Popola, Emil(+Hacked), Pod, Grimoires, Replicant humans (`ReplicantUnit` kits 0-6; Weiss floats beside Nier, Noir beside the Shadowlord); `unit/boss` Adam, Eve, Engels, Marx, Hegel (9 spheres w/ own HP), Grun, Simone, Red Girls; `unit/machine` ~60 machine variants driven by `MachineVariant` (arch+size+weapon+skin) and `MachineModules`.
- Registration: `Modules.ALL` (add new modules there), `NierAutomata` (entities, eggs, sigils, Machine Core, spawn placement).
- GENERATED assets, never edit by hand (all scripts are plain python3 + numpy + Pillow):
  - `tools/mesh/c_*.py [fn...]` -> `meshes/<id>.nmsh` + `textures/entity/<id>.png` + `_glow.png`. `kit.py` = mesh kernel and baker (`core.c`), `human.py` = bodies, faces, hair, cloth, `mats.py` = materials, `mech.py`/`mkit.py` = machine parts. Bone names in the mesh are what AnimClips and stances address.
  - `tools/icons.py [id...]` -> spawn egg portraits and sigil medallions rendered from the meshes (run after changing a mesh).
  - `tools/gen_snd.py [name...]` -> `sounds/*.ogg` + `sounds.json` (needs ffmpeg). `tools/gen_fx.py` -> effect sprites. `tools/lang.py` -> merges lang parts.
- `assets/nierautomata/stances.json`: hand-written idle poses per id (`calm`, `fidget`, `fight`, `run`); machines fall back to `machine_<arch>`.
- Data: biome modifiers `data/.../forge/biome_modifier/*.json` (natural spawns), sigil recipes `data/.../recipes/*_sigil.json` (verified loaded: 30).

Model space: 16 px = 1 block, x- = the unit's right, y+ = down (24 = ground), z- = forward, rotation order Rz*Ry*Rx. Left arm outward = zRot negative, forearm forward = xRot negative.

## Adding a machine variant (fast path)
Skin in `MachineVariant.Skin`, variant in `MachineModules`, a build function (or a palette on an existing one) in `tools/mesh/c_machine*.py`, then run it, `icons.py <id>`, the lang part + `lang.py`, `check.py`.

## Pitfalls learned
- Never reference client classes (NierRenderer, models) from a Module class body: put them in a `*Client` helper (dedicated server crashes otherwise).
- Every entity needs `models/item/<id>_spawn_egg.json` (check.py enforces) and ja/en lang parts.
- Skill ids must be unique per unit (skillById returns first). Clips are keyed by skill id; bone names must exist in the mesh (missing ones are ignored silently).
- Preview harness: `ids=` mode uses NoAI entities and runs skill ticks manually; `fight=` mode uses the real AI.
- `NierCombatGoal` must keep `requiresUpdateEveryTick()`: vanilla ticks goals every other tick, which silently skipped every odd skill frame (2B's self-destruct never went off and looped). The `ids=` preview drives skills itself and hides such bugs: verify behaviour with `fight=` (it logs `DUEL` lines with hp/form/skill@frame; `hp=0.2` starts wounded).
- A skill with cooldown 0 is never picked at random, only through `forcedSkill()` (transformations, self-destructs).
- A clip that must aim a gun needs an explicit `rightForearm` track, otherwise the automatic elbow flex lifts the barrel.
- JVM source encoding is ASCII: avoid non-ASCII literals in Java.

## Known gaps / ideas
Sounds and music are synthesised and were only checked by level/spectrum, never by ear; combat balance and natural-spawn tuning need real play; attack kits without a wiki move list (Goose, Shahriyar, Hansel/Gretel, Wendy) are reconstructed from video frames; Administrators (Automata) and civilians not added.

## Research notes (sources of the attack kits)
Goal: replace guessed attack kits with real ones from wikis/videos. Fandom (nier.fandom.com) blocks curl (Cloudflare) -> use firecrawl_scrape; Fextralife loops on redirects; nicovideo API works (snapshot.search.nicovideo.jp, ext.nicovideo.jp/api/getthumbinfo) but only titles/descriptions.
Targets (all in unit/machine): Hansel/Gretel (BipedUnit HALBERD / ORB_VOLLEY 'Dark Lance'; blind spot in MachineUnit.hurt), Hook (MonsterUnit TAIL), Goose (QuadUnit SHADE_VOLLEY), Wendy (SphereUnit WHIP), Shahriyar (split at 50% in MachineUnit.hurt -> 2x small stubby). Hansel = blue eyes (skin _silverb), Gretel = red (_silver); source: a niconico commentator's correction only.
Check skills with grep; build: JAVA_HOME=/opt/jdk17 ./gradlew build --no-daemon -q (no --offline unless cache exists); python3 tools/check.py; then cp build/libs/*.jar dist/ && git add -f dist. Server start verified OK (Done, no FATAL; eula accepted by user, run/eula.txt). runprev.sh needs run/world from that start; Gradle needs network (no --offline) and Maven Central may 429 -> retry.


Session 3: wiki (nier.fandom.com api.php works via curl; web pages 403) gave real kits only for Hook (shockwave+orbs), Jack (ground punch, chained orbs), Geppetto (homing rocket pairs, wave cannon), Ko-Shi/Ro-Shi (cone barrage, tracking missiles, rapid claws <25%HP), Louise (orbs, scream), Mourning Mother (songs). Automata bosses already match wiki notes. Goose/Wendy/Shahriyar/Hansel/Gretel: wiki has no move list -> still guesses. New skills (Hook 4-5, Jack 20-21, Mourning Mother 22-23, Louise 11-12, Geppetto 20-21, Ko-Shi/Ro-Shi 20-22) now have AnimClips (MachineClips.volley/rake helpers); not yet viewed in preview.

Preview check (session 3): new clips for Hook, Jack, Louise, Mourning Mother, Ko-Shi, Geppetto rockets confirmed visually; Geppetto Wave Cannon preview frames show sky (harness player gets knocked by beam), Ro-Shi not viewed.

Wendy (session 3): wiki achievement page "Scourge of The Aerie" -> eye weak point shielded 140/200 ticks (x0.2 dmg), Eye Beam below 60% HP opens eye; self-destruct removed for Wendy. Goose/Shahriyar/Hansel/Gretel: no source found (Fandom api.php, Steam guides checked) -> still guesses.

Video research (session 3): YouTube is bot-blocked; niconico videos download via yt-dlp (format video-h264-360p-lowest-0; venv at /tmp/yv, not persistent). Frames of sm38690828 (Goose), sm38620331 (Hansel&Gretel), sm38640292 (Shahriyar) -> Goose: red ground beam from face + rush + purple orbs (added Dark Beam); Hansel/Gretel: translucent energy bubble (added Energy Barrier x0.15 dmg, HP<70%) + Gretel spin (added Spinning Strike); Shahriyar: flying blue cubes + big slow pink orbs + block wall (added Cube Swarm, Pink Orb; Block Rain existed). Judged from 8s-interval frames, so timings/damage are still guesses.
