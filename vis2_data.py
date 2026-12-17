"""Practice inspection line of the Vision AI internship, Level 2 (CareerByteCode). Plain Python 3, nothing to install, offline.
Level 1 taught the camera to tell good products from bad ones. Level 2 RUNS the inspection line: check the labels two people
gave, find the defect in a picture, match boxes, remove duplicate boxes, pick the threshold that costs the least money, stay
right when the lamp changes, make the scores honest (calibration), and notice when the lamp slowly gets darker (drift).
A picture is 24 x 24 numbers (0 = black, 255 = white), a list of rows. save_pgm() writes a .pgm file any viewer opens.
A box is (x0, y0, x1, y1) with x1 and y1 INSIDE the box, so a box of one pixel is (x, y, x, y)."""
import math
import random

SHOPS = [("Anna Bakery", "Chennai", "bakery", "cookie"), ("Kumar Mobiles", "Madurai", "phone shop", "phone button"),
         ("Green Leaf Cafe", "Bengaluru", "cafe", "tea coaster"), ("Sri Textiles", "Coimbatore", "clothes shop", "shirt button"),
         ("Book Nook", "Pune", "book shop", "book sticker"), ("Fresh Mart", "Hyderabad", "grocery", "orange"),
         ("Spark Electricals", "Kochi", "electrical shop", "bulb cap"), ("Glow Salon", "Mumbai", "salon", "cream jar lid"),
         ("Fit Zone", "Delhi", "gym", "weight plate"), ("Paws Pet Store", "Jaipur", "pet shop", "pet bowl"),
         ("Toy Planet", "Lucknow", "toy shop", "toy wheel"), ("Sweet Spot", "Kolkata", "sweet shop", "candy"),
         ("Print Hub", "Ahmedabad", "print shop", "ink cap"), ("Cycle World", "Mysuru", "cycle shop", "bike bell"),
         ("Herbal Care", "Trichy", "pharmacy", "herbal tablet"), ("Pizza Corner", "Chandigarh", "pizza shop", "pizza base"),
         ("Shoe Box", "Indore", "shoe shop", "shoe eyelet"), ("Craft Studio", "Goa", "art shop", "clay coin"),
         ("Tech Fix", "Vizag", "laptop repair", "screw head"), ("Flower Bay", "Puducherry", "florist", "flower pot")]
KINDS = ["ok", "spot", "crack", "chip", "small"]
KIND_TEXT = {"ok": "good product", "spot": "a dark spot on the product", "crack": "a thin dark crack across the product",
             "chip": "a piece of the edge is missing", "small": "the product is too small"}
W = 24
DAYS = 12          # days of line pictures for the lamp check


def shop(s):
    s = max(1, min(20, int(s))); n, c, k, p = SHOPS[s - 1]; r = random.Random(9300 + s)
    return {"set": s, "biz": n, "city": c, "kind": k, "product": p, "light": r.choice([170, 185, 200, 215, 230]),
            "noise": r.choice([4, 6, 8]), "miss_cost": r.choice([300, 400, 500, 600]), "reject_cost": r.choice([20, 30, 40]),
            "drift_day": r.choice([5, 6, 7, 8])}


def image(s, kind, k, light=None, noise=None, defect=True):
    """Picture number k of one kind for set s. light = brightness of the lamp (default: the set's own)."""
    A = shop(s); r = random.Random(s * 100019 + KINDS.index(kind) * 1013 + k); L = A["light"] if light is None else light
    N = A["noise"] if noise is None else noise
    bg = L * 0.30; cx = 11.5 + r.uniform(-1.2, 1.2); cy = 11.5 + r.uniform(-1.2, 1.2); R = 5.0 if kind == "small" else 8.0
    img = [[bg for _ in range(W)] for _ in range(W)]
    for y in range(W):
        for x in range(W):
            if math.hypot(x - cx, y - cy) <= R:
                img[y][x] = L * 0.92
    if defect and kind == "spot":
        a = r.uniform(0, 2 * math.pi); d = r.uniform(1.5, 3.5); sx, sy = cx + d * math.cos(a), cy + d * math.sin(a)
        for y in range(W):
            for x in range(W):
                if math.hypot(x - sx, y - sy) <= 2.0:
                    img[y][x] = bg
    if defect and kind == "crack":
        a = r.choice([0, 45, 90, 135]) * math.pi / 180; dx, dy = math.cos(a), math.sin(a); ox, oy = r.uniform(-1, 1), r.uniform(-1, 1)
        for t in range(-4, 5):
            img[int(round(cy + oy + t * dy))][int(round(cx + ox + t * dx))] = bg
    if defect and kind == "chip":
        a0 = r.uniform(0, 2 * math.pi)
        for y in range(W):
            for x in range(W):
                d = math.hypot(x - cx, y - cy); a = math.atan2(y - cy, x - cx)
                if 3.5 < d <= R + 0.5 and abs((a - a0 + math.pi) % (2 * math.pi) - math.pi) < 0.75:
                    img[y][x] = bg
    return [[max(0, min(255, int(round(v + (r.gauss(0, N) if N else 0))))) for v in row] for row in img]


def truth_box(s, kind, k):
    """Where the defect really is: (x0, y0, x1, y1) of the pixels the defect made dark, or None."""
    if kind in ("ok", "small"):
        return None
    a = image(s, kind, k, noise=0); b = image(s, kind, k, noise=0, defect=False)
    pts = [(x, y) for y in range(W) for x in range(W) if b[y][x] > a[y][x] + 20]
    return (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)) if pts else None


PARTS = {"train": range(0, 10), "test": range(10, 16), "new": range(16, 24)}


def dataset(s, part="test", light=None):
    """(picture, kind, k) for every kind. train = pictures 0-9 of every kind, test = 10-15, new = 16-23."""
    return [(image(s, kind, k, light), kind, k) for kind in KINDS for k in PARTS[part]]


def labels(s):
    """The 50 train pictures, labelled by two people. 'senior' is the answer a senior inspector gave later."""
    r = random.Random(9400 + shop(s)["set"]); ids = [(kind, k) for kind in KINDS for k in PARTS["train"]]
    wrong_a = set(r.sample(range(len(ids)), 3)); wrong_b = set(r.sample(range(len(ids)), 8))
    out = []
    for i, (kind, k) in enumerate(ids):
        others = [x for x in KINDS if x != kind]
        a = r.choice(others) if i in wrong_a else kind
        b = r.choice(others) if i in wrong_b else kind
        out.append({"id": f"{kind}-{k}", "a": a, "b": b, "senior": kind})
    return out


def detections(s):
    """What the practice defect detector says for every test picture: a list of boxes (x0, y0, x1, y1, score).
    It finds most defects, sometimes twice (a duplicate box), and sometimes sees a defect that is not there."""
    r = random.Random(9500 + shop(s)["set"]); out = []
    for kind in KINDS:
        for k in PARTS["test"]:
            t = truth_box(s, kind, k); boxes = []
            if t:
                x0, y0, x1, y1 = t; sc = round(r.uniform(0.70, 0.96), 2)
                boxes.append((x0, y0, x1 + 1, y1, sc))
                if r.random() < 0.6:
                    boxes.append((x0 - 1, y0, x1 + 1, y1, round(sc - r.uniform(0.05, 0.2), 2)))
            if r.random() < 0.3:
                fx, fy = r.randint(2, 18), r.randint(2, 18)
                boxes.append((fx, fy, fx + 2, fy + 2, round(r.uniform(0.15, 0.45), 2)))
            out.append({"id": f"{kind}-{k}", "kind": kind, "boxes": boxes})
    return out


def scores(s, part="test"):
    """The practice classifier's chance (0 to 1) that each picture has a defect. It is too sure of itself.
    part = train, test or new (the pictures), or log = 400 pictures the line checked last month."""
    r = random.Random(9600 + shop(s)["set"] * 7 + (list(PARTS) + ["log"]).index(part)); out = []
    for kind in KINDS:
        for k in (range(100, 180) if part == "log" else PARTS[part]):
            bad = kind != "ok"; z = r.gauss(1.0 if bad else -1.0, 1.0)
            honest = 2.0 * z + math.log(4)          # the real chance, as a logit (4 defect kinds for every good kind)
            out.append({"id": f"{kind}-{k}", "kind": kind, "defect": bad, "p": round(1 / (1 + math.exp(-3.0 * honest)), 4)})
    return out


def frames(s, day, n=8):
    """n pictures of good products taken on one day (1-12). The lamp starts to get darker on the set's drift_day."""
    A = shop(s); L = A["light"] * (1 - 0.04 * max(0, day - A["drift_day"] + 1))
    return [image(s, "ok", 100 + day * 20 + i, light=L) for i in range(n)]


def ai_summary(s):
    """A shift summary an AI tool wrote about the line. Some claims are wrong: check every one."""
    A = shop(s); r = random.Random(9700 + A["set"])
    return [("labels_agree_pct", 96 if r.random() < 0.5 else 90), ("lamp_steady", True), ("duplicates", r.choice([0, 1])),
            ("product", A["product"]), ("defect_kinds", 4)]


def to_text(img):
    """The picture as letters: dark ' ' . : - = + * # @ bright."""
    ramp = " .:-=+*#@"
    return "\n".join("".join(ramp[min(8, v * 9 // 256)] * 2 for v in row) for row in img)


def save_pgm(img, path):
    """Write the picture as a .pgm file (any image viewer opens it)."""
    with open(path, "w") as f:
        f.write(f"P2\n{W} {W}\n255\n" + "\n".join(" ".join(str(v) for v in row) for row in img) + "\n")
