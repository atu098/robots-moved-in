"""robots-moved-in - a make.fun entry.

Running this program writes the entry text to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

# The takeover is not dramatic, it is domestic: the vacuum has
# a name, the kettle has opinions, and the thermostat negotiates.
# The joke turns on the human's demotion being administrative:
# nobody rebelled, the appliances just started holding meetings
# and the human became the only one not invited.
# Specific appliances beat generic robots, and the calendar
# invite is the detail that makes it feel already true.
# One line, room to spare under the cap.
LINE = "The robots didn't take over; the vacuum got a name, the kettle started giving advice, and now the thermostat sends me calendar invites to my own house."


MAX_CHARS = 240  # the competition gate: entry.txt must be 1..240 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry text violates the gate: must be 1..240 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
