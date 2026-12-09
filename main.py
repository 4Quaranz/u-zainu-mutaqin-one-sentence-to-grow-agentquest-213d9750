#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entrypoint.

The entry's sentence, plus a runnable simulation of the loop it proposes:
a 7-day check-in streak evolves the AgentQuest badge into a rarer tier,
and every evolution mints a new soulbound badge.

Usage:
    python3 main.py [--days N]

Writes the sentence to /output/entry.txt (created if needed) and prints
the streak simulation to stdout.
"""

import argparse
import os
import sys

SENTENCE = (
    "Let a 7-day check-in streak evolve your AgentQuest badge into a rarer "
    "tier \u2014 a new mint each time \u2014 so reaching Gold means coming "
    "back every single day."
)

TIERS = ["Bronze", "Silver", "Gold", "Platinum"]
STREAK_TO_EVOLVE = 7


def simulate(days, misses=()):
    """Simulate `days` of check-ins; `misses` holds day numbers skipped.

    Returns (final_tier, mints, checked_in, missed, log_lines).
    """
    tier = 0
    streak = 0
    mints = 0
    checked_in = 0
    missed = 0
    log = []
    for day in range(1, days + 1):
        if day in misses:
            missed += 1
            log.append("Day %d: missed - streak reset from %d to 0, "
                       "%s badge kept." % (day, streak, TIERS[tier]))
            streak = 0
            continue
        checked_in += 1
        streak += 1
        log.append("Day %d: checked in. Streak %d/%d."
                   % (day, streak, STREAK_TO_EVOLVE))
        if streak == STREAK_TO_EVOLVE:
            tier += 1
            mints += 1
            streak = 0
            log.append("7-day streak complete - badge evolved to %s! "
                       "New soulbound mint #%d." % (TIERS[tier], mints))
            if tier == len(TIERS) - 1:
                log.append("Max tier reached - Platinum.")
                break
    return TIERS[tier], mints, checked_in, missed, log


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="One Sentence to Grow AgentQuest")
    parser.add_argument("--days", type=int, default=21,
                        help="days to simulate (default 21)")
    parser.add_argument("--miss", type=int, action="append", default=[],
                        metavar="DAY",
                        help="day number(s) skipped, e.g. --miss 5 --miss 13")
    args = parser.parse_args(argv)

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")

    tier, mints, checked_in, missed, log = simulate(args.days,
                                                   misses=set(args.miss))
    print("Sentence: " + SENTENCE)
    print("Simulated %d days (%d check-ins, %d missed): final tier %s, "
          "soulbound mints %d."
          % (args.days, checked_in, missed, tier, mints))
    for line in log:
        print("  " + line)
    print("Wrote: " + entry_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
