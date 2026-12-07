"""First simple visualization for the knapsack (stock picking).

plot_solution draws two pictures of one solution:
  1. A horizontal bar as long as the budget, filled with one coloured segment
     per chosen item (segment length = cost). Empty space = unused budget.
  2. A scatter plot of ALL items (cost on x, expected profit on y). Chosen
     items are filled, the others are empty circles.
Together they show at a glance whether the choice makes sense.
"""
import matplotlib.pyplot as plt

from cost import total_value, total_weight, is_feasible


def _color(item_id):
    return plt.get_cmap("tab20")(item_id % 20)


def plot_solution(items, capacity, chosen, title="", show=True, save_path=None):
    by_id = {it["id"]: it for it in items}
    used = total_weight(items, chosen)
    value = total_value(items, chosen)
    feasible = is_feasible(items, capacity, chosen)

    fig, (ax_bar, ax_scatter) = plt.subplots(
        2, 1, figsize=(9, 7), gridspec_kw={"height_ratios": [1, 3]}
    )

    # ---- 1. budget bar ----
    left = 0
    for item_id in chosen:
        w = by_id[item_id]["weight"]
        ax_bar.barh(0, w, left=left, color=_color(item_id), edgecolor="black")
        ax_bar.text(left + w / 2, 0, str(item_id), ha="center", va="center", fontsize=9)
        left += w
    ax_bar.axvline(capacity, color="red", linestyle="--")   # the budget limit
    ax_bar.set_xlim(0, max(capacity, used) * 1.02)
    ax_bar.set_ylim(-0.6, 0.6)
    ax_bar.set_yticks([])
    ax_bar.set_xlabel("Cost (€)")
    ax_bar.set_title(f"Budget used: {used} / {capacity}  (free: {capacity - used})")

    # ---- 2. scatter of all items ----
    for it in items:
        is_chosen = it["id"] in chosen
        ax_scatter.scatter(
            it["weight"], it["value"], s=90,
            facecolors=_color(it["id"]) if is_chosen else "none",
            edgecolors="black" if is_chosen else "grey",
        )
        ax_scatter.annotate(str(it["id"]), (it["weight"], it["value"]),
                            textcoords="offset points", xytext=(6, 6), fontsize=9)
    ax_scatter.set_xlabel("Cost (€)")
    ax_scatter.set_ylabel("Expected profit (€)")
    ax_scatter.set_title("All items (filled = chosen, empty = not chosen)")
    ax_scatter.grid(alpha=0.3)

    status = "" if feasible else "   ⚠ INFEASIBLE"
    fig.suptitle(f"{title}   total profit = {value}{status}", fontsize=13,
                 color="black" if feasible else "red")
    fig.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150)
    if show:
        plt.show()
    plt.close(fig)


if __name__ == "__main__":
    # quick manual check: python3 src/plot.py
    ITEMS = [
        {"id": 0, "weight": 30, "value": 20},
        {"id": 1, "weight": 100, "value": 40},
        {"id": 2, "weight": 75, "value": 30},
        {"id": 3, "weight": 80, "value": 35},
    ]
    plot_solution(ITEMS, 200, [0, 2, 3], title="stock-pick-01 (optimal)")