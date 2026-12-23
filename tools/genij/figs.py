from figlib import *
F = {}

# ---------- Ch 66: transport vs acute shortening-lengthening ----------
def f66():
    S = SVG(860, 560, "g66")
    S.text(430, 30, "Two ways to close a tibial defect", 18, 700, anchor="middle")
    for px, t in ((20, "A  Bone transport"), (440, "B  Acute shortening, then lengthening")):
        S.panel(px, 48, 400, 420, t)
    # A
    cx = 220
    for y in (110, 215, 400): S.ring_back(cx, y, 72)
    S.long_bone(cx, 80, 160, top=True, bot=False)
    S.regenerate(cx, 160, 182)
    S.seg(cx, 182, 250)
    S.long_bone(cx, 330, 440, top=False, bot=True)
    S.add(f'<rect x="{cx-17}" y="250" width="34" height="80" fill="none" stroke="{RED}" stroke-width="1.4" stroke-dasharray="5 4"/>')
    for y in (110, 215, 400):
        S.wire(cx - 68, y - 7, cx + 68, y + 7); S.wire(cx - 68, y + 7, cx + 68, y - 7)
    for y in (110, 215, 400): S.ring_front(cx, y, 72)
    S.rod(cx - 69, 114, 211); S.rod(cx + 69, 114, 211); S.rod(cx - 69, 219, 396); S.rod(cx + 69, 219, 396)
    S.arrow(cx + 100, 200, cx + 100, 300, "arr", 2.5)
    S.label(cx + 17, 171, 300, 150, "regenerate", size=12)
    S.label(cx + 17, 225, 300, 238, "transport segment", size=12)
    S.label(cx + 17, 290, 300, 322, "defect", size=12, c=RED)
    S.lines(240, 463, ["Segment travels ~1 mm/day; docking comes last."], 12)
    # B
    cx = 640
    for y in (100, 190, 330): S.ring_back(cx, y, 72)
    S.long_bone(cx, 80, 140, top=True, bot=False)
    S.regenerate(cx, 140, 162)
    S.seg(cx, 162, 260)
    S.long_bone(cx, 260, 370, top=False, bot=True)
    S.add(f'<path d="M{cx-26},260 L{cx+26},260" stroke="{TEAL}" stroke-width="3"/>')
    for y in (100, 190, 330):
        S.wire(cx - 68, y - 7, cx + 68, y + 7); S.wire(cx - 68, y + 7, cx + 68, y - 7)
    for y in (100, 190, 330): S.ring_front(cx, y, 72)
    S.rod(cx - 69, 104, 186); S.rod(cx + 69, 104, 186); S.rod(cx - 69, 194, 326); S.rod(cx + 69, 194, 326)
    S.arrow(cx + 100, 225, cx + 100, 252, "art", 2.5); S.arrow(cx + 100, 295, cx + 100, 268, "art", 2.5)
    S.label(cx + 17, 260, cx + 110, 284, "docked on day 1", size=12, c=TEAL)
    S.label(cx + 17, 151, cx + 110, 140, "lengthening", size=12)
    S.lines(640, 463, ["Ends meet at once; the wound can be closed early."], 12)
    # result strip
    S.panel(20, 480, 820, 66)
    S.text(40, 506, "Gunshot tibial defects, 2–16 cm, 30 + 30 men (Davydov et al., 2025):", 12.5, 600)
    S.text(40, 530, "Docking union  459 days (A)  vs  218 days (B)     ·     Wound closed  73 vs 32 days     ·     Total frame time similar", 12.5)
    return S.svg("Bone transport versus acute shortening and lengthening",
                 "Two tibiae in circular frames. A: a transport segment travels down a defect. B: the ends are docked at once and length is regained by a proximal corticotomy.")
F["066-bone-transport"] = (f66, "Two ways to close a tibial defect. <b>A</b>, bone transport: a corticotomy frees a segment that travels across the gap at about 1 mm a day, so the defect closes last. <b>B</b>, acute shortening then lengthening: the ends are docked at once (the wound can be closed early) and the lost length is regained through a proximal corticotomy. In 60 men with gunshot defects, B reached docking union and wound closure far sooner, with similar total frame time.", ["DAVY25"])

# ---------- Ch 81A: Shevtsov's closed techniques ----------
def f81a():
    S = SVG(880, 470, "g81")
    S.text(440, 30, "Closed (bloodless) treatment of a pseudarthrosis: four patterns", 18, 700, anchor="middle")
    titles = ["1  Hypertrophic, transverse", "2  Oblique ends", "3  Angulated", "4  Shortened"]
    for k in range(4):
        px = 14 + k * 216; S.panel(px, 46, 206, 410, titles[k]); cx = px + 103
        if k == 0:
            for y in (120, 360): S.ring_back(cx, y, 62)
            S.long_bone(cx, 80, 238, 30, top=True, bot=False); S.long_bone(cx, 242, 400, 30, top=False, bot=True)
            S.add(f'<path d="M{cx-22},240 L{cx+22},240" stroke="#8a7650" stroke-width="2.5"/>')
            for y in (120, 360): S.wire(cx - 58, y - 7, cx + 58, y + 7); S.wire(cx - 58, y + 7, cx + 58, y - 7)
            for y in (120, 360): S.ring_front(cx, y, 62)
            S.rod(cx - 59, 124, 356); S.rod(cx + 59, 124, 356)
            S.arrow(cx + 80, 190, cx + 80, 232, "art"); S.arrow(cx + 80, 292, cx + 80, 250, "art")
            S.lines(px + 12, 420, ["Two rings, crossed tensioned", "wires, axial compression."], 11.5)
        if k == 1:
            for y in (120, 360): S.ring_back(cx, y, 62)
            S.add(f'<path d="M{cx-15},80 L{cx+15},80 L{cx+15},215 L{cx-15},265 Z" fill="url(#g81bone)" stroke="#8a7650" stroke-width="1.4"/>')
            S.add(f'<path d="M{cx-15},270 L{cx+15},220 L{cx+15},400 L{cx-15},400 Z" fill="url(#g81bone)" stroke="#8a7650" stroke-width="1.4"/>')
            for y in (120, 360): S.wire(cx - 58, y - 7, cx + 58, y + 7); S.wire(cx - 58, y + 7, cx + 58, y - 7)
            S.wire(cx - 58, 222, cx + 58, 232, olive=(cx - 17, 224)); S.wire(cx - 58, 268, cx + 58, 258, olive=(cx + 17, 260))
            S.arrow(cx - 62, 224, cx - 30, 224, "art"); S.arrow(cx + 62, 260, cx + 30, 260, "art")
            for y in (120, 360): S.ring_front(cx, y, 62)
            S.rod(cx - 59, 124, 356); S.rod(cx + 59, 124, 356)
            S.lines(px + 12, 420, ["Olive wires pull the fragments", "side-to-side across the line."], 11.5)
        if k == 2:
            for y in (120, 360): S.ring_back(cx, y, 62)
            S.add(f'<g transform="rotate(-9 {cx} 240)">'); S.long_bone(cx, 80, 238, 30, top=True, bot=False); S.add('</g>')
            S.long_bone(cx, 242, 400, 30, top=False, bot=True)
            for y in (120, 360): S.wire(cx - 58, y - 7, cx + 58, y + 7); S.wire(cx - 58, y + 7, cx + 58, y - 7)
            for y in (120, 360): S.ring_front(cx, y, 62)
            S.hinge(cx - 17, 240)
            S.rod(cx + 59, 124, 356)
            S.curved(cx + 70, 160, cx + 92, 200, cx + 70, 236, "arr")
            S.lines(px + 12, 420, ["Correct the angle first (hinge at", "the apex), then compress."], 11.5)
        if k == 3:
            for y in (110, 200, 370): S.ring_back(cx, y, 62)
            S.long_bone(cx, 80, 150, 30, top=True, bot=False); S.regenerate(cx, 150, 168, 30)
            S.seg(cx, 168, 268, 30); S.long_bone(cx, 270, 400, 30, top=False, bot=True)
            S.add(f'<path d="M{cx-20},269 L{cx+20},269" stroke="#8a7650" stroke-width="2.5"/>')
            for y in (110, 200, 370): S.wire(cx - 58, y - 7, cx + 58, y + 7); S.wire(cx - 58, y + 7, cx + 58, y - 7)
            for y in (110, 200, 370): S.ring_front(cx, y, 62)
            S.rod(cx - 59, 114, 196); S.rod(cx + 59, 114, 196); S.rod(cx - 59, 204, 366); S.rod(cx + 59, 204, 366)
            S.arrow(cx + 80, 120, cx + 80, 160, "ar"); S.arrow(cx + 80, 240, cx + 80, 262, "art")
            S.lines(px + 12, 420, ["Compress the nonunion; regain", "length by distraction."], 11.5)
    return S.svg("Closed techniques for long-bone pseudarthrosis", "Four tibiae in two- or three-ring frames showing compression, side-to-side compression, angular correction then compression, and compression with distraction.")
F["081a-aseptic-nonunion-management-with-the-ilizarov-method"] = (f81a, "Closed (bloodless) frame treatment of a pseudarthrosis, matched to its type, after Shevtsov's Kurgan series of 1,313 pseudarthroses. <b>1</b>, tight hypertrophic transverse ends: two rings, crossed tensioned wires and axial compression. <b>2</b>, oblique ends: olive wires pull the fragments together side to side. <b>3</b>, angulation: the axis is corrected first about a hinge at the apex, then the ends are compressed. <b>4</b>, shortening: the nonunion is compressed and length regained by distraction (shown here through a separate corticotomy).", ["V252"])

# ---------- Ch 162: staged elbow correction ----------
def f162():
    S = SVG(860, 470, "g162")
    S.text(430, 30, "Gradual correction of a post-traumatic cubitus varus", 18, 700, anchor="middle")
    S.panel(14, 46, 380, 410, "Frame: hinge at the apex of the deformity")
    cx = 200
    S.ring_back(cx, 120, 70); S.ring_back(cx, 330, 64)
    S.long_bone(cx, 70, 245, 34, top=True, bot=False)
    S.add(f'<g transform="rotate(14 {cx-17} 250)">'); S.long_bone(cx, 252, 400, 38, flare=2.2, top=False, bot=True); S.add('</g>')
    S.wire(cx - 66, 113, cx + 66, 127); S.wire(cx - 66, 127, cx + 66, 113)
    S.wire(cx - 60, 323, cx + 66, 337, olive=(cx - 30, 326)); S.wire(cx - 60, 337, cx + 66, 323)
    S.ring_front(cx, 120, 70); S.ring_front(cx, 330, 64)
    S.rod(cx - 67, 124, 230); S.add(f'<path d="M{cx-67},230 L{cx-55},322" stroke="#6b7783" stroke-width="3.2"/>')
    S.hinge(cx - 60, 250)
    S.rod(cx + 67, 124, 220); S.add(f'<rect x="{cx+60}" y="225" width="14" height="36" rx="3" fill="#dfe4e8" stroke="#3f4a55"/>')
    S.add(f'<path d="M{cx+67},261 L{cx+64},325" stroke="#6b7783" stroke-width="3.2"/>')
    S.label(cx - 60, 250, 40, 290, "hinge at apex", "start")
    S.label(cx + 74, 243, 300, 210, "distractor", "start")
    S.text(cx - 17, 252, "", 1)
    # timeline
    S.panel(404, 46, 442, 410, "Staged protocol")
    steps = [("Day 0", "Osteotomy at the apex; hinges set on the apex."),
             ("Day 4", "Compress the osteotomy slightly."),
             ("Days 5–9", "Even distraction 1 mm/day on both sides (~5 mm)."),
             ("Then", "Angular correction ~1.5 mm/day on the concave side."),
             ("Every 10 days", "Radiograph; check the axis and the gap."),
             ("Throughout", "Elbow and hand exercises 3 hours a day.")]
    y = 92
    for i, (a, b) in enumerate(steps):
        S.add(f'<circle cx="436" cy="{y}" r="11" fill="{TEAL if i!=3 else RED}"/>')
        S.text(436, y + 4.5, str(i + 1), 12, 700, "#fff", "middle")
        if i < len(steps) - 1: S.add(f'<path d="M436,{y+12} L436,{y+50}" stroke="#b9c7cf" stroke-width="2"/>')
        S.text(458, y - 2, a, 13, 700); S.text(458, y + 15, b, 12.2)
        y += 60
    S.text(424, 446, "Complications fell sevenfold after this protocol was adopted.", 11.5, 400, GOLD, italic=True)
    return S.svg("Staged correction of cubitus varus in a hinged frame", "Distal humerus with two rings, a hinge at the deformity apex and a distractor, beside a six-step timeline.")
F["162-upper-limb-deformity-and-lengthening"] = (f162, "Gradual correction of a post-traumatic coronal elbow deformity. The hinge is placed at the apex of the deformity. After a short compression, the gap is first opened evenly, and only then is the angle corrected from the concave side. The Kurgan group reported that this staged protocol cut complications sevenfold in 68 patients.", ["SOLD25"])

# ---------- Ch 79: dermotension ----------
def f79():
    S = SVG(860, 460, "g79")
    S.text(430, 30, "Ilizarov dermotension: closing a large wound with the frame", 18, 700, anchor="middle")
    S.panel(14, 46, 520, 400, "Thigh wound, frame seen from the front")
    cx = 270
    S.add(f'<path d="M{cx-120},70 Q{cx-140},250 {cx-110},430 L{cx+110},430 Q{cx+140},250 {cx+120},70 Z" fill="url(#g79skin)" stroke="#c4917a" stroke-width="1.5"/>')
    S.add(f'<ellipse cx="{cx}" cy="250" rx="48" ry="125" fill="#b5524a" stroke="#8c3a33" stroke-width="2"/>')
    S.add(f'<ellipse cx="{cx}" cy="250" rx="34" ry="108" fill="#cf6f61" opacity=".7"/>')
    for i, y in enumerate(range(150, 361, 30)):
        S.add(f'<path d="M{cx-58},{y} L{cx+58},{y}" stroke="#2c3e50" stroke-width="1.3"/>')
        S.add(f'<path d="M{cx-58},{y} L{cx-180},{y}" stroke="#2c3e50" stroke-width="1" stroke-dasharray="3 2"/>')
        S.add(f'<path d="M{cx+58},{y} L{cx+180},{y}" stroke="#2c3e50" stroke-width="1" stroke-dasharray="3 2"/>')
    for x in (cx - 190, cx + 190):
        S.add(f'<rect x="{x-8}" y="130" width="16" height="250" rx="4" fill="url(#g79steel)" stroke="#3f4a55"/>')
        for y in range(150, 361, 30):
            S.add(f'<rect x="{x-12}" y="{y-5}" width="24" height="10" rx="2" fill="#55606b"/>')
    S.arrow(cx - 120, 205, cx - 72, 205, "art"); S.arrow(cx + 120, 205, cx + 72, 205, "art")
    S.text(cx, 440, "Sutures through both wound edges, tied to traction units on the frame", 11.5, anchor="middle")
    S.panel(544, 46, 302, 400, "Rules")
    S.lines(560, 90, ["Start on day 2.", "", "Tighten 0.5 mm, 6–8 times a day.", "", "Watch the edges every visit."], 13, 18)
    S.text(560, 200, "Stop or slow down if:", 13, 700, RED)
    S.lines(560, 222, ["• the skin blanches, or", "• laser-Doppler flow falls,", "  because skin stretched by more", "  than ~20% loses capillaries."], 12.5, 18)
    S.lines(560, 320, ["56 × 25 cm thigh wound:", "30 cm closed in 15 days;", "the rest skin-grafted."], 12.5, 18, c=TEAL)
    return S.svg("Dermotension with the Ilizarov frame", "A thigh wound crossed by sutures tied to traction units on the frame, with rules for the rate and stopping signs.")
F["079-combined-bone-soft-tissue-trauma"] = (f79, "Ilizarov dermotension for a large soft-tissue defect. Sutures through both wound edges are tied to traction units on the frame and tightened in small steps several times a day. Blanching skin or a fall in laser-Doppler flow is the signal to stop.", ["MART16"])

# ---------- Ch 106: combined femoral lengthening ----------
def f106():
    S = SVG(860, 500, "g106")
    S.text(430, 30, "Femoral lengthening with a frame and two retrograde flexible rods (children)", 17, 700, anchor="middle")
    S.panel(14, 46, 470, 440, "Frontal view")
    cx = 250
    # arch (proximal): back arc only + front partial
    S.add(f'<path d="M{cx-85},118 A85,24 0 0 1 {cx+85},118" stroke="#7d8a96" stroke-width="7" fill="none"/>')
    for y in (285, 395): S.ring_back(cx, y, 72)
    S.long_bone(cx, 70, 345, 34, 1.9, top=True, bot=False)
    S.regenerate(cx, 345, 362)
    S.long_bone(cx, 362, 440, 34, 2.3, top=False, bot=True)
    # rods: from distal metaphysis up, opposed bows
    S.add(f'<path d="M{cx-12},425 Q{cx-30},260 {cx-4},110" stroke="#2f6f9f" stroke-width="2.6" fill="none"/>')
    S.add(f'<path d="M{cx+12},425 Q{cx+30},260 {cx+4},110" stroke="#2f6f9f" stroke-width="2.6" fill="none"/>')
    # proximal half-pins from arch
    for dy in (0, 26):
        S.pin(cx + 95, 105 + dy, cx + 5, 120 + dy)
    for y in (285, 395):
        S.wire(cx - 68, y - 7, cx + 68, y + 7); S.wire(cx - 68, y + 7, cx + 68, y - 7)
    S.pin(cx - 80, 270, cx - 5, 285)
    S.add(f'<path d="M{cx-85},118 A85,24 0 0 0 {cx-40},140" stroke="url(#g106steel)" stroke-width="8" fill="none"/>')
    S.add(f'<path d="M{cx+40},140 A85,24 0 0 0 {cx+85},118" stroke="url(#g106steel)" stroke-width="8" fill="none"/>')
    for y in (285, 395): S.ring_front(cx, y, 72)
    S.rod(cx - 80, 124, 281); S.rod(cx + 80, 124, 281); S.rod(cx - 69, 289, 391); S.rod(cx + 69, 289, 391)
    S.arrow(cx + 110, 330, cx + 110, 375, "arr")
    S.label(cx - 85, 118, 30, 92, "arch + half-pins", size=11.5)
    S.label(cx - 24, 300, 30, 230, "two pre-bent rods", size=11.5)
    S.label(cx + 17, 354, 370, 345, "distal osteotomy", size=11.5)
    S.label(cx - 12, 424, 30, 460, "rods enter 1–2 cm above the physis", size=11.5)
    S.panel(494, 46, 352, 440, "Key points")
    S.lines(510, 90, ["• Arch + middle ring + distal ring.", "", "• Two thin rods inserted retrograde,", "  bows facing each other, rod fills", "  only a small part of the canal.", "", "• Distraction 1 mm/day in many", "  small steps (motor, 60 steps/day).", "", "• Span the knee with hinges when", "  the knee is unstable.", "", "• Rods stay after the frame comes off."], 12.5, 17)
    S.lines(510, 340, ["21 children: about 4.2 cm gained,", "index about 20 days/cm,", "no regenerate fracture."], 12.5, 18, c=TEAL)
    return S.svg("Femoral lengthening with frame and flexible rods", "A femur in a proximal arch and two rings with two retrograde pre-bent rods and a distal osteotomy.")
F["106-lengthening-over-nail-lon"] = (f106, "The Kurgan 'combined' femoral lengthening in children: a proximal arch with half-pins, middle and distal rings, a distal osteotomy and two thin pre-bent flexible rods inserted retrograde from just above the physis with their bows opposed. The rods keep the axis and stay in after the frame is removed.", ["POP16F", "TROP24"])

# ---------- Ch 82C: pin-tract ring sequestrum ----------
def f82c():
    S = SVG(860, 430, "g82")
    S.text(430, 30, "Chronic pin-tract osteomyelitis: what CT shows", 18, 700, anchor="middle")
    S.panel(14, 46, 410, 370, "Axial section through the old pin tract")
    cx, cy = 220, 235
    S.add(f'<path d="M{cx-120},{cy-20} Q{cx-110},{cy-115} {cx},{cy-120} Q{cx+125},{cy-110} {cx+115},{cy+10} Q{cx+95},{cy+110} {cx-10},{cy+115} Q{cx-125},{cy+100} {cx-120},{cy-20} Z" fill="url(#g82bone)" stroke="#8a7650" stroke-width="2"/>')
    S.add(f'<ellipse cx="{cx}" cy="{cy}" rx="62" ry="60" fill="#f1e2c0" stroke="#c9b68c"/>')
    # pin canal horizontal through bone
    S.add(f'<rect x="{cx-122}" y="{cy-9}" width="244" height="18" fill="#7a5a4a" opacity=".85"/>')
    S.add(f'<rect x="{cx-128}" y="{cy-15}" width="256" height="30" fill="none" stroke="#5d4a3a" stroke-width="5" opacity=".35"/>')
    # ring sequestrum around canal in cortex
    for sx in (cx - 95, cx + 90):
        S.add(f'<ellipse cx="{sx}" cy="{cy}" rx="16" ry="22" fill="none" stroke="#f9f4e6" stroke-width="6"/>')
        S.add(f'<ellipse cx="{sx}" cy="{cy}" rx="16" ry="22" fill="none" stroke="#3a2a20" stroke-width="1.2" stroke-dasharray="3 2"/>')
    S.label(cx - 95, cy - 22, 40, 100, "ring sequestrum", size=12, c=RED)
    S.label(cx, cy, 300, 120, "widened canal", size=12)
    S.label(cx + 105, cy + 15, 300, 350, "sclerotic rim", size=12)
    S.label(cx - 40, cy + 40, 40, 380, "medullary cavity", size=12)
    S.panel(434, 46, 412, 370, "Signs and what to do")
    S.lines(450, 90, ["CT signs (22 patients):", "• canal wider than the pin, with a", "  thick sclerotic wall", "• small sequestra in the canal", "• in the shaft, a 'ring' of dead", "  cortex around the old tract"], 12.5, 18)
    S.text(450, 225, "In practice", 13, 700, TEAL)
    S.lines(450, 247, ["• Get CT before curetting a pin", "  tract that will not heal.", "• Remove the ring sequestrum and", "  sclerotic wall, not just the sinus."], 12.5, 18)
    return S.svg("Pin-tract osteomyelitis on CT", "Axial section of the tibial shaft showing a widened pin canal, sclerotic rim and ring sequestra.")
F["082c-preoperative-assessment-of-bone-and-soft-tissue-infection"] = (f82c, "Chronic pin-tract osteomyelitis as it appears on CT: the old tract is wider than the pin and walled by sclerotic bone, with small sequestra in the canal and, in the diaphysis, a ring of dead cortex around it. These need excision, not curettage of the sinus alone.", ["DYAC26"])

# ---------- Ch 85: whole fibula pulled down ----------
def f85():
    S = SVG(860, 470, "g85")
    S.text(430, 30, "Fibula pro tibia: pulling the whole fibula down into a subtotal distal tibial defect", 16.5, 700, anchor="middle")
    labels = ["1  Defect after resection", "2  Fibula cut high, pulled down", "3  Docked to the distal tibia"]
    for k in range(3):
        px = 14 + k * 280; S.panel(px, 46, 270, 410, labels[k]); tx = px + 115; fx = tx + 45
        # tibia proximal
        S.long_bone(tx, 80, 175, 42, 1.6, top=True, bot=False)
        S.long_bone(tx, 360, 410, 42, 1.4, top=False, bot=True)
        if k == 0:
            S.add(f'<rect x="{tx-21}" y="175" width="42" height="185" fill="none" stroke="{RED}" stroke-width="1.4" stroke-dasharray="5 4"/>')
            S.long_bone(fx, 95, 415, 14, 1.6)
            S.text(tx, 270, "defect", 12, 600, RED, "middle")
        if k == 1:
            S.long_bone(fx, 95, 150, 14, 1.6, top=True, bot=False)
            S.long_bone(fx - 18, 180, 395, 14, 1.0, top=False, bot=False)
            S.arrow(fx + 30, 190, fx + 30, 260, "arr")
            S.text(fx + 34, 168, "osteotomy", 11.5)
        if k == 2:
            S.long_bone(fx, 95, 150, 14, 1.6, top=True, bot=False)
            S.add(f'<path d="M{tx-4},170 L{tx+4},362" stroke="#8a7650" stroke-width="16" stroke-linecap="round"/>')
            S.add(f'<path d="M{tx-4},170 L{tx+4},362" stroke="#f3e8cc" stroke-width="12" stroke-linecap="round"/>')
            S.add(f'<path d="M{tx-25},170 L{tx+25},170 M{tx-25},362 L{tx+25},362" stroke="{TEAL}" stroke-width="3"/>')
            S.text(tx + 34, 270, "fibula now", 11.5); S.text(tx + 34, 285, "carries load", 11.5)
            S.text(tx + 34, 305, "— protect until", 11.5); S.text(tx + 34, 320, "it thickens", 11.5)
    S.text(430, 450, "Frame omitted for clarity: rings hold both bones throughout.", 11.5, 400, "#55606b", "middle", italic=True)
    return S.svg("Whole fibula moved into a distal tibial defect", "Three panels: a subtotal distal tibial defect, the fibula cut high and pulled down, and the fibula docked between the tibial stumps.")
F["085-reconstruction-of-segmental-bone-defects"] = (f85, "Fibula pro tibia for a subtotal distal tibial defect. The fibula is divided high and pulled down in the frame until it bridges the tibial stumps; it then hypertrophies under load. A thin fibula can fracture, so it is protected until it thickens.", ["V977", "V258"])

# ---------- Ch 101: first-ray lengthening ----------
def f101():
    S = SVG(860, 430, "g101")
    S.text(430, 30, "Relapsed clubfoot with forefoot adduction: the short first ray", 18, 700, anchor="middle")
    def foot(px, short, frame):
        cx = px + 200
        S.add(f'<path d="M{cx-60},380 Q{cx-80},300 {cx-70},230 Q{cx-80},160 {cx-55},100 Q{cx-20},60 {cx+20},75 Q{cx+60},95 {cx+70},170 Q{cx+75},260 {cx+55},330 Q{cx+40},385 {cx-60},380 Z" fill="url(#g101skin)" stroke="#c4917a" stroke-width="1.5" transform="rotate(-8 {cx} 230)"/>')
        S.add(f'<ellipse cx="{cx}" cy="330" rx="40" ry="38" fill="url(#g101boneh)" stroke="#8a7650"/>')
        S.add(f'<g transform="rotate({-20 if not frame else -4} {cx} 258)">')
        for i, (dx, L) in enumerate([(-38, 92 - short), (-16, 105), (4, 100), (22, 92), (40, 80)]):
            x = cx + dx; y1 = 255; y0 = y1 - L
            S.add(f'<rect x="{x-7}" y="{y0}" width="14" height="{L}" rx="7" fill="url(#g101bone)" stroke="#8a7650"/>')
            S.add(f'<circle cx="{x}" cy="{y0-14}" r="8" fill="url(#g101bone)" stroke="#8a7650"/>')
        if frame: S.regenerate(cx - 38, 200, 222, 14)
        S.add('</g>')
        S.add(f'<rect x="{cx-48}" y="258" width="96" height="40" rx="10" fill="url(#g101boneh)" stroke="#8a7650"/>')
        if frame:
            S.add(f'<rect x="{cx-98}" y="150" width="10" height="110" rx="3" fill="url(#g101steel)" stroke="#3f4a55"/>')
            for y in (170, 240): S.wire(cx - 93, y, cx - 25, y)
            S.arrow(cx - 110, 230, cx - 110, 175, "arr")
    S.panel(14, 46, 410, 370, "Adducted forefoot, short first metatarsal"); foot(14, 30, False)
    S.panel(434, 46, 412, 370, "Lengthen the first metatarsal in a mini-frame"); foot(434, 8, True)
    S.text(645, 405, "Normal forefoot angle at 8.6 years: 90% (first ray) vs 15% (all five cut)", 11.5, 600, TEAL, "middle")
    return S.svg("First metatarsal lengthening for relapsed adduction", "Two foot outlines from above; the second shows the first metatarsal lengthened in a mini-frame.")
F["101-clubfoot-correction-in-the-older-child-and-adult"] = (f101, "In relapsed clubfoot the short first ray keeps pulling the forefoot into adduction. Lengthening the first metatarsal alone in a mini-frame corrected and held the forefoot far better than osteotomy of all five metatarsals in a series of 125 relapsed feet.", ["V1245"])

# ---------- Ch 11: regenerate watch ----------
def f11():
    S = SVG(880, 400, "g11")
    S.text(440, 30, "Watching the regenerate: a practical timeline", 18, 700, anchor="middle")
    S.add('<path d="M60,120 L840,120" stroke="#9fb2bd" stroke-width="4" stroke-linecap="round"/>')
    pts = [(80, "Day 0", "Low-energy", "corticotomy"), (200, "Days 5–7", "Latency ends;", "start distraction"),
           (330, "Day 10", "CRP: below 6 mg/L", "warns of poor bone"), (480, "Every 2 weeks", "Radiograph", "(± ultrasound)"),
           (640, "End of distraction", "Stiffness test", "(wire displacement)"), (800, "Removal", "Protect femur", "for 6 months")]
    for x, a, b, c in pts:
        col = RED if a == "Day 10" else TEAL
        S.add(f'<circle cx="{x}" cy="120" r="10" fill="{col}" stroke="#fff" stroke-width="3"/>')
        S.text(x, 92, a, 13, 700, anchor="middle"); S.text(x, 150, b, 12, anchor="middle"); S.text(x, 166, c, 12, anchor="middle")
    S.panel(40, 200, 400, 180, "Warning signs")
    S.lines(56, 244, ["• Thin, cystic or hour-glass regenerate", "• Low CRP on day 10", "• Skin pO2 below 35 mmHg (ischaemia)", "• Pain or nerve signs during distraction"], 12.5, 22)
    S.panel(460, 200, 380, 180, "Remedies, earliest first")
    S.lines(476, 244, ["1  Slow down or pause", "2  Compress 7–10 mm (accordion)", "3  Extra osteotomy or bone chips", "4  Re-osteotomy / fibular support"], 12.5, 22)
    return S.svg("Regenerate monitoring timeline", "Timeline from corticotomy to frame removal with checks, warning signs and remedies.")
F["011-regenerate-formation-and-maturation"] = (f11, "A practical timeline for watching the regenerate, built from the Kurgan papers cited in this section: a CRP check on day 10, regular imaging, an objective stiffness test before removal, and early, graded remedies when warning signs appear.", ["ARAN20", "NOV24", "SHCH15", "DOLG16"])

# ---------- Ch 155: radial club hand frame ----------
def f155():
    S = SVG(860, 450, "g155")
    S.text(430, 30, "Radial club hand: gradual distraction before centralisation", 18, 700, anchor="middle")
    S.panel(14, 46, 520, 390, "Two-ring frame, dorsal view")
    cx = 200
    S.add(f'<path d="M{cx-45},80 Q{cx-50},220 {cx-30},300 Q{cx-80},340 {cx-150},360 Q{cx-175},385 {cx-140},405 Q{cx-60},400 {cx},350 Q{cx+40},300 {cx+42},80 Z" fill="url(#g155skin)" stroke="#c4917a" stroke-width="1.5"/>')
    S.ring_back(cx, 160, 75)
    S.long_bone(cx + 10, 70, 300, 22, 1.5, top=True, bot=True)
    S.wire(cx - 71, 153, cx + 71, 167); S.wire(cx - 71, 167, cx + 71, 153)
    S.ring_front(cx, 160, 75)
    # hand ring (half-ring) with metacarpal wires
    S.add(f'<path d="M{cx-150},330 Q{cx-60},440 {cx+50},380" stroke="url(#g155steel)" stroke-width="8" fill="none"/>')
    S.wire(cx - 150, 345, cx - 10, 365); S.wire(cx - 140, 372, cx + 10, 358)
    # distractor rods radio-palmar
    S.rod(cx - 75, 165, 330); S.rod(cx + 75, 165, 370)
    S.arrow(cx - 100, 300, cx - 140, 340, "arr")
    S.label(cx + 10, 220, 330, 200, "ulna on its ring", size=12)
    S.label(cx - 60, 360, 330, 395, "metacarpal wires, hand ring", size=12)
    S.label(cx - 75, 250, 330, 280, "distractor on the radial side", size=12)
    S.panel(544, 46, 302, 390, "Plan by age")
    S.lines(560, 90, ["Under 3 years:", "distract the radial soft tissues", "first, then centralise."], 12.5, 18)
    S.lines(560, 170, ["Older children:", "add gradual ulnar lengthening."], 12.5, 18)
    S.lines(560, 240, ["37 limbs:", "radial deviation ~75° → ~6°,", "ulna lengthened by ~80%."], 12.5, 18, c=TEAL)
    return S.svg("Radial club hand distraction frame", "Forearm with an ulnar ring and a hand ring on metacarpal wires, connected by distractors on the radial side.")
F["155-congenital-upper-limb-deformities"] = (f155, "Gradual correction of radial club hand. A ring on the ulna and a hand ring on metacarpal wires are joined by distractors on the radial side, which stretch the contracted soft tissues before centralisation; in older children the ulna is lengthened as well.", ["HOSN16"])
