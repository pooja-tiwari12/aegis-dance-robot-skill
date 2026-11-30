"""Dance: diagonal step, wiggle dance, full spin, freeze, wave.

    FF_SIM_OPEN=1 .venv/bin/python dance.py      # simulator

There is no head-wave move; shake_hand (raise a paw) is the wave.
"""
import asyncio
import os

os.environ.setdefault("FF_SIM_TASK", "1")   # check against Task 1 rules

from aegis_sim import run_skill


async def routine(dog):
    await dog.motion.stand()
    await asyncio.sleep(dog.motion.preset_timeout("stand"))

    # 1. Move diagonally: forward + sideways at the same time
    await dog.motion.cmd_vel(linear=0.2, lateral=0.2)
    await asyncio.sleep(1.2)

    # 2. Dance: quick wiggle left-right, twice
    for _ in range(2):
        await dog.motion.cmd_vel(angular=0.6)
        await asyncio.sleep(0.4)
        await dog.motion.cmd_vel(angular=-0.6)
        await asyncio.sleep(0.4)

    # 3. One full spin (2π / 0.6 ≈ 10.5 s)
    await dog.motion.cmd_vel(angular=0.6)
    await asyncio.sleep(10.5)

    # 4. Stand still
    await dog.motion.stop()
    await asyncio.sleep(0.8)

    # 5. Wave (raise a paw)
    await dog.motion.do_preset("shake_hand")
    await asyncio.sleep(dog.motion.preset_timeout("shake_hand"))


if __name__ == "__main__":
    run_skill(routine)
