# acads_five

everything for sem 5 of computer engineering at jmi, in one place. notes, PYQs, assignments, lab files, and the endsem "RUN" docs i made to actually get through the exams.

if you're here for exam prep, go straight to the `Endsem RUN` folder in whichever subject. each has one doc per unit (written to teach from zero, with every 2025 endsem question solved at the topic it belongs to) and a fully solved 2025 paper. microprocessor also has a crash doc for the night before lol.

the running tracker (deadlines, what's missing, paper errors i found) is [START HERE.md](START%20HERE.md).

## what's in here

| subject | |
| --- | --- |
| OOP | C++ and java, all code compiled and run |
| Computer Networks | plus the lab file, with all 8 programs actually run |
| Software Engineering | plus the lab file |
| Data Mining | every numerical checked by computer |
| Microprocessor | 8085 programs checked on a simulator, 8086 on an emulator |
| Automata Theory | DFA, grammar and TM answers checked by computer |

every subject folder has `Endsem RUN`, `Notes`, `PYQs` and `Assignments`, plus `Lab` where there's a lab. `Older Mixed Papers` has older combined papers, and the syllabus is `Sem 5 Syllabus.pdf`.

## tools

`tools/` has the scripts that build and check the docs:

- `md2pdf.py`: re-render a RUN doc after editing its markdown, `python tools/md2pdf.py "<file>.md"` (run from the repo root)
- `sim8085.py`: a small 8085 simulator for checking programs and delays
- `checkcode.py`: compiles and runs the code blocks in the docs
- `diagrams*.py`: the diagrams
- `cnlab/`: rebuilds the CN lab file, `python tools/cnlab/run_all.py` then `python tools/cnlab/build.py`

found a mistake? open an issue, i'd genuinely like to know.
