# Aegis Dance: a robot skill for the FF Aegis quadruped

A dance skill for the **FF Robotics Aegis** robot dog, built with the **FF Physical AI SDK** (async Python) at the
FF Robotics × VibeMetric Physical AI workshop (Nov 2026). It is **published on the FF Robotics Skill Store** as
`poojatiwari/aegis-dance` v0.1.0, after passing FF's review.

## What the robot does (~28 s)

1. Stands up
2. Steps diagonally (forward + sideways at 0.2 m/s each)
3. Wiggles left and right twice (±0.6 rad/s)
4. Spins one full circle (0.6 rad/s for 10.5 s ≈ 2π)
5. Stands still, then waves (offers a paw)
6. Lies down

## Safety

- Speeds stay within the workshop limits: walk ≤ 0.3 m/s, turn ≤ 0.6 rad/s.
- Refuses to move below 20 % battery.
- Checks every motion command; on the first failure it stops and returns `ok=False`.
- `motion.stop()` always runs at the end (`finally`), and the manifest declares a safe pose (`aegis.passive`),
  a live e-stop and a 1 m barrier.

## Files

| path | what it is |
|---|---|
| `skill/manifest.json` | Skill Store manifest: capabilities, permission, safety settings |
| `skill/SKILL.md` | skill description for the store |
| `skill/src/skill.py` | the skill: `run(session)` as the robot runtime calls it |
| `simulator/dance.py` | the same routine for the workshop's Aegis simulator |

## How it was tested and published

1. **Simulator:** `simulator/dance.py` passes the workshop's Task 1 checks (speed and turn limits, allowed presets,
   stand + move + full turn + preset, 20–30 s, clean exit) at 28.1 s. It needs `aegis_sim.py` from the workshop
   repo [ff-vm/aegis-workshop](https://github.com/ff-vm/aegis-workshop):
   `FF_SIM_OPEN=1 python dance.py` (live view at http://localhost:8765).
2. **Store pipeline** with the `ff-skill` CLI: validate → lint → dry-run → pack → sign → publish.
3. The FF SDK runs on Linux, so on a Mac it ran inside an Ubuntu 22.04 VM (Multipass).

Not yet run on a real Aegis (`live_on: []`).

The FF SDK and the workshop simulator are not included in this repository.
