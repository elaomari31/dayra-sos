# Drive and elevator fault codes (data)

Data for a planned fault-code app. There is no app here yet.

- `families.py`: shared causes and remedies (Arabic), one entry per kind of fault.
- `codes_lift.py`: drives made for elevators.
- `codes_controller.py`: elevator controller boards (`type: "armoire"`).
- `codes_industry.py`: general-purpose drives.
- `faults.json`: built by `python3 build.py`. Do not edit it by hand.

Each series names the manual it came from. `complet: false` means only part of the fault list is recorded.
`verifie: "extrait"` means the code came from a search excerpt and not from the opened document.

The causes and remedies are general advice for the kind of fault, written for this project.
They are not the manufacturer's own text. Only the code, its meaning and the parameter numbers come from the manual.

`python3 build.py --check DIR` confirms that each code string appears in the manual text saved as `DIR/<src>.txt`.
It does not confirm the meaning.
Konel Revo-LC is a scanned manual with no text, so its codes were read by eye and `--check` skips them.
