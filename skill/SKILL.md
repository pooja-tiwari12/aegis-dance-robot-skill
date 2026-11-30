---
name: aegis_dance
slug: poojatiwari/aegis-dance
version: 0.1.0
category: motion
runtime: coded
requires_capabilities: [motion, state]
permission: motion
live_on: []
min_battery: 0.1
scenario: education
---

# Aegis Dance — diagonal step, wiggle, spin, wave

A short (~25 s) dance for the Aegis quadruped, built at the FF Physical AI workshop.

## 意图

Aegis stands up, steps diagonally, wiggles left and right twice, spins one full circle, pauses, offers a paw (wave), then lies down.

**不在本技能范围内**：no navigation, no camera, no audio, no recording, no jumps or flips.

## 能力与权限

| capability | 用来做什么 | 涉及的具体调用（节选）|
|---|---|---|
| `motion` | stand, low-speed walk/turn, shakehand, lie down, stop | `session.motion.stand()` / `cmd_vel()` / `shakehand()` / `lie_down()` / `stop()` |
| `state` | battery check before moving | `session.state.battery()` |

- **permission = `motion`**: the robot walks and turns.

## 入口与参数

- **entry**: `src/skill.py:run`
- **exports**: `[run]`
- No parameters.

## 安全与降级

- **Speed limits**: walk at most 0.2 m/s (diagonal ~0.28 m/s), turn at most 0.6 rad/s.
- **min_battery**: `0.1`; the skill also refuses below 20 % battery.
- **safe_pose**: `aegis.passive`.
- **estop**: keep 1 m clear around the robot; a mentor holds the e-stop.
- **verify-after-set**: every motion call is checked; on the first failure the skill calls `motion.stop()` and returns `ok=False`. `stop()` always runs at the end.

## 诚实 NOTE

- **live_on = `[]`**: not yet run on a real Aegis. Passes the workshop simulator (Task 1 rules, PASS) and `ff-skill dry-run` only.

## 用法与触发示例

Install from the Skill Store to an Aegis with ffskill-runtime, then ask the robot agent to run the dance.
On low battery it returns `{"ok": false, "message": "battery 15% < 20%"}` and does not move.

## 变更记录

- `0.1.0`: first version.
