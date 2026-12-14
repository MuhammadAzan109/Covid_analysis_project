"""Generates the diagrams in this folder (analysis_workflow.png, data_model.png)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

NAVY, TEAL, LIGHT, GREY = "#1f3a5f", "#2a9d8f", "#eaf4f3", "#444444"

def box(ax, x, y, w, h, text, fc=LIGHT, ec=TEAL, fs=10, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=fc, ec=ec, lw=1.8))
    ax.text(x + w/2, y + h/2, text, ha="center", va="center", fontsize=fs,
            color=NAVY, fontweight="bold" if bold else "normal", wrap=True)

def arrow(ax, x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.6))

# ---------- Workflow ----------
fig, ax = plt.subplots(figsize=(12.6, 5.2))
ax.set_xlim(0, 12.6); ax.set_ylim(0, 5.2); ax.axis("off")
ax.text(6.3, 4.95, "COVID-19 SQL Analysis Workflow", ha="center", fontsize=15,
        color=NAVY, fontweight="bold")
top = [("1. Explore\nCovidDeaths", "SELECT, ORDER BY"),
       ("2. Cases vs\nDeaths / Population", "% calculations"),
       ("3. Rankings\nby country", "MAX, GROUP BY"),
       ("4. Global\nnumbers", "SUM, CAST")]
bot = [("5. Join deaths +\nvaccinations", "JOIN on location, date"),
       ("6. Rolling total\nvaccinated", "Window function"),
       ("7. CTE /\nTemp table", "% vaccinated"),
       ("8. View for\nTableau / Power BI", "CREATE VIEW")]
w, h = 2.4, 1.1
xs = [0.4, 3.5, 6.6, 9.7]
for i, (t, s) in enumerate(top):
    box(ax, xs[i], 3.2, w, h, t, bold=True)
    ax.text(xs[i]+w/2, 3.0, s, ha="center", fontsize=8.5, color=GREY, style="italic")
    if i < 3: arrow(ax, xs[i]+w+0.03, 3.75, xs[i+1]-0.03, 3.75)
for i, (t, s) in enumerate(bot):
    box(ax, xs[i], 0.9, w, h, t, fc="#fdf3e3", ec="#e9a23b", bold=True)
    ax.text(xs[i]+w/2, 0.7, s, ha="center", fontsize=8.5, color=GREY, style="italic")
    if i < 3: arrow(ax, xs[i]+w+0.03, 1.45, xs[i+1]-0.03, 1.45)
arrow(ax, xs[3]+w/2, 2.8, xs[0]+w/2, 2.15)  # diagonal hand-off
ax.plot([], [])
fig.savefig("analysis_workflow.png", dpi=180, bbox_inches="tight", facecolor="white")
plt.close(fig)

# ---------- Data model ----------
fig, ax = plt.subplots(figsize=(11, 5.6))
ax.set_xlim(0, 11); ax.set_ylim(0, 5.6); ax.axis("off")
ax.text(5.5, 5.3, "Data Model: Portfolio_Project", ha="center", fontsize=15,
        color=NAVY, fontweight="bold")

def table(x, name, cols, keys):
    top_y, row_h = 4.6, 0.42
    h = row_h * (len(cols) + 1)
    ax.add_patch(FancyBboxPatch((x, top_y - h), 4.0, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc="white", ec=NAVY, lw=1.8))
    ax.add_patch(FancyBboxPatch((x, top_y - row_h), 4.0, row_h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=NAVY, ec=NAVY))
    ax.text(x + 2.0, top_y - row_h/2, f"dbo.{name}", ha="center", va="center",
            color="white", fontsize=11, fontweight="bold")
    for i, c in enumerate(cols):
        y = top_y - row_h*(i+1) - row_h/2
        k = c in keys
        ax.text(x + 0.2, y, c, va="center", fontsize=10,
                color=TEAL if k else NAVY, fontweight="bold" if k else "normal")
        if k: ax.text(x + 3.8, y, "join key", va="center", ha="right", fontsize=8, color=TEAL)
    return top_y, row_h

deaths = ["continent", "location", "date", "population", "total_cases",
          "new_cases", "total_deaths", "new_deaths"]
vacs = ["location", "date", "new_vaccinations"]
table(0.4, "CovidDeaths", deaths, {"location", "date"})
table(6.6, "CovidVaccinations", vacs, {"location", "date"})
# join lines: location & date rows
row_h, top_y = 0.42, 4.6
def ry(i): return top_y - row_h*(i+1) - row_h/2
ax.plot([4.4, 6.6], [ry(1), ry(0)], color=TEAL, lw=2)
ax.plot([4.4, 6.6], [ry(2), ry(1)], color=TEAL, lw=2)
ax.text(5.5, 0.5, "Joined ON  location  AND  date", ha="center", fontsize=10.5,
        color=NAVY, style="italic")
fig.savefig("data_model.png", dpi=180, bbox_inches="tight", facecolor="white")
plt.close(fig)
print("done")
