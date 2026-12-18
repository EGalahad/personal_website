"""Rebuild the article figures with matplotlib.

Run with Python, numpy and matplotlib installed. Pass --tokenizer PATH to also
repeat the synthetic serialization measurement with tokenizers==0.22.2.
The tokenizer is Qwen/Qwen3.5-9B's tokenizer.json, downloaded 2026-12-18.
"""

import argparse
import hashlib
import json
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "public/blog/2026-12-ora-rua"
PAPER, INK, MUTED = "#ffffff", "#202124", "#5f6368"
RED, GREY, GRID = "#1a73e8", "#bdc1c6", "#e8eaed"


def measure_tokenizer(path):
    from tokenizers import Tokenizer

    tokenizer = Tokenizer.from_file(str(path))
    samples, counts = [], []
    for k in range(100):
        sample = "[" + ",".join(
            "[" + ",".join(
                f"{0.8 * math.sin(k * 0.13 + d * 0.37 + h * 0.03):.2f}"
                for d in range(20)
            ) + "]" for h in range(5)
        ) + "]"
        samples.append(sample)
        counts.append(len(tokenizer.encode(sample, add_special_tokens=False).ids))
    return {
        "type": "synthetic_serialization_measurement",
        "model": "Qwen/Qwen3.5-9B",
        "tokenizer_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "samples": 100,
        "shape": [5, 20],
        "serialization": "compact nested arrays, two fixed decimal places, no special tokens",
        "formula": "a[k,h,d] = 0.8 * sin(0.13*k + 0.37*d + 0.03*h)",
        "min": min(counts),
        "mean": sum(counts) / len(counts),
        "max": max(counts),
        "counts": counts,
        "first_serialized_sample": samples[0],
        "limitation": "Synthetic normalized values, not robot rollouts or a codec reconstruction comparison.",
    }


def setup():
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10.5,
        "text.color": INK, "axes.labelcolor": MUTED,
        "xtick.color": MUTED, "ytick.color": INK,
        "figure.facecolor": PAPER, "axes.facecolor": PAPER,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.spines.left": False, "axes.spines.bottom": False,
        "svg.fonttype": "none", "axes.axisbelow": True,
    })


def save(fig, name):
    for extension in ["svg", "png"]:
        fig.savefig(OUT / "figures" / f"{name}.{extension}", dpi=190,
                    facecolor=PAPER, bbox_inches="tight", pad_inches=0.14)
    plt.close(fig)


def make_token_chart(mean):
    fig, ax = plt.subplots(figsize=(9.1, 2.9))
    values = [mean, 100, 5]
    labels = ["Decimal text · synthetic sample", "One token per scalar · reference", "ORA FSQ · reported fixed length"]
    y = np.arange(3)
    ax.barh(y, values, color=[GREY, "#8b989b", RED], height=0.39)
    ax.set_yticks(y, labels, fontsize=10)
    ax.invert_yaxis()
    ax.set_xlim(0, 565)
    ax.set_xticks([0, 100, 200, 300, 400, 500])
    ax.xaxis.grid(True, color=GRID, linewidth=0.6)
    ax.tick_params(axis="both", length=0, pad=9)
    for i, val in enumerate(values):
        ax.text(val + 8, i, f"{val:.1f}" if i == 0 else str(val), va="center",
                color=RED if i == 2 else INK, weight="bold")
    ax.set_xlabel("Tokens per 5-step, 20-dimensional action chunk", labelpad=14)
    fig.tight_layout()
    save(fig, "action-tokens")


def make_ora_chart(rows):
    fig, ax = plt.subplots(figsize=(9.1, 5.1))
    y, h = np.arange(len(rows)), 0.24
    ax.barh(y - 0.16, [r[1] for r in rows], height=h, color=GREY, label="Before RL")
    ax.barh(y + 0.16, [r[2] for r in rows], height=h, color=RED, label="After RL")
    ax.set_yticks(y, [r[0] for r in rows], fontsize=9.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xticks([0, 25, 50, 75, 100], ["0", "25", "50", "75", "100%"])
    ax.xaxis.grid(True, color=GRID, linewidth=0.6)
    ax.tick_params(axis="both", length=0, pad=8)
    for i, (_, pre, post, _) in enumerate(rows):
        for offset, val, color in [(-0.16, pre, MUTED), (0.16, post, RED)]:
            ax.text(val + 1.5, i + offset, f"{val:.1f}", va="center", color=color, fontsize=8.5)
    ax.legend(frameon=False, loc="lower right", ncols=2, bbox_to_anchor=(1.0, 1.01), fontsize=9)
    ax.set_xlabel("Terminal success on ORA's 75 tabletop-reasoning tasks", labelpad=13)
    fig.tight_layout()
    save(fig, "ora-reasoning")


def make_rua_chart():
    fig, ax = plt.subplots(figsize=(8.4, 2.8))
    values = [20, 42.1, 50.8]
    ax.barh(range(3), values, color=[GREY, "#8b989b", RED], height=0.4)
    ax.set_yticks(range(3), ["Base + harness", "+ Supervised fine-tuning", "+ RL on LIBERO"])
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xticks([0, 25, 50, 75, 100], ["0", "25", "50", "75", "100%"])
    ax.xaxis.grid(True, color=GRID, linewidth=0.6)
    ax.tick_params(axis="both", length=0, pad=9)
    for i, val in enumerate(values):
        ax.text(val + 1.7, i, f"{val:.1f}%", va="center", color=RED if i == 2 else INK, weight="bold")
    ax.set_xlabel("Fast-RUA success on held-out RoboLab", labelpad=14)
    fig.tight_layout()
    save(fig, "fast-rua-transfer")


def make_mobile_charts(mean, rows):
    # Labels sit above their bars so the quantitative axis keeps most of the width.
    for name, labels, values, limit, ticks, xlabel in [
        ("action-tokens", ["Decimal text · synthetic", "One token per scalar", "ORA FSQ · fixed length"],
         [mean, 100, 5], 620, [0, 200, 400, 600], "Tokens per chunk"),
        ("fast-rua-transfer", ["Base + harness", "+ Supervised fine-tuning", "+ RL on LIBERO"],
         [20.0, 42.1, 50.8], 100, [0, 25, 50, 75, 100], "RoboLab success (%)"),
    ]:
        fig, ax = plt.subplots(figsize=(4.5, 3.3))
        y = np.arange(3)
        ax.barh(y, values, height=0.21, color=[GREY, "#8b989b", RED])
        for i, (label, val) in enumerate(zip(labels, values)):
            ax.text(0, i - 0.2, label, fontsize=11, va="bottom")
            text = f"{val:.1f}" if name == "action-tokens" and i == 0 else f"{val:g}"
            if name == "fast-rua-transfer":
                text += "%"
            ax.text(val + limit * 0.02, i, text, va="center", fontsize=10, color=RED if i == 2 else INK)
        ax.set_xlim(0, limit)
        ax.set_ylim(2.5, -0.6)
        ax.set_yticks([])
        ax.set_xticks(ticks)
        ax.xaxis.grid(True, color=GRID, linewidth=0.5)
        ax.tick_params(length=0, labelsize=10)
        ax.set_xlabel(xlabel, fontsize=11, labelpad=10)
        fig.tight_layout()
        save(fig, name + "-mobile")

    fig, ax = plt.subplots(figsize=(4.5, 7.6))
    for i, (label, pre, post, _) in enumerate(rows):
        ax.text(0, i - 0.28, label, va="bottom", fontsize=10.3)
        for offset, val, color in [(-0.08, pre, GREY), (0.12, post, RED)]:
            ax.barh(i + offset, val, height=0.13, color=color)
            ax.text(val + 1.6, i + offset, f"{val:.1f}", va="center", fontsize=8.7,
                    color=MUTED if offset < 0 else RED)
    ax.set_xlim(0, 100)
    ax.set_ylim(len(rows) - 0.5, -0.65)
    ax.set_yticks([])
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.xaxis.grid(True, color=GRID, linewidth=0.5)
    ax.tick_params(length=0, labelsize=10)
    ax.set_xlabel("Terminal success (%)", fontsize=11, labelpad=11)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=GREY, label="Before RL"), Patch(color=RED, label="After RL")],
              loc="lower left", bbox_to_anchor=(0, 1.01), ncols=2, frameon=False, fontsize=9.5)
    fig.tight_layout()
    save(fig, "ora-reasoning-mobile")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tokenizer", type=Path)
    args = parser.parse_args()
    (OUT / "figures").mkdir(parents=True, exist_ok=True)
    evidence_path = OUT / "evidence.json"
    evidence = json.loads(evidence_path.read_text())
    if args.tokenizer:
        evidence["text_token_measurement"] = measure_tokenizer(args.tokenizer)
        evidence_path.write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")
    setup()
    make_token_chart(evidence["text_token_measurement"]["mean"])
    make_ora_chart(evidence["ora_tabletop_families"])
    make_rua_chart()
    make_mobile_charts(evidence["text_token_measurement"]["mean"], evidence["ora_tabletop_families"])
    print(f"Saved three SVG/PNG figures with mobile variants to {OUT / 'figures'}")


if __name__ == "__main__":
    main()
