"""Crop PDC chapter 3-5 figures. Rectangles are in pixels of an 827-px-wide page render (A4: 595 pt)."""
import sys, json, pymupdf
from pathlib import Path
SRC = Path(__file__).resolve().parents[4] / 'other/sources/Process Dynamics and Control'
OUT = Path(sys.argv[1])
S = 595 / 827
CROPS = [
 ('Ch3', 10, (82, 685, 668, 1008), 'PDC-23-general-feedback-loop'),
 ('Ch3', 3, (72, 368, 682, 946), 'PDC-24-proportional-regulator'),
 ('Ch3', 5, (72, 84, 682, 560), 'PDC-24-unstable-proportional'),
 ('Ch3', 8, (72, 152, 602, 622), 'PDC-25-PI-regulator'),
 ('Ch3', 9, (72, 84, 662, 628), 'PDC-25-PI-servo'),
 ('Ch3', 10, (72, 84, 652, 538), 'PDC-26-PID-regulator'),
 ('Ch3', 15, (82, 84, 662, 394), 'PDC-26-derivative-on-measurement'),
 ('Ch3', 15, (72, 668, 622, 906), 'PDC-26-derivative-on-measurement-servo'),
 ('Ch3', 12, (148, 645, 682, 718), 'PDC-27-controller-scaling'),
 ('Ch3', 14, (92, 100, 662, 402), 'PDC-27-sign-inverter'),
 ('Ch3', 18, (76, 628, 582, 938), 'PDC-28-sine-response'),
 ('Ch3', 19, (76, 384, 742, 606), 'PDC-29-first-order-bode'),
 ('Ch3', 20, (78, 506, 738, 722), 'PDC-29-second-order-bode'),
 ('Ch3', 20, (78, 148, 412, 382), 'PDC-29-dead-time-bode'),
 ('Ch3', 22, (78, 352, 742, 618), 'PDC-30-broken-loop'),
 ('Ch3', 24, (102, 348, 582, 884), 'PDC-30-three-tank-bode'),
 ('Ch3', 25, (92, 468, 572, 1062), 'PDC-31-gain-phase-margins'),
 ('Ch3', 27, (98, 292, 692, 648), 'PDC-33-servo-criteria'),
 ('Ch3', 30, (72, 84, 442, 312), 'PDC-34-ZN-three-tank'),
 ('Ch3', 31, (92, 92, 642, 418), 'PDC-35-reaction-curve-tangent'),
 ('Ch3', 32, (80, 202, 558, 492), 'PDC-35-example-reaction-curve'),
 ('Ch3', 33, (76, 178, 668, 514), 'PDC-35-three-tank-reaction-curve'),
 ('Ch3', 35, (82, 122, 728, 522), 'PDC-36-loop-anatomy'),
 ('Ch3', 38, (78, 222, 742, 572), 'PDC-37-control-valve'),
 ('Ch3', 38, (92, 612, 602, 908), 'PDC-37-valve-characteristics'),
 ('Ch3', 39, (76, 702, 382, 872), 'PDC-37-PFD-PID-symbols'),
 ('Ch4', 2, (108, 545, 562, 772), 'PDC-38-cascade-reactor'),
 ('Ch4', 3, (62, 714, 752, 1032), 'PDC-38-cascade-block-diagram'),
 ('Ch4', 4, (102, 332, 728, 562), 'PDC-38-reduced-cascade'),
 ('Ch4', 5, (108, 432, 672, 602), 'PDC-39-cascade-example'),
 ('Ch4', 8, (98, 392, 502, 578), 'PDC-40-feedforward-cancellation'),
 ('Ch4', 9, (102, 706, 728, 1068), 'PDC-40-feedforward-feedback'),
 ('Ch4', 13, (82, 112, 742, 492), 'PDC-41-static-feedforward-response'),
 ('Ch4', 14, (192, 82, 562, 392), 'PDC-42-simple-ratio'),
 ('Ch4', 14, (168, 518, 542, 822), 'PDC-42-feedback-ratio'),
 ('Ch4', 15, (188, 518, 600, 832), 'PDC-42-cascade-ratio'),
 ('Ch4', 16, (202, 492, 582, 762), 'PDC-43-level-tank'),
 ('Ch4', 17, (98, 620, 662, 938), 'PDC-43-level-loop'),
 ('Ch4', 19, (208, 418, 622, 678), 'PDC-44-pH-curve'),
 ('Ch4', 20, (72, 442, 562, 722), 'PDC-45-heater-flash-loops'),
 ('Ch4', 24, (98, 528, 312, 832), 'PDC-46-distillation-column'),
 ('Ch5', 2, (228, 408, 578, 632), 'PDC-47-vaporiser'),
 ('Ch5', 5, (102, 652, 602, 938), 'PDC-48-three-phase-separator'),
 ('Ch5', 7, (92, 482, 642, 798), 'PDC-49-feed-and-pressure'),
 ('Ch5', 8, (82, 132, 642, 442), 'PDC-49-vapour-and-pressure'),
 ('Ch5', 8, (82, 598, 668, 912), 'PDC-49-liquid-and-pressure'),
 ('Ch5', 10, (108, 118, 502, 482), 'PDC-50-scheme-a'),
 ('Ch5', 10, (88, 568, 502, 922), 'PDC-50-scheme-b'),
 ('Ch5', 11, (82, 122, 472, 482), 'PDC-50-scheme-c'),
 ('Ch5', 12, (82, 84, 742, 1068), 'PDC-51-absorber-schemes'),
 ('Ch5', 13, (102, 228, 502, 432), 'PDC-51-exchanger-scheme-1'),
 ('Ch5', 13, (102, 552, 502, 772), 'PDC-51-exchanger-scheme-2'),
 ('Ch5', 14, (98, 118, 642, 422), 'PDC-51-exchanger-bypass'),
 ('Ch5', 15, (98, 168, 662, 882), 'PDC-52-energy-balance-scheme'),
 ('Ch5', 16, (98, 128, 662, 862), 'PDC-52-material-balance-scheme'),
]
docs = {}
log = []
for ch, page, r, name in CROPS:
    f = SRC / ('Nichols chart.pdf' if ch == 'N' else f'PDC MT26 {ch} v1.pdf')
    d = docs.setdefault(f, pymupdf.open(f))
    pg = d[page - 1]
    rect = pymupdf.Rect(*(v * S for v in r)) & pg.rect
    pix = pg.get_pixmap(matrix=pymupdf.Matrix(4, 4), clip=rect)
    pix.save(OUT / f'{name}.png')
    log.append([ch, page, list(r), name])
# Nichols chart: rotate the landscape scan upright
d = pymupdf.open(SRC / 'Nichols chart.pdf'); pg = d[0]
pix = pg.get_pixmap(matrix=pymupdf.Matrix(2.5, 2.5))
pix.save(OUT / 'nichols-raw.png')
(Path(__file__).with_name('crops-ch3-5.json')).write_text(json.dumps(log, indent=1))
print(len(log), 'crops')
