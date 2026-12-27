import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import pandas as pd

# -----------------------------
# 12 Layers (10–120 cm)
# -----------------------------
data = [
    (0, 10, "Peaty Clay"),
    (10, 20, "Silty Peat"),
    (20, 30, " Clay"),
    (30, 40, "Clay"),
    (40, 50, "Clay"),
    (50, 60, "Sandy Clay"),
    (60, 70, "Silty Sand"),
    (70, 80, "Fine Sand"),
    (80, 90, "Sand"),
    (90, 100, "Sand")
]

df = pd.DataFrame(data, columns=["top", "bottom", "lith"])

# -----------------------------
# Valid matplotlib hatch patterns
# Only these chars are allowed: * + - . / O X \ o x |
# -----------------------------
hatches = [
    "....",    # → dense dots
    "-",    #  → Fine lines
    "-.",    #  → horizontal lines
    "----",    # → horizontal lines
    "/",    # → horizontal lines
    "-.",      # → lines + dots
    "oO",      # → mixed circles
    "o",       # → small circles
    "O",       #  → large circles
    "O.",       # → large circles
]

# -----------------------------
# Valid matplotlib colors (hex or named)
# -----------------------------
colors = [
    "#111111",   #  → near black
    "#5a5a5a",   # → dark grey
    "#808080",   # → grey
    "#808080",   #  → grey
    "#808080",   #  → grey
    "#b5b080",   #  → yellowish grey
    "#c8b060",   # → light yellowish brown
    "#d4b896",   #  → pale brown
    "#c8956c",   # → light brown
    "#c8956c",   #  → light brown
]

# -----------------------------
# Create Plot
# -----------------------------
fig, ax = plt.subplots(figsize=(4, 8))

for i, row in df.iterrows():
    ax.fill_betweenx(
        [row["top"], row["bottom"]],
        0, 1,
        facecolor=colors[i],
        edgecolor="black",
        hatch=hatches[i]
    )

    ax.text(
        0.5,
        (row["top"] + row["bottom"]) / 2,
        row["lith"],
        ha='center',
        va='center',
        fontsize=8,color = "white"
    )

# -----------------------------
# Formatting
# -----------------------------
ax.set_ylim(df["bottom"].max(), df["top"].min())
ax.set_xlim(0, 1)
ax.set_xticks([])
ax.set_ylabel("Depth (cm)")
ax.set_title("Litholog with 12 Symbols")
ax.grid(True, linestyle="--", linewidth=0.5)

plt.tight_layout()

# -----------------------------
# Save
# -----------------------------
def save_lithology(filename="P Lake", dpi=1200):
    plt.savefig(filename, dpi=dpi, bbox_inches='tight')
    print(f"Saved as {filename}")

save_lithology("P Lake.png")
plt.show()