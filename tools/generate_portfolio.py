from pathlib import Path
import json
import textwrap

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "portfolio"
EVIDENCE = ROOT / "evidence"

AUTHOR = "Tariq Hussain"
LAB = "64_Python_Flask_I"

BG = "#081321"
PANEL = "#14263B"
WHITE = "#F1F5F9"
MUTED = "#A9BED3"
BLUE = "#38BDF8"
GREEN = "#34D399"
AMBER = "#FBBF24"
PURPLE = "#A78BFA"
RED = "#FB7185"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 12,
    "text.color": WHITE,
    "axes.labelcolor": MUTED,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.edgecolor": "#31465C",
    "axes.facecolor": BG,
    "figure.facecolor": BG,
})

def load(name):
    return json.loads((EVIDENCE / name).read_text())

summary = load("final-acceptance-summary.json")
coverage = load("final-coverage.json")
baseline = load("task5-coverage.json")
inventory = load("final-inventory.json")
metrics = load("final-inventory-metrics.json")
comparison = load("challenge2-coverage-comparison.json")
sizes = load("challenge3-image-sizes.json")

assert summary["technical_acceptance"] == "PASS"
assert summary["tests_passed"] == 18
assert summary["tests_failed"] == 0

manifest = []

def canvas(number, title, subtitle):
    fig = plt.figure(figsize=(14, 8), facecolor=BG)

    fig.text(
        .06, .94, f"FLASK INVENTORY API  /  {number:02d}",
        fontsize=11, color=BLUE, weight="bold"
    )

    fig.text(
        .06, .875, title,
        fontsize=27, color=WHITE, weight="bold"
    )

    fig.text(
        .06, .825, subtitle,
        fontsize=12, color=MUTED
    )

    fig.add_artist(plt.Line2D(
        [.06, .94], [.105, .105],
        transform=fig.transFigure,
        color="#31465C", linewidth=1
    ))

    fig.text(
        .06, .065, f"AUTHOR: {AUTHOR}",
        fontsize=11, color=WHITE, weight="bold"
    )

    fig.text(
        .94, .065, f"{LAB}  |  Engineering Portfolio",
        fontsize=10, color=MUTED, ha="right"
    )

    return fig

def save(fig, number, folder, slug, title, source):
    target = OUT / folder
    target.mkdir(parents=True, exist_ok=True)

    path = target / f"{number:02d}-{slug}.png"

    fig.savefig(
        path,
        dpi=240,
        facecolor=BG,
        bbox_inches=None
    )

    plt.close(fig)

    with Image.open(path) as img:
        width, height = img.size
        img.verify()

    manifest.append({
        "number": number,
        "title": title,
        "path": str(path.relative_to(ROOT)),
        "width": width,
        "height": height,
        "source": source,
        "author": AUTHOR,
    })

    print(f"PASS [{number:02d}/30] {path.name}")

def panel(ax, x, y, w, h, title, detail, color=BLUE):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.015,rounding_size=0.025",
        facecolor=PANEL,
        edgecolor=color,
        linewidth=1.6
    )

    ax.add_patch(box)

    ax.text(
        x + w/2, y + h*.68,
        title,
        ha="center", va="center",
        fontsize=15, weight="bold", color=color
    )

    ax.text(
        x + w/2, y + h*.30,
        "\n".join(textwrap.wrap(detail, width=31)),
        ha="center", va="center",
        fontsize=10.5, color=WHITE
    )

def flow(number, folder, slug, title, subtitle, nodes, source):
    fig = canvas(number, title, subtitle)

    ax = fig.add_axes([.07, .17, .86, .60])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    n = len(nodes)
    positions = []

    for i, (name, detail) in enumerate(nodes):
        row, col = divmod(i, 3)
        if row % 2:
            col = 2 - col

        x = .025 + col * .335
        y = .60 - row * .48 if n > 3 else .35

        positions.append((x, y))

        panel(
            ax, x, y, .28, .30,
            name, detail,
            [BLUE, GREEN, PURPLE, AMBER][i % 4]
        )

    for i in range(n-1):
        x1, y1 = positions[i]
        x2, y2 = positions[i+1]

        if y1 == y2:
            if x2 > x1:
                start = (x1+.28, y1+.15)
                end = (x2, y2+.15)
            else:
                start = (x1, y1+.15)
                end = (x2+.28, y2+.15)
        else:
            start = (x1+.14, y1)
            end = (x2+.14, y2+.30)

        ax.annotate(
            "", xy=end, xytext=start,
            arrowprops={
                "arrowstyle": "->",
                "color": MUTED,
                "lw": 2
            }
        )

    save(fig, number, folder, slug, title, source)

def bars(number, folder, slug, title, subtitle,
         labels, values, source, unit="", colors=None,
         limit=None, decimals=0):

    fig = canvas(number, title, subtitle)
    ax = fig.add_axes([.24, .20, .66, .54])

    positions = np.arange(len(labels))
    colors = colors or [BLUE] * len(labels)

    ax.barh(
        positions, values,
        color=colors, height=.55
    )

    ax.set_yticks(positions, labels)
    ax.invert_yaxis()

    maximum = max(values) if values else 1
    maximum = maximum or 1

    ax.set_xlim(
        0, limit if limit else maximum * 1.24
    )

    for y, value in enumerate(values):
        ax.text(
            value + maximum*.025, y,
            f"{value:,.{decimals}f}{unit}",
            va="center", fontsize=12,
            weight="bold", color=WHITE
        )

    ax.grid(axis="x", alpha=.13)
    ax.set_axisbelow(True)

    for spine in ax.spines.values():
        spine.set_visible(False)

    save(fig, number, folder, slug, title, source)

def donut(number, folder, slug, title, subtitle,
          labels, values, colors, center, source):

    fig = canvas(number, title, subtitle)
    ax = fig.add_axes([.10, .17, .52, .58])

    ax.pie(
        values,
        colors=colors,
        startangle=90,
        counterclock=False,
        wedgeprops={
            "width": .30,
            "edgecolor": BG,
            "linewidth": 3
        }
    )

    ax.text(
        0, 0, center,
        ha="center", va="center",
        fontsize=26, weight="bold"
    )

    for i, (label, value, color) in enumerate(
        zip(labels, values, colors)
    ):
        y = .65 - i*.085

        fig.text(.65, y, "●", color=color, fontsize=17)
        fig.text(
            .68, y,
            f"{label}: {value:,}",
            fontsize=13, color=WHITE
        )

    save(fig, number, folder, slug, title, source)

def cards(number, folder, slug, title, subtitle, items, source):
    fig = canvas(number, title, subtitle)
    ax = fig.add_axes([.07, .17, .86, .60])

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    for i, (label, value, detail) in enumerate(items):
        row, col = divmod(i, 3)
        x = .02 + col*.335
        y = .55 - row*.49

        box = FancyBboxPatch(
            (x, y), .29, .40,
            boxstyle="round,pad=.012,rounding_size=.025",
            facecolor=PANEL,
            edgecolor="#31465C"
        )

        ax.add_patch(box)

        ax.text(
            x+.145, y+.31, label,
            ha="center", fontsize=11,
            color=MUTED
        )

        ax.text(
            x+.145, y+.18, value,
            ha="center", fontsize=25,
            weight="bold",
            color=[BLUE,GREEN,PURPLE][i%3]
        )

        ax.text(
            x+.145, y+.065,
            "\n".join(textwrap.wrap(detail, 31)),
            ha="center", fontsize=10,
            color=WHITE
        )

    save(fig, number, folder, slug, title, source)

# =========================================================
# ARCHITECTURE: 01-08
# =========================================================

architecture = [
    (
        "system-architecture",
        "End-to-end system architecture",
        "Verified Flask, Gunicorn, Docker and SQLite deployment",
        [
            ("HTTP client", "Localhost port 8080"),
            ("Docker", "Hardened runtime container"),
            ("Gunicorn", "WSGI service on port 8000"),
            ("Flask", "Application factory and blueprints"),
            ("SQLAlchemy", "ORM and database transactions"),
            ("SQLite", "Persistent inventory-data volume"),
        ]
    ),
    (
        "application-factory",
        "Flask application factory",
        "Separation of configuration, extensions and routes",
        [
            ("Configuration", "Environment-driven settings"),
            ("create_app()", "Construct Flask application"),
            ("Extensions", "Initialize SQLAlchemy"),
            ("Blueprints", "REST API and HTML views"),
            ("CLI", "Database initialization and seed"),
            ("Errors", "Consistent JSON HTTP errors"),
        ]
    ),
    (
        "rest-crud-workflow",
        "REST API request lifecycle",
        "Validation, persistence and HTTP response semantics",
        [
            ("Request", "GET, POST, PUT or DELETE"),
            ("Validation", "JSON fields and input types"),
            ("ORM", "Select, insert, update or delete"),
            ("Transaction", "Commit or rollback"),
            ("Response", "JSON and HTTP status"),
            ("Logging", "Operation and access evidence"),
        ]
    ),
    (
        "database-architecture",
        "Database persistence architecture",
        "Isolated host, test and container databases",
        [
            ("Host SQLite", "5 records and 157 units"),
            ("Test SQLite", "In-memory isolated fixtures"),
            ("Docker SQLite", "6 records and 163 units"),
        ]
    ),
    (
        "pagination-workflow",
        "API pagination workflow",
        "Verified page size, filtering and JSON metadata",
        [
            ("Query", "page and per_page parameters"),
            ("Validation", "Positive integers; maximum 100"),
            ("Filtering", "Optional inventory category"),
            ("db.paginate", "Ordered SQLAlchemy selection"),
            ("Metadata", "Page, pages, count and total"),
            ("JSON", "Paginated inventory response"),
        ]
    ),
    (
        "jinja-report",
        "Jinja2 stock reporting",
        "Server-rendered inventory and low-stock indicators",
        [
            ("GET /report", "Request HTML stock report"),
            ("ORM query", "Read ordered inventory records"),
            ("Aggregation", "Calculate total stock units"),
            ("Threshold", "Identify quantities below five"),
            ("Jinja2", "Escaped HTML and low-stock rows"),
            ("Report", "6 records, 163 units, 3 low stock"),
        ]
    ),
    (
        "multistage-build",
        "Multi-stage container build",
        "Offline runtime installation from builder wheels",
        [
            ("Requirements", "Pinned runtime dependencies"),
            ("Builder", "pip wheel into /wheels"),
            ("BuildKit", "Temporary read-only wheel mount"),
            ("Runtime", "Install using --no-index"),
            ("Hardening", "Dedicated non-root appuser"),
            ("Deployment", "Healthy read-only container"),
        ]
    ),
    (
        "release-workflow",
        "Engineering release workflow",
        "Verified baseline release and challenge acceptance",
        [
            ("Develop", "Eight main implementation tasks"),
            ("Test", "11 baseline automated tests"),
            ("Release", "Git tag v1.0.0"),
            ("Extend", "Three challenge extensions"),
            ("Validate", "18 tests and security controls"),
            ("Accept", "Final acceptance commit 2f4dffe"),
        ]
    ),
]

for i, (slug, title, subtitle, nodes) in enumerate(
    architecture, 1
):
    flow(
        i, "architecture", slug, title, subtitle,
        nodes,
        "Application source and verified final acceptance"
    )

# =========================================================
# TESTING: 09-16
# =========================================================

bars(
    9, "testing", "test-suite-growth",
    "Automated test suite growth",
    "Baseline and final measured pytest results",
    ["Baseline", "Final challenge"],
    [comparison["baseline_tests"], comparison["challenge_tests"]],
    "challenge2-coverage-comparison.json",
    colors=[BLUE,GREEN]
)

bars(
    10, "testing", "overall-coverage",
    "Application coverage improvement",
    "Measured statement coverage before and after challenges",
    ["Baseline", "Final"],
    [
        comparison["baseline_total_coverage"],
        comparison["challenge_total_coverage"]
    ],
    "challenge2-coverage-comparison.json",
    unit="%", colors=[BLUE,GREEN],
    limit=118, decimals=2
)

bars(
    11, "testing", "cli-coverage",
    "CLI command coverage",
    "Database initialization and idempotent seeding tests",
    ["Baseline", "Final"],
    [
        comparison["baseline_cli_coverage"],
        comparison["challenge_cli_coverage"]
    ],
    "challenge2-coverage-comparison.json",
    unit="%", colors=[AMBER,GREEN],
    limit=118, decimals=2
)

modules = list(coverage["files"])
module_names = [Path(m).name for m in modules]
module_values = [
    coverage["files"][m]["summary"]["percent_covered"]
    for m in modules
]

bars(
    12, "testing", "module-coverage",
    "Final coverage by module",
    "Six application modules measured using pytest-cov",
    module_names, module_values,
    "final-coverage.json",
    unit="%", limit=118, decimals=2,
    colors=[
        GREEN if v == 100 else BLUE
        for v in module_values
    ]
)

totals = coverage["totals"]

donut(
    13, "testing", "statement-coverage",
    "Covered and uncovered statements",
    "Actual statement counts from final coverage evidence",
    ["Covered", "Uncovered"],
    [totals["covered_lines"], totals["missing_lines"]],
    [GREEN,AMBER],
    f'{totals["percent_covered"]:.2f}%',
    "final-coverage.json"
)

bars(
    14, "testing", "uncovered-statements",
    "Remaining uncovered statements",
    "Residual coverage gaps are reported without concealment",
    module_names,
    [
        coverage["files"][m]["summary"]["missing_lines"]
        for m in modules
    ],
    "final-coverage.json",
    colors=[AMBER]*len(modules)
)

donut(
    15, "testing", "test-pass-rate",
    "Final automated test acceptance",
    "All executed final tests passed",
    ["Passed", "Failed"],
    [summary["tests_passed"], summary["tests_failed"]],
    [GREEN,RED],
    "100%",
    "final-acceptance-summary.json"
)

cards(
    16, "testing", "quality-scorecard",
    "Software quality scorecard",
    "Measured application and testing acceptance",
    [
        ("Tests", "18/18", "Final pytest suite"),
        ("Coverage", "93.53%", "Statement coverage"),
        ("CLI coverage", "100%", "All CLI statements covered"),
        ("Failures", "0", "Final test failures"),
        ("Regression", "PASS", "Deliberate bug detected"),
        ("Isolation", "PASS", "Host database unchanged"),
    ],
    "final-tests.txt; task5-regression.txt; final-coverage.json"
)

# =========================================================
# INVENTORY ANALYTICS: 17-22
# =========================================================

categories = metrics["categories"]

bars(
    17, "analytics", "units-by-category",
    "Inventory units by category",
    "Measured distribution of 163 stock units",
    [c["category"].title() for c in categories],
    [c["units"] for c in categories],
    "final-inventory-metrics.json",
    colors=[PURPLE,BLUE,AMBER,GREEN,BLUE]
)

bars(
    18, "analytics", "records-by-category",
    "Inventory records by category",
    "Six inventory records across five categories",
    [c["category"].title() for c in categories],
    [c["records"] for c in categories],
    "final-inventory-metrics.json",
    colors=[BLUE]*len(categories)
)

bars(
    19, "analytics", "stock-by-item",
    "Stock quantity by inventory item",
    "Actual persistent SQLite inventory quantities",
    [item["name"] for item in inventory],
    [item["quantity"] for item in inventory],
    "final-inventory.json",
    colors=[
        AMBER if item["quantity"] < 5 else GREEN
        for item in inventory
    ]
)

low = metrics["low_stock_records"]
normal = metrics["records"] - low

donut(
    20, "analytics", "stock-availability",
    "Low-stock versus normal inventory",
    "Low-stock threshold: fewer than five units",
    ["Low stock", "Normal stock"],
    [low, normal],
    [AMBER,GREEN],
    f'{metrics["records"]}\nrecords',
    "final-inventory-metrics.json"
)

bars(
    21, "analytics", "database-persistence",
    "Database record comparison",
    "Host and container databases remain isolated",
    ["Host SQLite", "Container volume"],
    [5, metrics["records"]],
    "task5-database-before.sha256; final-inventory.json",
    colors=[BLUE,GREEN]
)

cards(
    22, "analytics", "inventory-scorecard",
    "Inventory and persistence scorecard",
    "Final inventory and live pagination acceptance",
    [
        ("Records", str(metrics["records"]), "Persistent records"),
        ("Total units", str(metrics["total_units"]), "Available stock"),
        ("Categories", str(len(categories)), "Inventory categories"),
        ("Low stock", str(low), "Quantity below five"),
        ("Pages", "3", "Two records per page"),
        ("Persistence", "PASS", "Records identical after replacement"),
    ],
    "final-inventory-metrics.json; final-page-1.json"
)

# =========================================================
# SECURITY AND OPERATIONS: 23-27
# =========================================================

cards(
    23, "security", "runtime-hardening",
    "Container runtime security controls",
    "Verified hardened Docker configuration",
    [
        ("Runtime user", "1000", "Dedicated non-root UID"),
        ("Root filesystem", "RO", "Read-only root filesystem"),
        ("Capabilities", "ALL", "All Linux capabilities dropped"),
        ("Escalation", "BLOCKED", "No new privileges"),
        ("Temporary FS", "64 MB", "Restricted writable tmpfs"),
        ("Database", "RW", "Named persistent volume"),
    ],
    "challenge3-runtime-security.json"
)

bars(
    24, "security", "image-size-comparison",
    "Baseline versus hardened image size",
    "Both images approximately 221 MB; hardened image adds 685 bytes",
    ["Baseline", "Hardened"],
    [
        sizes["baseline_bytes"]/1_000_000,
        sizes["hardened_bytes"]/1_000_000
    ],
    "challenge3-image-sizes.json",
    unit=" MB", decimals=6,
    colors=[BLUE,GREEN],
    limit=285
)

flow(
    25, "security", "filesystem-boundaries",
    "Container filesystem boundaries",
    "Immutable application with controlled writable storage",
    [
        ("Root FS", "Application files protected"),
        ("/tmp", "Writable temporary filesystem"),
        ("/app/instance", "Writable persistent SQLite volume"),
    ],
    "challenge3-filesystem-tests.txt"
)

cards(
    26, "security", "troubleshooting-drills",
    "Operational troubleshooting drills",
    "Three reproduced failures diagnosed and resolved",
    [
        ("Port conflict", "PASS", "Identify Gunicorn listener"),
        ("SQLite access", "PASS", "Correct directory ownership"),
        ("Health check", "PASS", "Diagnose invalid health URL"),
        ("Recovery", "3/3", "All troubleshooting drills passed"),
        ("Ports", "FREE", "8000, 8081 and 8082 released"),
        ("Deployment", "HEALTHY", "Original service preserved"),
    ],
    "Task 8 troubleshooting evidence"
)

cards(
    27, "security", "gunicorn-operations",
    "Gunicorn production operations",
    "Verified worker management and graceful reload",
    [
        ("Workers", "3/3", "Host production workers"),
        ("HTTP requests", "20/20", "Successful sequential requests"),
        ("Reload", "PASS", "HUP signal handled"),
        ("Replacement", "PASS", "Worker PIDs changed"),
        ("Logging", "PASS", "Access and error logs"),
        ("Shutdown", "PASS", "Host port safely released"),
    ],
    "Task 6 Gunicorn execution evidence"
)

# =========================================================
# EXECUTIVE SUMMARIES: 28-30
# =========================================================

cards(
    28, "summary", "project-achievements",
    "Project achievement dashboard",
    "Final technical acceptance for the Flask inventory lab",
    [
        ("Main tasks", "8/8", "All tasks completed"),
        ("Challenges", "3/3", "All extensions completed"),
        ("Tests", "18/18", "Zero final failures"),
        ("Coverage", "93.53%", "Final statement coverage"),
        ("CLI coverage", "100%", "Challenge requirement met"),
        ("Acceptance", "PASS", "Final technical validation"),
    ],
    "final-acceptance-summary.json"
)

cards(
    29, "summary", "baseline-vs-final",
    "Baseline to hardened release",
    "Measured improvements and preserved functionality",
    [
        ("Tests", "+7", "11 to 18 automated tests"),
        ("Coverage", "+6.41 pp", "Overall coverage improvement"),
        ("CLI coverage", "+52.63 pp", "47.37% to 100%"),
        ("Image overhead", "685 B", "Actual image-size increase"),
        ("Inventory", "6/6", "All persistent records preserved"),
        ("Security", "PASS", "Read-only non-root deployment"),
    ],
    "Coverage comparison and image size evidence"
)

cards(
    30, "summary", "final-completion",
    "Technical completion certificate",
    "Engineering portfolio | RESTful Flask Inventory API",
    [
        ("Author", "Tariq", "Tariq Hussain"),
        ("Main lab", "100%", "Eight of eight tasks"),
        ("Challenge", "100%", "Three of three extensions"),
        ("Tests", "100%", "18 of 18 tests passed"),
        ("Release", "v1.0.0", "Baseline Git release preserved"),
        ("Technical status", "PASS", "Final acceptance verified"),
    ],
    "final-acceptance-summary.json"
)

assert len(manifest) == 30

(OUT / "manifest.json").write_text(
    json.dumps(manifest, indent=2) + "\n"
)

print("\n==============================================")
print(" ALL 30 PORTFOLIO GRAPHICS GENERATED")
print(f" AUTHOR: {AUTHOR}")
print(" RESOLUTION: 3360 x 1920")
print(" ACTUAL EXECUTION EVIDENCE USED")
print("==============================================")
