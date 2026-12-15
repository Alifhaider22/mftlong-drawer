"""Mftlong drawer: parametric Fusion 360 model (housing + drawer + divider).

Run through the Fusion MCP bridge, one stage per call:
    build('new')      new document + all user parameters
    build('housing')  housing component
    build('drawer')   drawer component
    build('divider')  divider component, joints, appearances
    build('pair')     a second housing joined at the side (slider joint along Z)
    build('check')    health, bounding boxes, interference, flex test

Housing (user photos 3.png/4.png, 2026-12-14): open underneath. Top plate with a front lip,
back wall, two side walls with windows, a crossbar across the bottom front, two drawer stops
under the top plate, and plain side joiners at the front and back corners (a flat plate on +X,
slotted jaws on -X that take the plate of the next unit). The drawer rides on the crossbar.

Axes (Z up): X = width, Y = depth (housing front face at Y=0, back at +Y, the drawer pulls
out toward -Y), Z = height (table at Z=0).
Every size is a user parameter (Modify > Change Parameters). Sketch dimensions and
extrude distances are expressions of those parameters, so the model regenerates.
Source of each default: docs/dimensions.md. PHOTO = read from the photos, ASSUMED = no
photo shows it, DERIVED = expression of other parameters.
"""
import adsk.core, adsk.fusion, math

app = adsk.core.Application.get()
ui = app.userInterface

# name, expression, unit, comment
PARAMS = [
    # ---------------- housing = blue case ----------------
    # Open underneath: roof (top plate), back wall, two windowed side walls, a bar across the bottom front.
    # MEASURED = caliper values from the user's measurement sheet, 2026-12-14.
    ('H_W', '146 mm', 'mm', 'Case width, side face to side face. MEASURED 156 over the two 5 mm tabs - 2 x 5 (M11)'),
    ('H_D', '220 mm', 'mm', 'Case depth, roof front edge to the back face. MEASURED (M11)'),
    ('H_OV', '13 mm', 'mm', 'Roof and front bottom bar reach this far ahead of the side walls; the drawer front sticks out between them. PHOTO 17-20 (left tab, measured 13 from the roof edge, sits at the wall front)'),
    ('H_H', '71.5 mm', 'mm', 'Case height, table to roof top. MEASURED (M11)'),
    ('H_TR', '2.5 mm', 'mm', 'Right (+X) wall thickness. MEASURED (M1)'),
    ('H_TL', '2.2 mm', 'mm', 'Left (-X) wall thickness. MEASURED (M1)'),
    ('H_TB', '2.2 mm', 'mm', 'Back wall thickness. MEASURED (M1)'),
    ('H_TP', '2 mm', 'mm', 'Roof thickness. MEASURED (M2)'),
    ('R_CASE', '4 mm', 'mm', 'Outer corner round of the case, seen from above. PHOTO 10/11.png'),
    ('R_WIN', '3 mm', 'mm', 'Window corner round. PHOTO 10/11.png'),
    ('H_IN_W', 'H_W - H_TR - H_TL', 'mm', 'DERIVED inside width'),
    ('X_C', '(H_TL - H_TR) / 2', 'mm', 'DERIVED centre of the inside in X (walls differ)'),
    # bar across the open bottom at the front
    ('XB_W', '15 mm', 'mm', 'Front bottom plate: roof front line to its straight back edge, just behind the side wall fronts (must be more than H_OV). PHOTO 4, not measured (M3)'),
    ('XB_T', '2 mm', 'mm', 'Front bottom bar thickness. MEASURED (M3)'),
    ('XB_R', '3.139 mm', 'mm', 'Front corners of the front bottom plate, seen from above (the plate on the table). User, Fusion version 14, 2026-12-15'),
    ('XB_BOW', '3 mm', 'mm', 'Front edge curve of the bottom plate and the roof: the middle is this much ahead of the corners. PHOTO 15/16 top view, 22'),
    # roof top (PHOTO 15/16.png, ruler; sizes from the photo, not calipered)
    ('RF_IN', '9.5 mm', 'mm', 'Roof top: side edge to the raised centre panel. PHOTO 15/16'),
    ('RF_INF', '16.5 mm', 'mm', 'Roof top: roof front edge to the centre panel and its front L ribs (case back to the rib front face = 203.5, user 2026-12-14); the ribs sit just behind the front bottom plate (XB_W) of a case stacked on top'),
    ('RF_INB', '3 mm', 'mm', 'Roof top: case back to the centre panel and the back face of its back L ribs. User 2026-12-14 (was 6 from photo 15)'),
    ('RF_STEP', '0.5 mm', 'mm', 'Roof top: centre panel raised above the border. ASSUMED'),
    ('LC_L', '12 mm', 'mm', 'Roof top: leg length of the L ribs at the 4 panel corners. PHOTO 15/16'),
    ('LC_W', '2 mm', 'mm', 'Roof top: L rib width. PHOTO'),
    ('LC_H', '1.5 mm', 'mm', 'Roof top: L rib height above the roof. ASSUMED (must stay under XB_T: the drawer above clears it)'),
    ('LOGO_W', '76 mm', 'mm', 'Logo plate length (across the case). PHOTO 15/16'),
    ('LOGO_H', '21 mm', 'mm', 'Logo plate width (front to back). PHOTO 15/16'),
    ('LOGO_Y', '32 mm', 'mm', 'Roof front edge to the logo plate. PHOTO 15/16'),
    ('LOGO_T', '0.3 mm', 'mm', 'Logo plate raised above the centre panel. ASSUMED'),
    ('LOGO_TXT', '7 mm', 'mm', 'Logo letter height (MFTLONG). The real letters are about 11 tall but narrower; 7 makes this font fill the same ~54 mm length. PHOTO'),
    ('LOGO_EMB', '9.5 mm', 'mm', 'Logo emblem ring diameter, left of the letters. PHOTO'),
    ('LOGO_REL', '0.4 mm', 'mm', 'Logo letters and emblem raised above the logo plate. ASSUMED'),
    ('GATE_D', '4 mm', 'mm', 'Small round dimple in the roof middle (moulding gate). PHOTO'),
    ('GATE_Y', '96 mm', 'mm', 'Roof front edge to the dimple centre. PHOTO 15/16'),
    # side windows
    ('WIN_N', '3', '', 'Windows per side. PHOTO'),
    ('WIN_L', '47 mm', 'mm', 'Window length along depth. MEASURED (M4)'),
    ('WIN_HT', '48 mm', 'mm', 'Window height. MEASURED (M4)'),
    ('WIN_POST', '14.5 mm', 'mm', 'Strip between windows. MEASURED (M4)'),
    ('WIN_Z0', '11.7 mm', 'mm', 'Window lower edge above the table. MEASURED (M4)'),
    ('WIN_P', 'WIN_L + WIN_POST', 'mm', 'DERIVED window pitch'),
    ('WIN_Y0', '15.5 mm', 'mm', 'Side wall front edge to the first window (the wall starts H_OV behind the roof front). MEASURED (M4)'),
    # side-by-side joint, both sides, full height from the table: a tab near the front, a plate near the back.
    # The left (-X) ones sit further forward, so two cases side by side have them next to each other.
    ('JN_OUT', '5 mm', 'mm', 'Back plate: how far it sticks out of the side face. MEASURED (M5)'),
    ('JN_T', '5 mm', 'mm', 'Back plate thickness (front to back). MEASURED (M5)'),
    ('JN_YB', '11 mm', 'mm', 'Case back face to the back face of the right (+X) plate. PHOTO 29/30 (ruler, top view), 2026-12-14'),
    ('JN_YBL', '5.5 mm', 'mm', 'Case back face to the back face of the left (-X) plate, almost at the corner: behind the right plate of the case beside it (0.5 gap), so the two lock. PHOTO 29 (ruler, top view), 2026-12-14'),
    ('JN_Z0', '0 mm', 'mm', 'Plate lower end above the table: down to the table (user)'),
    ('JN_HT', '68 mm', 'mm', 'Plate height. MEASURED (M5)'),
    ('TB_OUT', '5 mm', 'mm', 'Front tab: how far it sticks out of the side face. MEASURED (M5)'),
    ('TB_W', '7 mm', 'mm', 'Right (+X) front tab size front to back, slope included. MEASURED (M5)'),
    ('TB_WL', '6 mm', 'mm', 'Left (-X) front tab size front to back. MEASURED (M5)'),
    ('TB_Z0', '0 mm', 'mm', 'Front tab lower end above the table: down to the table (user)'),
    ('TB_HT', '68 mm', 'mm', 'Front tab height. MEASURED (M5)'),
    ('TB_Y', '18 mm', 'mm', 'Case front to the right tab front face. MEASURED (M5)'),
    ('TB_YL', '13 mm', 'mm', 'Case front to the left tab front face. MEASURED (M5)'),
    ('TB_CH', '3 mm', 'mm', 'Slope on the right tab, outer back corner. ASSUMED size (photo 6), slope side MEASURED (M5)'),
    ('JN_GAP', 'JN_OUT', 'mm', 'DERIVED side gap between two joined cases'),
    # stop blocks under the roof, near the front
    ('ST_L', '11 mm', 'mm', 'Stop block length, side to side. MEASURED (M6)'),
    ('ST_W', '3 mm', 'mm', 'Stop block size front to back. MEASURED (M6)'),
    ('ST_HT', '4 mm', 'mm', 'Stop block height down from the roof. MEASURED (M6)'),
    ('ST_X', '38 mm', 'mm', 'Middle of the case to the centre of each block. MEASURED (M6)'),
    ('ST_Y', 'H_OV + 4 mm', 'mm', 'Roof front edge to the block front edge: 4 behind the side wall fronts, just inside the opening and behind the drawer front. MEASURED 4 (M6), reference read from photo 23'),
    # ---------------- drawer = clear drawer ----------------
    ('FP_DROP', '2 mm', 'mm', 'Drawer front lower edge below the drawer underside. MEASURED (M8)'),
    ('D_Z0', 'XB_T + FP_DROP', 'mm', 'Drawer underside above the table: the drawer front stands on the bottom plate and hangs FP_DROP below the floor. PHOTO 23 (table to the lowest point of the drawer = 2, M3)'),
    ('D_W', '141 mm', 'mm', 'Drawer width over the top collar (the widest part; must fit the 141.3 inside of the case). MEASURED 141 (M11)'),
    ('D_H', '65 mm', 'mm', 'Drawer body height, underside to top edge. MEASURED (M11)'),
    ('D_LEN', '210 mm', 'mm', 'Drawer length over the collar: back collar to the front plate ends. MEASURED (M11)'),
    ('COL_OUT', '2 mm', 'mm', 'Top collar: how far it sticks out of the drawer walls (sides, back, front ends). User 2026-12-15'),
    ('COL_T', '2 mm', 'mm', 'Top collar thickness (height). User 2026-12-15'),
    ('FP_BOW', 'XB_BOW', 'mm', 'Middle front plate: its face curves forward this much in the middle, like the case front. PHOTO 27/28'),
    ('D_FRONT', '-XB_BOW', 'mm', 'Drawer front face ahead of the roof front middle when closed (negative = behind): level with the roof corners, about 3 behind the middle. PHOTO 23'),
    ('D_YB', 'D_LEN - D_FRONT', 'mm', 'DERIVED Y of the drawer back face when closed'),
    ('CLR_SIDE', '(H_IN_W - D_W) / 2', 'mm', 'DERIVED drawer to side wall clearance per side'),
    ('CLR_TOP', 'H_H - H_TP - D_Z0 - D_H', 'mm', 'DERIVED drawer top edge to roof clearance'),
    ('CLR_BACK', 'H_D - H_TB - D_YB', 'mm', 'DERIVED drawer back to back wall gap when closed'),
    ('D_T', '2 mm', 'mm', 'Drawer wall and floor thickness. MEASURED (M7)'),
    ('D_WI', 'D_W - 2 * (COL_OUT + D_T)', 'mm', 'DERIVED drawer inside width'),
    ('R_DR', '3 mm', 'mm', 'Drawer wall outer corner round, seen from above (the collar corners get R_DR + COL_OUT). PHOTO 12/13.png'),
    ('FP_Z0', 'D_Z0 - FP_DROP', 'mm', 'DERIVED drawer front lower edge above the table'),
    ('HP_W', '71 mm', 'mm', 'Finger hole inside width. MEASURED (M9)'),
    ('FP_W', 'HP_W + 2 * D_T', 'mm', 'Middle front plate width: over the finger pocket and its side walls; here the front is one plate, level with the collar face, from the table to the rim (no collar). PHOTO 2-5, user 2026-12-15'),
    ('HP_D', '32 mm', 'mm', 'Drawer front face to the finger hole back wall. MEASURED (M9)'),
    ('HP_Z0', '36 mm - D_Z0', 'mm', 'Finger pocket top (the ledge your fingers pull on) above the drawer underside; the pocket is open at the bottom of the front. MEASURED 36 from the table (M9), orientation PHOTO 25'),
    ('R_HP', '8 mm', 'mm', 'Finger hole scoop corner round, and the U cut in the drawer front. PHOTO 12/14.png'),
    # divider slots and divider
    ('DIV_N', '3', '', 'Divider slot positions. PHOTO IMG_0265'),
    ('DIV_FIRST', '59 mm', 'mm', 'First slot centre from drawer back face. PHOTO IMG_0265 (M10)'),
    ('DIV_P', '43.5 mm', 'mm', 'Slot pitch. PHOTO IMG_0265 (M10)'),
    ('DIV_T', '1.0 mm', 'mm', 'Divider plate thickness. PHOTO IMG_0276 (M10)'),
    ('DIV_CLR', '0.4 mm', 'mm', 'Slot gap minus divider thickness (total)'),
    ('RIB_T', '1.2 mm', 'mm', 'Slot rib thickness. ASSUMED (M10)'),
    ('RIB_D', '1.5 mm', 'mm', 'Slot rib height off the wall. ASSUMED (M10)'),
    ('DIV_HT', '55 mm', 'mm', 'Divider height. ASSUMED (M10)'),
    ('DIV_SIDE_CLR', '0.3 mm', 'mm', 'Divider end to drawer wall clearance per side'),
    ('DIV_SLOT', '1', '', 'Which slot the divider sits in (1 = nearest the back)'),
]

MM = 0.1  # Fusion internal unit is cm


def _design():
    return adsk.fusion.Design.cast(app.activeProduct)


def _mine():
    d = _design()
    if d is None or d.userParameters.itemByName('H_W') is None:
        raise RuntimeError('Active document is not the Mftlong drawer model')
    return d


def _val(d, expr):
    """Evaluate an expression in mm."""
    return d.unitsManager.evaluateExpression(expr, 'mm') / MM


def _vi(expr):
    return adsk.core.ValueInput.createByString(expr)


ANCHOR = 1000  # mm: sketch positions are dimensioned from fixed points about 1000 mm away


def _dim(sk, p, axis, expr, d):
    """Sketch x or y of point p = expr (signed, mm).
    Measured from a fixed anchor point far outside the part, so the distance never passes through
    zero and a parameter change can never flip a point to the wrong side (an origin dimension can).
    Each dimension gets its own anchor: Fusion rejects two equal dimensions from one point."""
    k = ANCHOR + sk.sketchDimensions.count + 1
    a = sk.sketchPoints.add(adsk.core.Point3D.create(-k * MM, -k * MM, 0))
    a.isFixed = True
    ori = (adsk.fusion.DimensionOrientations.HorizontalDimensionOrientation if axis == 'x'
           else adsk.fusion.DimensionOrientations.VerticalDimensionOrientation)
    g = p.geometry
    tp = adsk.core.Point3D.create(g.x + 0.5, g.y + 0.5, 0)
    dm = sk.sketchDimensions.addDistanceDimension(a, p, ori, tp)
    dm.parameter.expression = '(%s) + %d mm' % (expr, k)


def rect(sk, d, ex0, ey0, ex1, ey1):
    """Rectangle on an XY-type sketch with every edge tied to a parameter expression."""
    x0, y0, x1, y1 = (_val(d, e) * MM for e in (ex0, ey0, ex1, ey1))
    lines = sk.sketchCurves.sketchLines.addTwoPointRectangle(
        adsk.core.Point3D.create(x0, y0, 0), adsk.core.Point3D.create(x1, y1, 0))
    gc = sk.geometricConstraints
    for i in range(lines.count):  # with deferred compute Fusion adds no square-corner rules itself
        ln = lines.item(i)
        a0, b0 = ln.startSketchPoint.geometry, ln.endSketchPoint.geometry
        if abs(a0.y - b0.y) < 1e-9:
            gc.addHorizontal(ln)
        else:
            gc.addVertical(ln)
    pts = []
    for i in range(lines.count):
        sp = lines.item(i).startSketchPoint
        if all(sp != q for q in pts):
            pts.append(sp)

    def near(x, y):
        return min(pts, key=lambda p: (p.geometry.x - x) ** 2 + (p.geometry.y - y) ** 2)
    a, b = near(x0, y0), near(x1, y1)
    _dim(sk, a, 'x', ex0, d)
    _dim(sk, a, 'y', ey0, d)
    _dim(sk, b, 'x', ex1, d)
    _dim(sk, b, 'y', ey1, d)


def sketch_xy(comp, name):
    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.name = name
    sk.isComputeDeferred = True
    return sk


def profiles(sk):
    sk.isComputeDeferred = False
    oc = adsk.core.ObjectCollection.create()
    for p in sk.profiles:
        oc.add(p)
    return oc


def extrude(comp, prof, z0, dist, op, name, bodies=None):
    inp = comp.features.extrudeFeatures.createInput(prof, op)
    inp.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(_vi(dist)),
                         adsk.fusion.ExtentDirections.PositiveExtentDirection)
    if z0 is not None:
        inp.startExtent = adsk.fusion.OffsetStartDefinition.create(_vi(z0))
    if bodies is not None:
        inp.participantBodies = bodies
    f = comp.features.extrudeFeatures.add(inp)
    f.name = name
    return f


def rpattern(comp, feats, n1, d1, axis1, n2=None, d2=None, axis2=None, name='Pattern'):
    oc = adsk.core.ObjectCollection.create()
    for f in feats:
        oc.add(f)
    inp = comp.features.rectangularPatternFeatures.createInput(
        oc, axis1, _vi(n1), _vi(d1), adsk.fusion.PatternDistanceType.SpacingPatternDistanceType)
    if n2 is not None:
        inp.setDirectionTwo(axis2, _vi(n2), _vi(d2))
    f = comp.features.rectangularPatternFeatures.add(inp)
    f.name = name
    return f


def trapezoid_xz(comp, d, name, xr, zr_lo, zr_hi, xt, zt_lo, zt_hi):
    """Closed trapezoid on the XZ plane: root edge at X=xr, tip edge at X=xt (expressions)."""
    sk = comp.sketches.add(comp.xZConstructionPlane)
    sk.name = name
    P = lambda ex, ez: sk.modelToSketchSpace(
        adsk.core.Point3D.create(_val(d, ex) * MM, 0, _val(d, ez) * MM))
    A, B, C, D = P(xr, zr_lo), P(xr, zr_hi), P(xt, zt_hi), P(xt, zt_lo)
    L = sk.sketchCurves.sketchLines
    l1 = L.addByTwoPoints(A, B)
    l2 = L.addByTwoPoints(l1.endSketchPoint, C)
    l3 = L.addByTwoPoints(l2.endSketchPoint, D)
    l4 = L.addByTwoPoints(l3.endSketchPoint, l1.startSketchPoint)
    gc = sk.geometricConstraints
    gc.addVertical(l1)
    gc.addVertical(l3)
    # sketch x = model X; sketch y = model -Z on the XZ plane, so signs of z flip
    _dim(sk, l1.startSketchPoint, 'x', xr, d)
    _dim(sk, l1.startSketchPoint, 'y', '-(%s)' % zr_lo, d)
    _dim(sk, l1.endSketchPoint, 'y', '-(%s)' % zr_hi, d)
    _dim(sk, l3.endSketchPoint, 'x', xt, d)
    _dim(sk, l3.startSketchPoint, 'y', '-(%s)' % zt_hi, d)
    _dim(sk, l3.endSketchPoint, 'y', '-(%s)' % zt_lo, d)
    return sk


def lin_edges(body, axis, fixed, tol=1e-4):
    """Straight edges of body running along axis ('x','y','z') whose other coordinates equal fixed (mm values)."""
    out = []
    for e in body.edges:
        if e.geometry.curveType != adsk.core.Curve3DTypes.Line3DCurveType:
            continue
        a, b = e.startVertex.geometry, e.endVertex.geometry
        da = {'x': abs(a.x - b.x), 'y': abs(a.y - b.y), 'z': abs(a.z - b.z)}
        if da[axis] < tol or any(da[k] > tol for k in da if k != axis):
            continue
        if all(abs(getattr(a, k) - v * MM) < tol for k, v in fixed.items()):
            out.append(e)
    return out


def fillet(comp, edges, radius, name):
    oc = adsk.core.ObjectCollection.create()
    for e in edges:
        oc.add(e)
    fi = comp.features.filletFeatures.createInput()
    fi.edgeSetInputs.addConstantRadiusEdgeSet(oc, _vi(radius), False)
    f = comp.features.filletFeatures.add(fi)
    f.name = name
    return f


def bowed_outline(sk, d, y_back, xl='-H_W / 2', xr='H_W / 2', y_c='XB_BOW', x_m='0 mm', y_m='0 mm'):
    """Closed outline: front edge an arc (corners at y = y_c, middle at (x_m, y_m)), straight back
    edge at y_back, sides at x = xl / xr. Default: across the case width, corners at XB_BOW, middle
    at y = 0. Every point dimensioned."""
    V = lambda e: _val(d, e)
    Pt = lambda ex, ey: adsk.core.Point3D.create(V(ex) * MM, V(ey) * MM, 0)
    arc = sk.sketchCurves.sketchArcs.addByThreePoints(Pt(xl, y_c), Pt(x_m, y_m), Pt(xr, y_c))
    fl, fr = sorted((arc.startSketchPoint, arc.endSketchPoint), key=lambda q: q.geometry.x)
    mp = sk.sketchPoints.add(Pt(x_m, y_m))
    sk.geometricConstraints.addCoincident(mp, arc)
    L = sk.sketchCurves.sketchLines
    s1 = L.addByTwoPoints(fl, Pt(xl, y_back))
    s2 = L.addByTwoPoints(s1.endSketchPoint, Pt(xr, y_back))
    L.addByTwoPoints(s2.endSketchPoint, fr)
    for q, ex, ey in ((fl, xl, y_c), (fr, xr, y_c), (mp, x_m, y_m),
                      (s1.endSketchPoint, xl, y_back), (s2.endSketchPoint, xr, y_back)):
        _dim(sk, q, 'x', ex, d)
        _dim(sk, q, 'y', ey, d)


def new_component(d, name):
    occ = d.rootComponent.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    occ.component.name = name
    return occ


NEW = adsk.fusion.FeatureOperations.NewBodyFeatureOperation
JOIN = adsk.fusion.FeatureOperations.JoinFeatureOperation
CUT = adsk.fusion.FeatureOperations.CutFeatureOperation


# ------------------------------------------------------------------ stages
def stage_new():
    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    d = adsk.fusion.Design.cast(app.activeProduct)
    d.designType = adsk.fusion.DesignTypes.ParametricDesignType
    d.fusionUnitsManager.distanceDisplayUnits = adsk.fusion.DistanceUnits.MillimeterDistanceUnits
    for n, e, u, c in PARAMS:
        d.userParameters.add(n, _vi(e), u, c)
    print('params', d.userParameters.count)


def stage_reset():
    """Clear the ACTIVE Mftlong drawer document (the saved one) and load the parameters again, so the
    following stages rebuild into it and it can be saved as a new version (instead of stage_new)."""
    d = _mine()
    tl = d.timeline
    guard = 0
    while tl.count and guard < 500:  # deleting one item can take its dependents with it
        guard += 1
        ent = tl.item(tl.count - 1).entity
        if ent is None or not ent.isValid or not ent.deleteMe():
            tl.item(tl.count - 1).deleteMe(True)
    for o in list(d.rootComponent.occurrences):
        o.deleteMe()
    for k in reversed(range(d.userParameters.count)):
        d.userParameters.item(k).deleteMe()
    for n, e, u, c in PARAMS:
        d.userParameters.add(n, _vi(e), u, c)
    print('reset: timeline', tl.count, 'params', d.userParameters.count)


def stage_housing():
    d = _mine()
    occ = new_component(d, 'Housing')
    c = occ.component
    hw = '-H_W / 2'
    # 1 roof plate over the full depth, and the wall block starting H_OV behind the roof front
    sk = sketch_xy(c, 'Roof')
    bowed_outline(sk, d, 'H_D')  # front edge curves XB_BOW forward in the middle
    body = extrude(c, profiles(sk).item(0), 'H_H - H_TP', 'H_TP', NEW, 'Roof').bodies.item(0)
    body.name = 'Housing'
    V = lambda e: _val(d, e)
    sk = sketch_xy(c, 'Walls')
    rect(sk, d, hw, 'H_OV', 'H_W / 2', 'H_D')
    extrude(c, profiles(sk).item(0), None, 'H_H - H_TP', JOIN, 'Walls', [body])
    # rounded: the roof front corners and the back corners; the side wall front edges stay square
    fillet(c, [e for e in lin_edges(body, 'z', {}) if abs(abs(e.startVertex.geometry.x) - V('H_W / 2') * MM) < 1e-4
               and (e.startVertex.geometry.y < V('H_OV - 0.1 mm') * MM or abs(e.startVertex.geometry.y - V('H_D') * MM) < 1e-4)],
           'R_CASE', 'Case corners')
    # 2 cavity: open at the front and underneath, top plate left
    sk = sketch_xy(c, 'Cavity')
    rect(sk, d, '-H_W / 2 + H_TL', 'H_OV - 1 mm', 'H_W / 2 - H_TR', 'H_D - H_TB')
    extrude(c, profiles(sk).item(0), '-1 mm', 'H_H - H_TP + 1 mm', CUT, 'Cavity', [body])
    # 3 side windows, first one then a pattern along depth
    sk = sketch_xy(c, 'Window')
    rect(sk, d, '-H_W / 2 - 1 mm', 'H_OV + WIN_Y0', 'H_W / 2 + 1 mm', 'H_OV + WIN_Y0 + WIN_L')
    w = extrude(c, profiles(sk).item(0), 'WIN_Z0', 'WIN_HT', CUT, 'Window', [body])
    we = [e for y in (V('H_OV + WIN_Y0'), V('H_OV + WIN_Y0 + WIN_L')) for z in (V('WIN_Z0'), V('WIN_Z0 + WIN_HT'))
          for e in lin_edges(body, 'x', {'y': y, 'z': z})]
    wf = fillet(c, we, 'R_WIN', 'Window corners')
    rpattern(c, [w, wf], 'WIN_N', 'WIN_P', c.yConstructionAxis, name='Windows')
    # 5 front bottom plate: curved front edge under the roof's, straight back edge just behind the wall fronts
    sk = sketch_xy(c, 'Crossbar')
    bowed_outline(sk, d, 'XB_W')
    print('crossbar sketch fully constrained', sk.isFullyConstrained)
    extrude(c, profiles(sk).item(0), None, 'XB_T', JOIN, 'Front crossbar', [body])
    fillet(c, [e for e in lin_edges(body, 'z', {}) if abs(abs(e.startVertex.geometry.x) - V('H_W / 2') * MM) < 1e-4
               and abs(e.startVertex.geometry.y - V('XB_BOW') * MM) < 1e-4
               and max(e.startVertex.geometry.z, e.endVertex.geometry.z) < V('XB_T + 0.1 mm') * MM],
           'XB_R', 'Bottom plate corners')
    # 6 drawer stops under the top plate (pair, patterned across)
    sk = sketch_xy(c, 'Stop')
    rect(sk, d, '-ST_X - ST_L / 2', 'ST_Y', '-ST_X + ST_L / 2', 'ST_Y + ST_W')
    st = extrude(c, profiles(sk).item(0), 'H_H - H_TP - ST_HT', 'ST_HT', JOIN, 'Stop', [body])
    rpattern(c, [st], '2', '2 * ST_X', c.xConstructionAxis, name='Stops')
    # 7 side joint: +X back plate and front tab
    def block(name, x0, y0, x1, y1, z0, ht):
        sk = sketch_xy(c, name)
        rect(sk, d, x0, y0, x1, y1)
        return extrude(c, profiles(sk).item(0), z0, ht, JOIN, name, [body])
    block('Back plate R', 'H_W / 2 - 0.5 mm', 'H_D - JN_YB - JN_T', 'H_W / 2 + JN_OUT', 'H_D - JN_YB', 'JN_Z0', 'JN_HT')
    tab = block('Front tab R', 'H_W / 2 - 0.5 mm', 'TB_Y', 'H_W / 2 + TB_OUT', 'TB_Y + TB_W', 'TB_Z0', 'TB_HT')
    # 8 left (-X) plate and tab, measured positions
    block('Back plate L', '-H_W / 2 - JN_OUT', 'H_D - JN_YBL - JN_T', '-H_W / 2 + 0.5 mm', 'H_D - JN_YBL', 'JN_Z0', 'JN_HT')
    block('Front tab L', '-H_W / 2 - TB_OUT', 'TB_YL', '-H_W / 2 + 0.5 mm', 'TB_YL + TB_WL', 'TB_Z0', 'TB_HT')
    # 9 slope on the right tab: chamfer its outer back vertical edge
    xo, yb = _val(d, 'H_W / 2 + TB_OUT') * MM, _val(d, 'TB_Y + TB_W') * MM
    edge = next(e for e in body.edges
                if abs(e.startVertex.geometry.x - xo) < 1e-4 and abs(e.endVertex.geometry.x - xo) < 1e-4
                and abs(e.startVertex.geometry.y - yb) < 1e-4 and abs(e.endVertex.geometry.y - yb) < 1e-4)
    oc = adsk.core.ObjectCollection.create(); oc.add(edge)
    ci = c.features.chamferFeatures.createInput2()
    ci.chamferEdgeSets.addEqualDistanceChamferEdgeSet(oc, _vi('TB_CH'), False)
    c.features.chamferFeatures.add(ci).name = 'Right tab slope'
    roof_top(d, c, body)
    bb = body.boundingBox
    print('housing bbox mm', [round(v / MM, 2) for v in
                              (bb.minPoint.x, bb.minPoint.y, bb.minPoint.z, bb.maxPoint.x, bb.maxPoint.y, bb.maxPoint.z)])


def roof_top(d, c, body):
    """Roof top details from photos 15/16: raised centre panel, 4 L ribs, logo plate with raised
    MFTLONG letters and emblem (reads from the front), and the small dimple in the middle."""
    V = lambda e: _val(d, e)
    xl, xr = '-H_W / 2 + RF_IN', 'H_W / 2 - RF_IN'
    yf, yb = 'RF_INF', 'H_D - RF_INB'
    zp = 'H_H + RF_STEP'  # top of the centre panel
    sk = sketch_xy(c, 'Roof panel')
    rect(sk, d, xl, yf, xr, yb)
    extrude(c, profiles(sk).item(0), 'H_H', 'RF_STEP', JOIN, 'Roof panel', [body])
    # L ribs: one sketch per rib, two rectangles each (a leg along X and a leg along Y)
    for nm, sx, sy in (('L rib front left', 1, 1), ('L rib front right', -1, 1), ('L rib back left', 1, -1), ('L rib back right', -1, -1)):
        x0 = xl if sx > 0 else xr
        y0 = yf if sy > 0 else yb
        xa = '%s %s LC_L' % (x0, '+' if sx > 0 else '-')
        xw = '%s %s LC_W' % (x0, '+' if sx > 0 else '-')
        ya = '%s %s LC_L' % (y0, '+' if sy > 0 else '-')
        yw = '%s %s LC_W' % (y0, '+' if sy > 0 else '-')
        for k, (a0, b0, a1, b1) in enumerate(((x0, y0, xa, yw), (x0, yw, xw, ya))):
            sk = sketch_xy(c, '%s %d' % (nm, k + 1))
            rect(sk, d, a0, b0, a1, b1)
            extrude(c, profiles(sk).item(0), zp, 'LC_H - RF_STEP', JOIN, '%s %d' % (nm, k + 1), [body])
    # logo plate
    sk = sketch_xy(c, 'Logo plate')
    rect(sk, d, '-LOGO_W / 2', 'LOGO_Y', 'LOGO_W / 2', 'LOGO_Y + LOGO_H')
    extrude(c, profiles(sk).item(0), zp, 'LOGO_T', JOIN, 'Logo plate', [body])
    zl = zp + ' + LOGO_T'
    # emblem ring at the reading-left end, with a small (R) below it
    sk = sketch_xy(c, 'Logo emblem')
    cx, cy = '-LOGO_W / 2 + LOGO_H / 2 - 1 mm', 'LOGO_Y + LOGO_H / 2 + 1.5 mm'
    P = lambda ex, ey: adsk.core.Point3D.create(V(ex) * MM, V(ey) * MM, 0)
    for dia in ('LOGO_EMB', 'LOGO_EMB - 1.6 mm'):
        circ = sk.sketchCurves.sketchCircles.addByCenterRadius(P(cx, cy), V(dia) / 2 * MM)
        _dim(sk, circ.centerSketchPoint, 'x', cx, d)
        _dim(sk, circ.centerSketchPoint, 'y', cy, d)
        g0 = circ.centerSketchPoint.geometry
        sk.sketchDimensions.addDiameterDimension(circ, adsk.core.Point3D.create(g0.x + 1, g0.y + 1, 0)).parameter.expression = dia
    profiles(sk)
    ring = [q for q in sk.profiles if q.profileLoops.count == 2][0]
    extrude(c, ring, zl, 'LOGO_REL', JOIN, 'Logo emblem', [body])

    def text(name, s, h, x0, y0, x1, y1):
        sk = sketch_xy(c, name)
        ti = sk.sketchTexts.createInput2(s, V(h) * MM)
        ti.setAsMultiLine(P(x0, y0), P(x1, y1), adsk.core.HorizontalAlignments.CenterHorizontalAlignment,
                          adsk.core.VerticalAlignments.MiddleVerticalAlignment, 0)
        ti.fontName = 'Times New Roman'
        ti.textStyle = adsk.fusion.TextStyles.TextStyleBold
        t = sk.sketchTexts.add(ti)
        sk.isComputeDeferred = False
        # tie the text box corners to the parameters, so the letters follow the logo plate
        box = t.definition.rectangleLines
        # the box keeps its own square corners; one horizontal edge stops it turning
        sk.geometricConstraints.addHorizontal(next(ln for ln in box if abs(
            ln.startSketchPoint.geometry.y - ln.endSketchPoint.geometry.y) < 1e-9))
        pts = []
        for ln in box:
            for q in (ln.startSketchPoint, ln.endSketchPoint):
                if all(q != r for r in pts):
                    pts.append(q)
        for ex, ey in ((x0, y0), (x1, y1)):
            gx, gy = V(ex) * MM, V(ey) * MM
            q = min(pts, key=lambda r: (r.geometry.x - gx) ** 2 + (r.geometry.y - gy) ** 2)
            _dim(sk, q, 'x', ex, d)
            _dim(sk, q, 'y', ey, d)
        return extrude(c, t, zl, 'LOGO_REL', JOIN, name, [body])
    text('Logo text', 'MFTLONG', 'LOGO_TXT', '-LOGO_W / 2 + LOGO_H - 1 mm', 'LOGO_Y + 1 mm', 'LOGO_W / 2 - 1.5 mm', 'LOGO_Y + LOGO_H - 1 mm')
    text('Logo R mark', '\u00ae', '2.2 mm', cx + ' - 2 mm', 'LOGO_Y + 0.6 mm', cx + ' + 2 mm', 'LOGO_Y + 3.6 mm')
    # dimple
    sk = sketch_xy(c, 'Roof dimple')
    circ = sk.sketchCurves.sketchCircles.addByCenterRadius(P('0 mm', 'GATE_Y'), V('GATE_D') / 2 * MM)
    _dim(sk, circ.centerSketchPoint, 'x', '0 mm', d)
    _dim(sk, circ.centerSketchPoint, 'y', 'GATE_Y', d)
    g0 = circ.centerSketchPoint.geometry
    sk.sketchDimensions.addDiameterDimension(circ, adsk.core.Point3D.create(g0.x + 1, g0.y + 1, 0)).parameter.expression = 'GATE_D'
    extrude(c, profiles(sk).item(0), zp + ' - 0.4 mm', '1 mm', CUT, 'Roof dimple', [body])


def stage_drawer():
    d = _mine()
    occ = new_component(d, 'Drawer')
    c = occ.component
    xl, xr = 'X_C - D_W / 2', 'X_C + D_W / 2'  # over the collar
    yf = 'D_YB - D_LEN'  # front face of the collar and of the middle plate ends
    bl, br = xl + ' + COL_OUT', xr + ' - COL_OUT'  # body walls, outside
    yfb, ybb = yf + ' + COL_OUT', 'D_YB - COL_OUT'
    V = lambda e: _val(d, e)
    # 1 body box: the walls sit COL_OUT inside the collar outline
    sk = sketch_xy(c, 'Body')
    rect(sk, d, bl, yfb, br, ybb)
    body = extrude(c, profiles(sk).item(0), 'D_Z0', 'D_H', NEW, 'Body box').bodies.item(0)
    body.name = 'Drawer'
    # 2 middle front plate block: over the finger pocket the front comes forward to the collar face and
    #   curves FP_BOW more in the middle; from the table (FP_Z0) to the rim. After the shell it is one
    #   D_T plate, and the pocket cut leaves a thin leg each side down to the table (PHOTO 2-5, 7).
    sk = sketch_xy(c, 'Front plate')
    bowed_outline(sk, d, yfb, 'X_C - FP_W / 2', 'X_C + FP_W / 2', yf, 'X_C', yf + ' - FP_BOW')
    print('front plate sketch fully constrained', sk.isFullyConstrained)
    extrude(c, profiles(sk).item(0), 'FP_Z0', 'D_Z0 + D_H - FP_Z0', JOIN, 'Front plate', [body])
    xb = (V(bl) * MM, V(br) * MM)
    yb2 = (V(yfb) * MM, V(ybb) * MM)
    corner = lambda e: (min(abs(e.startVertex.geometry.x - x) for x in xb) < 1e-4
                        and min(abs(e.startVertex.geometry.y - y) for y in yb2) < 1e-4)
    fillet(c, [e for e in lin_edges(body, 'z', {}) if corner(e)], 'R_DR', 'Drawer corners')
    # 3 finger pocket: open to the front and underneath, up to the ledge at HP_Z0; it also cuts the
    #   U opening in the middle plate. Its top edges rounded R_HP; after the shell a hollow hump (PHOTO 25).
    sk = sketch_xy(c, 'Handle pocket')
    rect(sk, d, 'X_C - HP_W / 2', yf + ' - FP_BOW - 1 mm', 'X_C + HP_W / 2', yf + ' + HP_D')
    extrude(c, profiles(sk).item(0), 'FP_Z0 - 1 mm', 'D_Z0 + HP_Z0 - FP_Z0 + 1 mm', CUT, 'Handle pocket', [body])
    zf, yb = V('D_Z0 + HP_Z0'), V(yf + ' + HP_D')
    xs = (V('X_C - HP_W / 2'), V('X_C + HP_W / 2'))
    pe = [e for x in xs for e in lin_edges(body, 'y', {'x': x, 'z': zf})]
    pe += [e for x in xs for e in lin_edges(body, 'z', {'x': x, 'y': yb})]
    pe += lin_edges(body, 'x', {'y': yb, 'z': zf})
    fillet(c, pe, 'R_HP', 'Finger hole scoop')
    # 4 shell, open top
    top = max((f for f in body.faces if f.geometry.surfaceType == adsk.core.SurfaceTypes.PlaneSurfaceType
               and f.evaluator.getNormalAtPoint(f.pointOnFace)[1].z > 0.99),
              key=lambda f: (round(f.pointOnFace.z, 4), f.area))
    oc = adsk.core.ObjectCollection.create(); oc.add(top)
    si = c.features.shellFeatures.createInput(oc, False)
    si.insideThickness = _vi('D_T')
    c.features.shellFeatures.add(si).name = 'Shell'
    # the shell curves the plate's back face too; fill it back to a straight back face at D_T behind
    #   the plate ends (PHOTO 27/28), from the finger ledge to the rim
    sk = sketch_xy(c, 'Front plate fill')
    bowed_outline(sk, d, yf + ' + D_T', 'X_C - FP_W / 2', 'X_C + FP_W / 2', yf, 'X_C', yf + ' - FP_BOW')
    extrude(c, profiles(sk).item(0), 'D_Z0 + HP_Z0', 'D_H - HP_Z0', JOIN, 'Front plate fill', [body])
    # 5 top collar: COL_OUT out, COL_T thick, round the sides, the back and the front ends;
    #   none over the middle plate (there the plate is the whole front)
    sk = sketch_xy(c, 'Collar')
    rect(sk, d, xl, yf, xr, 'D_YB')
    rect(sk, d, 'X_C - D_WI / 2', yfb + ' + D_T', 'X_C + D_WI / 2', ybb + ' - D_T')
    ring = min(profiles(sk), key=lambda q: q.areaProperties().area)
    extrude(c, ring, 'D_Z0 + D_H - COL_T', 'COL_T', JOIN, 'Collar', [body])
    sk = sketch_xy(c, 'Collar gap')
    rect(sk, d, 'X_C - FP_W / 2 + D_T', yf + ' + D_T', 'X_C + FP_W / 2 - D_T', yfb + ' + D_T')
    extrude(c, profiles(sk).item(0), 'D_Z0 + D_H - COL_T', 'COL_T + 1 mm', CUT, 'Collar gap', [body])
    cx, cy = (V(xl) * MM, V(xr) * MM), (V(yf) * MM, V('D_YB') * MM)
    ce = [e for e in lin_edges(body, 'z', {}) if min(abs(e.startVertex.geometry.x - x) for x in cx) < 1e-4
          and min(abs(e.startVertex.geometry.y - y) for y in cy) < 1e-4]
    print('collar corner edges', len(ce))
    fillet(c, ce, 'R_DR + COL_OUT', 'Collar corners')
    # 6 divider slots: a rib block on each wall at the front-most slot, the slot gap cut
    #   through both blocks, then all three patterned toward the back.
    #   (Two rectangles that share a line in one sketch over-constrain, so one sketch each.)
    yc = '(D_YB - DIV_FIRST - (DIV_N - 1) * DIV_P)'
    half = '((DIV_T + DIV_CLR) / 2 + RIB_T)'
    feats = []
    for nm, x0, x1 in (('Rib block L', 'X_C - D_WI / 2', 'X_C - D_WI / 2 + RIB_D'),
                       ('Rib block R', 'X_C + D_WI / 2 - RIB_D', 'X_C + D_WI / 2')):
        sk = sketch_xy(c, nm)
        rect(sk, d, x0, yc + ' - ' + half, x1, yc + ' + ' + half)
        feats.append(extrude(c, profiles(sk).item(0), 'D_Z0 + D_T', 'D_H - D_T', JOIN, nm, [body]))
    sk = sketch_xy(c, 'Slot gap')
    rect(sk, d, 'X_C - D_WI / 2', yc + ' - (DIV_T + DIV_CLR) / 2',
         'X_C + D_WI / 2', yc + ' + (DIV_T + DIV_CLR) / 2')
    feats.append(extrude(c, profiles(sk).item(0), 'D_Z0 + D_T', 'D_H', CUT, 'Slot gap', [body]))
    rpattern(c, feats, 'DIV_N', 'DIV_P', c.yConstructionAxis, name='Divider slots')
    bb = body.boundingBox
    print('drawer bbox mm', [round(v / MM, 2) for v in
                             (bb.minPoint.x, bb.minPoint.y, bb.minPoint.z, bb.maxPoint.x, bb.maxPoint.y, bb.maxPoint.z)])


def stage_divider():
    d = _mine()
    root = d.rootComponent
    occ = new_component(d, 'Divider')
    c = occ.component
    yc = '(D_YB - DIV_FIRST - (DIV_SLOT - 1) * DIV_P)'
    sk = sketch_xy(c, 'Divider')
    rect(sk, d, 'X_C - D_WI / 2 + DIV_SIDE_CLR', yc + ' - DIV_T / 2',
         'X_C + D_WI / 2 - DIV_SIDE_CLR', yc + ' + DIV_T / 2')
    b = extrude(c, profiles(sk).item(0), 'D_Z0 + D_T', 'DIV_HT', NEW, 'Divider').bodies.item(0)
    b.name = 'Divider'

    occs = {o.component.name: o for o in root.occurrences}
    hous, drw, div = occs['Housing'], occs['Drawer'], occs['Divider']
    hous.isGrounded = True
    # drawer slides in and out of the housing along Y
    pt = drw.component.originConstructionPoint.createForAssemblyContext(drw)
    ji = root.asBuiltJoints.createInput(drw, hous, adsk.fusion.JointGeometry.createByPoint(pt))
    ji.setAsSliderJointMotion(adsk.fusion.JointDirections.YAxisJointDirection)
    j = root.asBuiltJoints.add(ji)
    j.name = 'Drawer slide'
    lim = j.jointMotion.slideLimits
    lim.isMinimumValueEnabled = True
    # pull-out limit: the drawer back wall reaches the stops (number, Fusion limits take no expression)
    travel = _val(d, 'D_YB - COL_OUT - D_T - ST_Y - ST_W') - 0.5
    lim.minimumValue = -travel * MM
    print('slide limit mm', round(travel, 2))
    lim.isMaximumValueEnabled = True
    lim.maximumValue = 0.0
    # divider moves with the drawer
    ji = root.asBuiltJoints.createInput(div, drw, None)
    ji.setAsRigidJointMotion()
    root.asBuiltJoints.add(ji).name = 'Divider in slot'

    stage_look()


def stage_pair():
    """A second housing beside this one on +X, plates face to face (rigid joint). Test only."""
    d = _mine()
    root = d.rootComponent
    hous = next(o for o in root.occurrences if o.component.name == 'Housing')
    c = hous.component
    sk = c.sketches.add(c.xYConstructionPlane)
    sk.name = 'Join points'
    pa = sk.sketchPoints.add(adsk.core.Point3D.create(_val(d, 'H_W / 2 + JN_GAP') * MM, 0, 0))
    pb = sk.sketchPoints.add(adsk.core.Point3D.create(_val(d, '-H_W / 2') * MM, 0, 0))
    for pt, ex in ((pa, 'H_W / 2 + JN_GAP'), (pb, '-H_W / 2')):
        _dim(sk, pt, 'x', ex, d)
        _dim(sk, pt, 'y', '0 mm', d)
    m = adsk.core.Matrix3D.create()
    m.translation = adsk.core.Vector3D.create(_val(d, 'H_W + JN_GAP') * MM, 0, 0)
    nb = root.occurrences.addExistingComponent(c, m)
    ga = adsk.fusion.JointGeometry.createByPoint(pa.createForAssemblyContext(hous))
    gb = adsk.fusion.JointGeometry.createByPoint(pb.createForAssemblyContext(nb))
    ji = root.joints.createInput(gb, ga)
    ji.setAsRigidJointMotion()
    j = root.joints.add(ji)
    j.name = 'Side join'
    print('neighbour', nb.name)


def stage_look():
    """Blue for the housing, clear for the drawer and divider (looks only)."""
    d = _mine()
    lib = next((l for l in app.materialLibraries if 'Appearance' in l.name), None)

    def appear(words):
        if lib is None:
            return None
        names = [lib.appearances.item(i).name for i in range(lib.appearances.count)]
        for w in words:
            for n in names:
                if all(k in n.lower() for k in w):
                    a = next((x for x in d.appearances if x.name == n), None)
                    return a or d.appearances.addByCopy(lib.appearances.item(names.index(n)), n)
        return None
    blue = appear([('plastic', 'blue'), ('blue',)])
    clear = appear([('plastic', 'transparent'), ('plastic', 'clear'), ('glass', 'clear'), ('clear',)])
    for o in d.rootComponent.occurrences:
        a = blue if o.component.name == 'Housing' else clear
        if a:
            for bd in o.component.bRepBodies:
                bd.appearance = a
    print('appearances', blue.name if blue else None, clear.name if clear else None)


def _report(d):
    bad = []
    tl = d.timeline
    for i in range(tl.count):
        it = tl.item(i)
        if it.healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState:
            bad.append((it.name, it.errorOrWarningMessage))
    out = {}
    for o in d.rootComponent.occurrences:
        for b in o.component.bRepBodies:
            bb = b.boundingBox
            out[b.name] = (round(b.volume * 1000, 1),  # mm3
                           [round(v / MM, 2) for v in (bb.minPoint.x, bb.minPoint.y, bb.minPoint.z,
                                                       bb.maxPoint.x, bb.maxPoint.y, bb.maxPoint.z)])
    return bad, out


def _interference(d):
    bodies = adsk.core.ObjectCollection.create()
    for o in d.rootComponent.occurrences:
        for b in o.bRepBodies:
            bodies.add(b)
    ii = d.createInterferenceInput(bodies)
    res = d.analyzeInterference(ii)
    out = [(r.entityOne.name, r.entityTwo.name, round(r.interferenceBody.volume * 1000, 3)) for r in res]
    return [o for o in out if o[2] > 0.01]


def stage_check():
    d = _mine()
    bad, out = _report(d)
    print('unhealthy', bad)
    for k, v in out.items():
        print(k, v)
    print('interference closed', _interference(d))
    # slide the drawer out along its joint and check the path
    j = d.rootComponent.asBuiltJoints.itemByName('Drawer slide')
    travel = _val(d, 'D_YB - COL_OUT - D_T - ST_Y - ST_W')
    for mm in (-50, -100, -150, -(travel - 0.5)):
        j.jointMotion.slideValue = mm * MM
        print('interference drawer out', round(mm, 1), 'mm', _interference(d))
    j.jointMotion.slideValue = 0.0
    lim = j.jointMotion.slideLimits
    lim.isMinimumValueEnabled = False
    j.jointMotion.slideValue = -(travel + 2) * MM
    print('positive control: drawer 2 mm past the stops hits them', _interference(d))
    lim.isMinimumValueEnabled = True
    j.jointMotion.slideValue = 0.0
    # flex test: change parameters one by one and back
    for name, test in (('H_W', '150 mm'), ('H_H', '80 mm'), ('H_D', '230 mm'), ('D_FRONT', '10 mm'),
                       ('WIN_N', '4'), ('DIV_N', '2'), ('JN_OUT', '7 mm'), ('XB_T', '1.5 mm'), ('ST_X', '30 mm'), ('HP_W', '60 mm'),
                       ('R_CASE', '6 mm'), ('R_WIN', '5 mm'), ('XB_BOW', '5 mm'), ('H_OV', '10 mm'), ('XB_W', '18 mm'), ('R_DR', '5 mm'), ('R_HP', '5 mm'), ('FP_BOW', '5 mm'),
                       ('COL_OUT', '3 mm'), ('COL_T', '3 mm')):
        p = d.userParameters.itemByName(name)
        old = p.expression
        p.expression = test
        b1, _ = _report(d)
        intf = _interference(d)
        p.expression = old
        b2, o2 = _report(d)
        print('flex', name, old, '->', test, 'unhealthy', len(b1), 'interf', intf, 'restored ok', len(b2) == 0 and o2 == out)
    # positive control: drawer front pushed back flat against the case front runs into the curved bar
    p = d.userParameters.itemByName('FP_DROP')
    old = p.expression
    p.expression = '3 mm'
    intf = _interference(d)
    p.expression = old
    b2, o2 = _report(d)
    print('positive control: drawer front 1 mm into the bottom plate', intf, 'restored ok', len(b2) == 0 and o2 == out)
    p = d.userParameters.itemByName('ST_Y')
    old = p.expression
    p.expression = '4 mm'
    intf = _interference(d)
    p.expression = old
    b2, o2 = _report(d)
    print('positive control: stop blocks 4 from the roof front go through the drawer front', intf, 'restored ok', len(b2) == 0 and o2 == out)
    # stacking: a second case and drawer sitting on the roof must clear the roof ribs and the logo
    root = d.rootComponent
    comps = {c.name: c for c in d.allComponents}
    m = adsk.core.Matrix3D.create()
    m.translation = adsk.core.Vector3D.create(0, 0, _val(d, 'H_H') * MM)
    added = [root.occurrences.addExistingComponent(comps[n], m) for n in ('Housing', 'Drawer')]

    def stack_hits():
        bodies = adsk.core.ObjectCollection.create()
        for o in root.occurrences:
            if o.component.name in ('Housing', 'Drawer') and o.name != 'Housing:2' or o in added:
                for b in o.bRepBodies:
                    bodies.add(b)
        res = d.analyzeInterference(d.createInterferenceInput(bodies))
        return [round(r.interferenceBody.volume * 1000, 2) for r in res if r.interferenceBody.volume * 1000 > 0.01]
    print('stacked case + drawer on the roof', stack_hits())
    for name, test in (('LC_H', '4.5 mm'), ('RF_INF', 'XB_W - 2 mm')):
        p = d.userParameters.itemByName(name)
        old = p.expression
        p.expression = test
        print('positive control: stack with', name, '=', test, stack_hits())
        p.expression = old
    for o in added:
        o.deleteMe()


def build(stage):
    {'new': stage_new, 'reset': stage_reset, 'housing': stage_housing, 'drawer': stage_drawer,
     'divider': stage_divider, 'pair': stage_pair, 'look': stage_look, 'check': stage_check}[stage]()
