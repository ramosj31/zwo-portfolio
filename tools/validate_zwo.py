"""Validate .zwo workout files: well-formed XML, required tags, sane power targets.

Usage: python tools/validate_zwo.py workouts/
"""
import sys
import pathlib
import xml.etree.ElementTree as ET

STEP_TAGS = {"Warmup", "Cooldown", "SteadyState", "IntervalsT", "Ramp", "FreeRide", "MaxEffort", "SolidState"}
REQUIRED = ["author", "name", "description", "sportType", "workout"]


def check(path):
    errors = []
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as e:
        return [f"XML parse error: {e}"]
    if root.tag != "workout_file":
        errors.append("root element must be <workout_file>")
    for tag in REQUIRED:
        if root.find(tag) is None:
            errors.append(f"missing <{tag}>")
    workout = root.find("workout")
    if workout is not None:
        if len(workout) == 0:
            errors.append("<workout> has no steps")
        total = 0
        for step in workout:
            if step.tag not in STEP_TAGS:
                errors.append(f"unknown step <{step.tag}>")
                continue
            for attr in ("Power", "PowerLow", "PowerHigh", "OnPower", "OffPower"):
                v = step.get(attr)
                if v is not None and not (0.2 <= float(v) <= 2.5):
                    errors.append(f"<{step.tag}> {attr}={v} outside 0.2-2.5 FTP")
            if step.tag == "IntervalsT":
                total += int(step.get("Repeat", 1)) * (int(step.get("OnDuration", 0)) + int(step.get("OffDuration", 0)))
            else:
                total += int(step.get("Duration", 0))
        if total == 0:
            errors.append("total duration is 0")
    return errors


def main(folder):
    files = sorted(pathlib.Path(folder).rglob("*.zwo"))
    failed = 0
    for f in files:
        errs = check(f)
        print(("FAIL " if errs else "OK   ") + str(f))
        for e in errs:
            print("     - " + e)
        failed += bool(errs)
    print(f"{len(files)} files, {failed} failed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "workouts")
