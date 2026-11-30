"""aegis_dance: diagonal step, wiggle, full spin, freeze, wave (shake hand), lie down.

Runs inside ffskill-runtime on Aegis. `session` is the ff_sdk-style facade the
runtime hands to coded skills; every call goes through the broker.
Speeds stay within workshop limits: walk <= 0.3 m/s, turn <= 0.6 rad/s.
"""
from __future__ import annotations

import asyncio
import logging

log = logging.getLogger(__name__)

TURN = 0.6          # rad/s
FULL_SPIN_S = 10.5  # 2*pi / 0.6


async def run(session) -> dict:
    platform = session.adapter.platform_name
    pct = _field(await session.state.battery(), "percent")
    if pct is not None and pct < 20:
        return {"ok": False, "message": f"battery {pct:.0f}% < 20%", "platform": platform}

    async def check(res, step):
        if not _field(res, "success", True):
            await session.motion.stop()
            raise RuntimeError(f"{step} failed: {_field(res, 'message', '')}")

    async def drive(seconds, linear=0.0, angular=0.0, lateral=0.0, step="move"):
        await check(await session.motion.cmd_vel(linear=linear, angular=angular, lateral=lateral), step)
        await asyncio.sleep(seconds)

    try:
        await check(await session.motion.stand(), "stand")
        await asyncio.sleep(2.0)

        await drive(1.2, linear=0.2, lateral=0.2, step="diagonal")   # 1. diagonal step
        for _ in range(2):                                          # 2. wiggle dance
            await drive(0.4, angular=TURN, step="wiggle")
            await drive(0.4, angular=-TURN, step="wiggle")
        await drive(FULL_SPIN_S, angular=TURN, step="spin")          # 3. full spin

        await check(await session.motion.stop(), "stop")             # 4. stand still
        await asyncio.sleep(0.8)

        await check(await session.motion.shakehand(), "shakehand")  # 5. wave
        res = await session.motion.lie_down()                       # 6. finish
        return {"ok": bool(_field(res, "success", True)),
                "message": _field(res, "message", "") or "done", "platform": platform}
    except RuntimeError as exc:
        return {"ok": False, "message": str(exc), "platform": platform}
    finally:
        await session.motion.stop()


def _field(obj, name, default=None):
    """Runtime returns objects (BatteryInfo / CallResult); `ff-skill dry-run` returns dicts."""
    if isinstance(obj, dict):
        return obj.get(name, default)
    return getattr(obj, name, default)
