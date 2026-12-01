# Content audit

Audit of the source workouts before conversion. Each file was converted exactly as designed; issues are logged here with a proposed fix and left for the author to decide, so the .zwo output stays traceable to the original.

| # | Workout | Finding | Proposed fix | Status |
|---|---|---|---|---|
| 1 | VB-W01 and VB-W02 Endurance w Tempo Bursts | Description promises 4x 30s high-cadence bursts, but the 30s segment is set at the same power as the tempo block (0.75 / 0.76 FTP) with no cadence target. On the trainer the burst never happens. | Set the 30s segment to Cadence 110, or raise power to about 0.90 FTP. | Open |
| 2 | VB-W03 Z2 FatOx 85min | Name says 85 min; the file runs 90 min (10 warm-up + 75 main + 5 cool-down). | Rename to "Z2 FatOx 90min", or trim the main set to 70 min. | Open |
| 3 | VB-W01 and VB-W02 Sweet Spot Strength 3x10 | Main set is preceded by 3x 30s spin-ups at 100 rpm that the description does not mention. | Add the spin-ups to the description. | Open |
| 4 | All | Two naming conventions in the source ("W01 - Name" and "W01 Tue Name 20min"). | Standardized to `<Program>-W<week>[-<day>] <Name>`. Original names kept in CATALOG.md. | Done |
| 5 | FF-W01-Thu HIIT Express 20min | Five repeated work/rest pairs were entered as ten separate steps. | Restructured into one IntervalsT block; identical output on the trainer. | Done |
| 6 | VB Week 3 | Descriptions drop the "Week 3" prefix used in Weeks 1 and 2. | Align description format across the block. | Open |
