# Code Défaut: drive and elevator fault codes

An offline Android app, in French. Choose the brand and model, type the code on the display, and read its meaning, causes and steps.
It is separate from Dayra SOS and asks for no permission.

## Data

- `families.py`: causes and remedies, one entry per kind of fault.
- `codes_lift.py` (elevator drives), `codes_controller.py` (elevator controller boards, `type: "armoire"`), `codes_industry.py` (general-purpose drives).
- `names_fr.py`: French names for manuals that give an English text. The English text stays as `affiche`.
- `missing.py`: models whose fault list was not found. The app names them as not available yet.
- `faults.json`: built by `python3 build.py`. Do not edit it by hand.

`complet: false` means only part of the fault list is recorded. `verifie: "extrait"` means the code came from a search excerpt, not the opened manual.
`jusqua` closes a documented range (E60 to E68).

The causes and remedies are general advice for the kind of fault, written for this project, not the manufacturer's text.
Only the code, its meaning and the parameter numbers come from the manual. They still need a technician's review.

`python3 build.py --check DIR` confirms that each code string appears in the manual text saved as `DIR/<src>.txt`, not that its meaning is right.
Konel Revo-LC and Delta VFD-EL were read by eye from page images, so `--check` skips them.

## App

- `app/`: the pages. `search.js` reports an exact code and a look-alike separately, and never guesses.
- `page.py OUT.html`: the whole app as one page, for a browser.
- `android/`: a small WebView shell. `ANDROID_HOME=... android/build.sh` writes `CodeDefaut.apk`, signed with a local trial key that is not in git.

## Tests

- `node --test test/*.test.js`: search and data.
- `node test/ui.js [dir]`: opens every screen at phone size (Playwright), with screenshots in `dir`.
