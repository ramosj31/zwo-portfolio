# Structured workout library (.zwo)

Structured cycling workouts by Jose L. Laureano Ramos, built for Zwift and TrainingPeaks and maintained as a versioned library.

## Contents

- `workouts/vo2-sweet-spot-block/`: a three-week VO2 max and sweet spot block (10 workouts).
- `workouts/functional-fitness-club/`: Week 1 of a 12-week program of short sessions built to complement resistance training (4 workouts).
- `CATALOG.md`: every workout with its original TrainingPeaks name, duration and file.
- `AUDIT.md`: content audit findings and fixes.

All targets are set as a fraction of FTP, so every workout scales to the rider.

## How the library is built

Workouts are kept as structured data in `source/*.json`. `tools/build_zwo.py` generates the .zwo files and the catalog, and `tools/validate_zwo.py` checks every file (well-formed XML, required tags, power targets within range, non-zero duration).

```
python3 tools/build_zwo.py source/jl-original.json
python3 tools/validate_zwo.py workouts
```

To ride one, copy the .zwo file into `Documents/Zwift/Workouts/<your Zwift ID>/`, or import it into TrainingPeaks.

## About the author

I raced 170 sanctioned events between 2012 and 2020 across road, criterium, cyclocross, mountain bike, XTERRA and SwimRun, including two USA Cycling Mountain Bike National Championships, and from 2015 to 2017 raced ultra-endurance events, finishing 2nd at the Silver State 508 and 5th at 24 Hours in the Old Pueblo. Today I train indoors on Zwift with a Zwift Ride V2 and a Tacx Neo 2T, synced with TrainingPeaks, and I build my own structured blocks from FTP, heart rate and recovery data. My career has been in commercial analytics and technical program management in MedTech, which is where the build, validate and audit approach in this repo comes from.

## Credits and disclosure

Workout designs are the author's own. The build and validation scripts were written with AI assistance.
