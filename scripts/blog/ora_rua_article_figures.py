"""Render the same measurements in the article's white/blue theme.

Uses the shared matplotlib figure functions and the stored measurements.
"""

import json
from pathlib import Path

import ora_rua_figures as figures


def tool_reasoning_chart():
    import matplotlib.pyplot as plt
    import numpy as np

    rows = [("Manipulation controls", 30, 70), ("Arithmetic", 7, 29.5),
            ("Spatial transforms", 2, 16), ("Board games", 0, 0)]
    for mobile in [False, True]:
        fig, ax = plt.subplots(figsize=(4.5, 4.1) if mobile else (8.4, 3.1))
        y = np.arange(4)
        for offset, index, color, label in [(-.13, 1, figures.GREY, "Before RL"),
                                           (.13, 2, figures.RED, "After RL")]:
            ax.barh(y + offset, [r[index] for r in rows], height=.19, color=color, label=label)
            for i, row in enumerate(rows):
                ax.text(row[index]+1.7, i+offset, f"{row[index]:g}", va="center", fontsize=9,
                        color=figures.MUTED if index == 1 else figures.RED)
        if mobile:
            for i, row in enumerate(rows):
                ax.text(0, i-.35, row[0], fontsize=10.5, va="bottom")
            ax.set_yticks([])
            ax.set_ylim(3.5, -.75)
        else:
            ax.set_yticks(y, [r[0] for r in rows], fontsize=10)
            ax.invert_yaxis()
        ax.set_xlim(0,100)
        ax.set_xticks([0,25,50,75,100])
        ax.xaxis.grid(True,color=figures.GRID,linewidth=.6)
        ax.tick_params(length=0,pad=8)
        ax.set_xlabel("ORA terminal task success (%)",labelpad=12)
        ax.legend(frameon=False,ncols=2,loc="lower right",bbox_to_anchor=(1,1.01),fontsize=9)
        fig.tight_layout()
        figures.save(fig,"ora-tool-motivation" + ("-mobile" if mobile else ""))


def main():
    figures.OUT = Path(__file__).resolve().parents[2] / "public/blog/2026-12-ora-rua"
    figures.PAPER, figures.INK, figures.MUTED = "#ffffff", "#202124", "#5f6368"
    figures.RED, figures.GREY, figures.GRID = "#1a73e8", "#bdc1c6", "#e8eaed"
    (figures.OUT / "figures").mkdir(parents=True, exist_ok=True)
    data = json.loads((figures.OUT / "evidence.json").read_text())
    figures.setup()
    figures.make_token_chart(data["text_token_measurement"]["mean"])
    figures.make_ora_chart(data["ora_tabletop_families"])
    figures.make_rua_chart()
    figures.make_mobile_charts(data["text_token_measurement"]["mean"], data["ora_tabletop_families"])
    tool_reasoning_chart()
    print(f"Saved article figures to {figures.OUT / 'figures'}")


if __name__ == "__main__":
    main()
