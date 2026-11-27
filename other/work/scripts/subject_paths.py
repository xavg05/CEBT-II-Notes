"""Subject folder locations and the two all-subject indexes.

The reading edition numbers its subject folders for manual ordering
(``notes/03 - Process Dynamics and Control/``); the portable Obsidian mirror keeps
plain subject names (``other/obsidian/CEBT-II Notes/Process Dynamics and Control/``).
The reading folder is found from disk, so renumbering a folder by hand needs no
script change. Every publisher and checker should resolve subject paths here.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[3]
NOTES = ROOT / 'notes'
OBSIDIAN = ROOT / 'other/obsidian/CEBT-II Notes'
PREFIX = re.compile(r'^\d+ - ')

# Order and wording of the all-subject index bullets. Update a description when a
# subject's note count or supplied scope changes.
SUBJECTS = [
    ('Equilibrium Thermodynamics', '12 topics, 43 small notes.'),
    ('Advanced Biotechnology', '17 topics, 57 small notes.'),
    ('Reaction Engineering II', '11 topics, RE-01–27; supplied sections 1–6. Sections 7 and 8 await sources.'),
    ('Process Dynamics and Control', '21 topics, PDC-01–53; chapters 1–5. PDC-01–22 reviewed; PDC-23–53 author-verified, cross-review pending.'),
    ('Separations II', '4 topics, SEP-01–43 reviewed; four supplied handouts.'),
]
NAMES = [name for name, _ in SUBJECTS]


def reading_folder(subject):
    """Name of the numbered folder under notes/ for this subject."""
    found = [p.name for p in NOTES.iterdir() if p.is_dir() and PREFIX.sub('', p.name) == subject and PREFIX.match(p.name)]
    assert len(found) == 1, f'expected one numbered notes folder for {subject!r}, found {found}'
    return found[0]


def reading_dir(subject):
    return NOTES / reading_folder(subject)


def obsidian_dir(subject):
    return OBSIDIAN / subject


def subject_of(folder_name):
    """Map either edition's subject folder name to the plain subject name."""
    return PREFIX.sub('', folder_name)


def write_root_indexes():
    """Write notes/README.md and the Obsidian CEBT-II Notes/README.md for all subjects."""
    def bullets(link):
        return ''.join(f'- [{name}](<{link(name)}/README.md>) — {text}\n' for name, text in SUBJECTS)
    start = '\nStart with a subject, then its numbered topics. Use the topic’s small notes for step-by-step reading or its complete-section version for everything together.\n'
    reading = ('# CEBT-II Notes\n\n' + bullets(reading_folder)
               + '- [Extras](extras/) — supervision example-sheet write-ups and other supplementary notes, one folder per subject.\n'
               + start
               + '\n[Obsidian copy](../other/obsidian/README.md) · [Plan](../PLAN.md) · [Review records](../other/work/FINAL-DELIVERY.md)\n'
               + '\n[Supplied-material coverage audit](../other/work/COVERAGE-AUDIT-20261014.md) records source coverage, corrections and missing PDFs.\n')
    native = ('# CEBT-II Notes\n\n' + bullets(lambda name: name) + start
              + '\nCopy this entire `CEBT-II Notes` folder into your vault. Keep each subject’s topic folders and shared `figs/` together. No plugin or importer is needed.\n')
    (NOTES / 'README.md').write_text(reading, encoding='utf-8', newline='\n')
    (OBSIDIAN / 'README.md').write_text(native, encoding='utf-8', newline='\n')
