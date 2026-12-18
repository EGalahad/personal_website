"""Freeze a completed PEAR rollout as reviewable article evidence.

The input files belong to the independently generated LIBERO run. This script
copies their bytes and records SHA256 hashes, then renders an annotated reader.
It does not generate or rewrite model reasoning.
"""

import argparse
import hashlib
import html
import json
from pathlib import Path
import shutil
import zipfile


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "public/blog/2026-12-ora-rua/pear-evidence"
TURN_NAMES = ("turn-000", "turn-001")
QUOTE_SPANS = [
    {"turn": "turn-000", "line": 30, "text": "Left in image = +y. Down in image = +x."},
    {"turn": "turn-000", "line": 60, "text": "Assuming a typical FOV of 90°"},
    {"turn": "turn-000", "line": 64, "text": "So full 480 px = 52.4 cm, 0.109 cm/px. OK."},
    {"turn": "turn-000", "line": 66, "text": "44.9 + 13.1 = 58.0"},
    {"turn": "turn-001", "line": 5, "text": "So +y ≈ 40*0.11 ≈ 4.4 cm; +x ≈ 20*0.11 ≈ 2.2 cm."},
]


def read_json(path):
    return json.loads(path.read_text())


def copy_file(source, relative):
    destination = OUT / "raw" / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    digest = hashlib.sha256(destination.read_bytes()).hexdigest()
    assert digest == hashlib.sha256(source.read_bytes()).hexdigest()
    return {"path": f"raw/{relative}", "sha256": digest, "bytes": destination.stat().st_size}


def paragraph(text):
    return f"<p>{html.escape(text)}</p>"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    parser.add_argument("precision", type=Path)
    parser.add_argument("--additional-run", type=Path)
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    run = args.run.resolve()
    metadata = read_json(run / "metadata.json")
    summary = read_json(run / "summary.json")
    turns = tuple(path.name for path in sorted(run.glob("turn-*")) if (path / "transition.json").exists())
    assert len(turns) == summary["turns"]
    assert sum(read_json(run / turn / "generation.json")["generated_tokens"] for turn in turns) == summary["generated_tokens"]
    manifest = {
        "kind": "independently_generated_simulation_evidence",
        "run": run.name,
        "scope": "Complete nine-turn LIBERO task 0 rollout. Success is the simulator's placement criterion, without a final RGB or model completion judgment.",
        "summary": summary,
        "metadata": metadata,
        "runtime_precision": read_json(args.precision),
        "quote_spans": QUOTE_SPANS,
        "files": [],
    }
    validation = run.parent / "validation.json"
    if validation.exists():
        report = read_json(validation)
        assert not report["errors"], report["errors"]
        manifest["validation"] = {
            "errors": report["errors"],
            "thinking_end_token_id": report["thinking_end_token_id"],
            "scope": "Validator report as of the snapshot. All task 0 turns are bundled. Other tasks in the report are separate runs.",
        }
    files = manifest["files"]
    for name in ["metadata.json", "system-prompt.txt", "summary.json"]:
        files.append(copy_file(run / name, name))
    files.append(copy_file(args.precision, "runtime-precision.json"))
    if validation.exists():
        files.append(copy_file(validation, "validation.json"))
    for turn in turns:
        for name in ["thinking.txt", "response.txt", "final.txt", "action.json", "generation.json",
                     "transition.json", "rendered-prompt.txt", "messages.json"]:
            files.append(copy_file(run / turn / name, f"{turn}/{name}"))
    for path in sorted(run.glob("observation-*")):
        observation = path.name
        for name in ["agentview.png", "wrist.png", "feedback.json", "request.json"]:
            if (path / name).exists():
                files.append(copy_file(path / name, f"{observation}/{name}"))
    for span in QUOTE_SPANS:
        lines = (run / span["turn"] / "thinking.txt").read_text().splitlines()
        assert span["text"] in lines[span["line"] - 1], span
    first = read_json(run / "turn-000/generation.json")
    before = read_json(run / "observation-000/feedback.json")
    after = read_json(run / "observation-001/feedback.json")
    second = read_json(run / "turn-001/transition.json")
    manifest["observations"] = {
        "actual_image_size": [512, 512],
        "model_assumed_image_size": [480, 480],
        "model_assumed_fov_degrees": 90,
        "first_generated_tokens": first["generated_tokens"],
        "first_generated_token_count_includes": "thinking and final action output",
        "first_action": read_json(run / "turn-000/action.json"),
        "first_before": before["state"],
        "first_after": after["state"],
        "first_executed_native_steps": after["executed"],
        "first_outcome": after["outcome"],
        "first_done": after["done"],
        "second_action": second["action"],
        "second_outcome": second["feedback"]["outcome"],
        "second_done": second["feedback"]["done"],
        "model_input_feedback": "Only measured robot state and RGB, not simulator reward/outcome/native actions.",
    }
    if validation.exists():
        end_token = manifest["validation"]["thinking_end_token_id"]
        thinking_counts = {}
        for turn in turns:
            token_ids = read_json(run / turn / "generation.json")["token_ids"]
            thinking_counts[turn] = token_ids.index(end_token)
        manifest["observations"]["thinking_tokens_before_end_marker"] = thinking_counts
    if args.additional_run:
        additional = args.additional_run.resolve()
        additional_summary = read_json(additional / "summary.json")
        additional_turns = sorted(additional.glob("turn-*"))
        assert len(additional_turns) == additional_summary["turns"]
        for path in sorted(additional.rglob("*")):
            if path.is_file() and path.suffix in {".json", ".txt", ".png"}:
                files.append(copy_file(path, f"task1/{path.relative_to(additional)}"))
        manifest["additional_task"] = {
            "run": additional.name,
            "summary": additional_summary,
            "scope": "Second recorded task, reported separately. Two examples do not estimate benchmark success rate.",
        }
    source_root = run.parent.parent
    provenance_files = [
        "README.md", "SHA256SUMS", "analysis/results.json", "analysis/excerpts.json",
        "transcripts/task0.txt", "transcripts/task1.txt", "images/task0-feedback-sequence.png",
        "logs/inference-cleanup.json", "analysis/run-provenance.md",
        "analysis/blog-evidence.md", "analysis/annotation-method.md",
        "scripts/reproduce.sh", "scripts/validate_rollouts.py",
        "scripts/launch-rollouts.sh", "scripts/run_rollouts.py", "scripts/sim_step.py",
        "scripts/infer-requirements.txt", "logs/infer-freeze.txt", "logs/sim-freeze.txt",
        "logs/rollouts.log",
    ]
    for relative in provenance_files:
        source = source_root / relative
        if source.exists():
            files.append(copy_file(source, f"provenance/{relative}"))
    manifest["execution_note"] = "Both task summaries were written and validated before a launcher-tail '--attempt: command not found' error after collection. The original log is retained in the source artifacts. The reproduction launcher was corrected to use a snapshot with syntax checking."
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    readme = """# PEAR first-hand simulation evidence

This is new inference from the formal public mit-han-lab/Qwen3.8-27B-PEAR
checkpoint, revision 65176e435e5fa80a059ebfafaf8215e6ad00a83e. It is not the
authors' evaluation log or a reproduction of their benchmark success rate.

The snapshot contains all nine completed turns of LIBERO Spatial task 0,
trial 0. It includes raw reasoning, final action, complete response, generated
and prompt token IDs, rendered prompt, observations and controller feedback.
LIBERO returns success=true, done=true, reward=1 after 113 native steps and
9507 generated tokens in nine rounds. This is one example, not an accuracy
estimate. The final action lowers z by 16 cm and keeps the gripper command
unchanged. Its measured gap is 1.0 cm. No extra release or model completion
announcement is claimed. No terminal RGB is returned by the wrapper.
No measured depth map or
calibrated FOV was supplied to the model. The input images are 512 by 512 pixels.
The model's 480-pixel image and 90-degree FOV are its own assumptions.

Upstream vLLM 0.35.0 runs unquantized BF16 TP2, including a cast of the original
FP32 vision weights to BF16. Official optimized PEAR inference preserves FP32
vision weights. This run also uses local context and token limits. It cannot be
claimed to reproduce the official engine token for token. Exact revisions,
generation settings and differences are recorded in manifest.json.

2803 generated tokens in turn 000 includes reasoning and final action output.
2744 token IDs precede the closing thinking marker in turn 000, and 429 in turn
001. The marker is excluded. This count is for the whole reasoning prefix,
not a count of tokens categorized as spatial reasoning.
"reached" is the controller outcome for a requested motion, not task success.
The first feedback has done=false and zero rewards.
Only measured state and RGB enter subsequent model observations. Simulator
reward, outcome and native actions are saved for audit and are not supplied
to the model as additional observations.

Files under raw/ were copied without changing their bytes. SHA256 hashes in
manifest.json allow them to be checked against the source snapshot. Original
JSON retains filenames and paths reported by the run. The article's analysis
does not assign a dataset-wide spatial-reasoning fraction from this example.
"""
    (OUT / "README.md").write_text(readme)
    if args.additional_run:
        with (OUT / "README.md").open("a") as handle:
            handle.write("\nA second complete task is retained under raw/task1/ and reported separately\nin manifest.json. Task 1 has eight rounds, 121 native steps and 7366 generated\ntokens, satisfying LIBERO's criterion. Two examples are not an accuracy estimate.\n")

    body = """<header><a href="../#tools">← 返回文章</a><span>可核验的原始记录</span></header>
<h1>PEAR 在这一轮里，怎样估计空间？</h1>
<p class="lead">任务是拿起盘子与小烤碗之间的黑碗，再放到盘子上。完整九轮的输入、CoT、动作和仿真记录可下载，下面逐行展开前两轮的空间推理。</p>
<p class="notice">这是独立仿真生成的一个成功样例。九轮、113 个原生步后满足 LIBERO 放置判据。末次仅下降并保持夹爪命令，没有额外松爪或终止后 RGB，也没有模型自主确认完成。模型写出的 480×480 和 90° 视场角均为其假设，实际图像为 512×512。</p>
<div class="downloads"><a href="pear-rollouts.zip">下载完整日志与图像 ZIP</a><a href="manifest.json">设置与 SHA256</a><a href="README.md">数据说明</a></div>
<p><a href="spatial/">Spatial 全10任务 · 原始 CoT、两项截断与全部视频</a></p>
<nav aria-label="证据目录"><a href="#turn-000">Turn 000</a><a href="#turn-001">Turn 001</a><a href="#setup">生成设置</a></nav>
"""
    body += '<section id="task-summary"><h2>完整任务记录</h2><div class="turn-table"><table><thead><tr><th>轮次</th><th>Thinking token</th><th>完整生成 token</th><th>本轮原生步</th><th>控制器结果</th><th>原始 CoT</th></tr></thead><tbody>'
    for turn in turns:
        generation = read_json(run / turn / "generation.json")
        transition = read_json(run / turn / "transition.json")
        count = manifest["observations"].get("thinking_tokens_before_end_marker", {}).get(turn, "—")
        feedback = transition["feedback"]
        body += f'<tr><td>{turn}</td><td>{count}</td><td>{generation["generated_tokens"]}</td><td>{feedback["executed"]}</td><td>{html.escape(feedback["outcome"])}</td><td><a href="raw/{turn}/thinking.txt">全文</a></td></tr>'
    body += '</tbody></table></div>'
    body += paragraph('整项任务生成 9,507 token，没有触发 token、上下文或轮数上限。末次 done=true、reward=1 来自 LIBERO 自动判据。中间的 reached 或 stopped 只描述单次动作结果。')
    body += '<p><a href="raw/summary.json">原始任务 summary.json</a></p></section>'
    if args.additional_run:
        task = manifest["additional_task"]["summary"]
        text = (args.additional_run / "turn-001/thinking.txt").read_text()
        quote = "Angle_y = atan(150/240) = 32°, offset = 27.3*tan(32°) = 17.2 cm. y target ≈ 20.5 + 17.2 ≈ 37.7."
        assert quote in text
        body += '<section id="task1"><h2>第二个任务也保留</h2>'
        body += paragraph(f'第二项任务是拿起小烤碗旁的黑碗并放到盘子上。{task["turns"]} 轮、{task["native_steps"]} 个原生步、{task["generated_tokens"]:,} 个生成 token 后满足 LIBERO 自动放置判据。末次仍是下降并保持夹爪命令，没有额外终止后 RGB 或模型完成声明。')
        body += '<blockquote>' + html.escape(quote) + '</blockquote>'
        body += paragraph('Turn 001 中的三角计算也依赖模型假设的距离与焦距。原文使用 Depth 一词，并不表示收到深度图。两个样例均完整保留，不能用来估计整体成功率或空间推理比例。')
        body += '<p><a href="raw/task1/turn-001/thinking.txt">第二任务原始 CoT</a> · <a href="raw/task1/summary.json">原始 summary</a></p></section>'
    for i, turn in enumerate(TURN_NAMES):
        observation = f"observation-{i:03d}"
        later = read_json(run / f"observation-{i+1:03d}/feedback.json")
        generation = read_json(run / turn / "generation.json")
        action = read_json(run / turn / "action.json")
        lines = (run / turn / "thinking.txt").read_text().splitlines()
        body += f'<section id="{turn}"><h2>{turn.upper()}</h2>'
        body += paragraph(f'生成 token {generation["generated_tokens"]:,}，包含 thinking 与最终动作。')
        if validation.exists():
            count = manifest["observations"]["thinking_tokens_before_end_marker"][turn]
            body += paragraph(f'结束 thinking 标记之前有 {count:,} 个 token，标记本身不计入。此计数覆盖整段 thinking，没有把它全部标为空间推理。')
        body += '<div class="views">'
        for view, label in [("agentview", "固定相机"), ("wrist", "腕部相机")]:
            body += f'<figure><img src="raw/{observation}/{view}.png" width="512" height="512" loading="lazy" alt="{turn} 输入的{label}，512×512"><figcaption>{label} · 512 × 512</figcaption></figure>'
        body += '</div>'
        if i == 0:
            body += paragraph('L30 把图像方向映射到机器人坐标。L60–66 假设视场角、像素尺度与相机中心位置，再估计目标坐标。L78 改为较保守的位移。最终 JSON 为 x +12、y +20 cm，与 CoT 最后的 x +13、y +21 并不一致，执行依据是 JSON。')
        else:
            body += paragraph('新图像和实测状态进入上下文后，L1–7 重新定位黑碗。L5 继续沿用上一轮未经校验的尺度，L13 决定 x +2、y +4 cm。这是观测更新后的再次估计，不能证明估计几何已经正确。')
        body += '<details open><summary>完整 thinking · 原文与行号</summary><div class="raw-lines">'
        for n, line in enumerate(lines, 1):
            ident = f"{turn}-L{n}"
            body += f'<div class="raw-line" id="{ident}"><a href="#{ident}" class="line-number">{n}</a><span>{html.escape(line) or " "}</span></div>'
        body += '</div></details><div class="action-feedback"><div><h3>实际输出动作</h3><pre>'
        body += html.escape(json.dumps(action, ensure_ascii=False, indent=2))
        body += '</pre></div><div><h3>下一次仿真反馈</h3><pre>'
        feedback = {k: later[k] for k in ["state", "executed", "outcome", "done"]}
        feedback["rewards"] = later["rewards"]
        body += html.escape(json.dumps(feedback, ensure_ascii=False, indent=2))
        body += '</pre></div></div>'
        body += f'<p><a href="raw/{turn}/thinking.txt">原始 thinking.txt</a> · <a href="raw/{turn}/generation.json">原始生成与 token IDs</a> · <a href="raw/{turn}/transition.json">动作与完整反馈</a></p></section>'
    setup = {
        "model": metadata["model"], "revision": metadata["revision"],
        "pear_commit": metadata["pear_commit"], "libero_commit": metadata["libero_commit"],
        "runtime": {k: metadata[k] for k in ["dtype", "quantization", "vllm", "transformers", "torch", "tensor_parallel_size"]},
        "sampling": {k: metadata[k] for k in ["temperature", "top_p", "top_k", "seed", "reasoning_effort"]},
        "limits": {k: metadata[k] for k in ["max_tokens_per_turn", "max_turns", "max_model_len", "max_native_steps"]},
        "sim_seed": metadata["sim_seed"],
    }
    body += '<section id="setup"><h2>生成设置与适用范围</h2>'
    body += '<p><a href="raw/provenance/analysis/results.json">最终两项结果</a> · <a href="raw/provenance/transcripts/task0.txt">Task 0 可读全文</a> · <a href="raw/provenance/transcripts/task1.txt">Task 1 可读全文</a> · <a href="raw/provenance/README.md">完整复现说明</a> · <a href="raw/provenance/scripts/reproduce.sh">复现入口</a></p>'
    body += paragraph('使用上游 vLLM 的 BF16 推理。原权重中的 FP32 视觉参数被转为 BF16，区别于官方保留视觉 FP32 的优化推理引擎。上下文与生成预算也采用本次配置，因此这些记录用于分析这个样例，不能作为论文准确率或速度的复现。')
    body += paragraph('模型每轮获得实测 state 与 RGB 历史。reward、outcome 和原生控制动作保存在审计文件中，没有作为额外观测喂给模型。')
    body += paragraph('两项记录写入并通过校验之后，launcher 尾部出现 --attempt: command not found 报错。原始日志保留，复现入口已改为执行固定快照并检查语法。该尾部错误不改变已完成的两项原始记录。')
    body += '<pre>' + html.escape(json.dumps(setup, ensure_ascii=False, indent=2)) + '</pre></section>'
    css = """*{box-sizing:border-box}html{scroll-padding-top:20px}body{margin:0;background:#fff;color:#3c4043;font:16px/1.8 Arial,'Noto Sans CJK SC',sans-serif}main{max-width:1000px;margin:auto;padding:32px 28px 70px}header{display:flex;justify-content:space-between;gap:20px;font-size:13px;color:#5f6368;margin-bottom:32px}h1{font-size:30px;line-height:1.4;color:#202124}h2{font-size:25px;color:#202124}h3{font-size:16px}a{color:#185abc;text-underline-offset:3px}a:focus-visible,summary:focus-visible{outline:2px solid #1a73e8;outline-offset:3px}.lead{font-size:18px}.notice{background:#f5f8fe;border-left:3px solid #1a73e8;padding:15px 18px;font-size:14px}.downloads,nav{display:flex;flex-wrap:wrap;gap:12px 24px;margin:20px 0;font-size:14px}section{margin:45px 0}.views{display:grid;grid-template-columns:1fr 1fr;gap:20px}figure{margin:0}img{display:block;width:100%;height:auto;border-radius:8px;border:1px solid #e8eaed}figcaption{font-size:12px;color:#5f6368;padding-top:7px}details{margin:25px 0}summary{cursor:pointer;color:#185abc;font-weight:600}.raw-lines{border:1px solid #e8eaed;border-radius:8px;margin-top:15px;overflow:hidden}.raw-line{display:grid;grid-template-columns:40px minmax(0,1fr);gap:12px;padding:8px 14px 8px 0;font:13px/1.7 ui-monospace,monospace}.raw-line:nth-child(even){background:#f8f9fa}.raw-line:target{background:#e8f0fe;outline:1px solid #1a73e8}.raw-line span{white-space:pre-wrap;overflow-wrap:anywhere}.line-number{text-align:right;color:#80868b;text-decoration:none}pre{font:12px/1.7 ui-monospace,monospace;white-space:pre-wrap;overflow-wrap:anywhere;background:#f8f9fa;padding:17px;border-radius:8px}.turn-table{overflow-x:auto}table{border-collapse:collapse;font-size:13px;min-width:650px;width:100%}td,th{text-align:left;padding:9px 12px;border-bottom:1px solid #e8eaed;white-space:nowrap}.action-feedback{display:grid;grid-template-columns:1fr 1fr;gap:20px}@media(max-width:600px){main{padding:23px 18px 50px}h1{font-size:25px}.lead{font-size:16px}.views,.action-feedback{grid-template-columns:1fr}.raw-line{font-size:12px;grid-template-columns:29px 1fr;gap:9px;padding-right:9px}.notice{font-size:13px}}"""
    document = f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>PEAR 原始 CoT 与仿真反馈</title><style>{css}</style></head><body><main>{body}</main></body></html>'
    (OUT / "index.html").write_text(document)
    with zipfile.ZipFile(OUT / "pear-rollouts.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted((OUT / "raw").rglob("*")):
            if path.is_file():
                archive.write(path, path.relative_to(OUT))
        for name in ["manifest.json", "README.md"]:
            archive.write(OUT / name, name)
    print(f"Verified {len(files)} copied files and {len(QUOTE_SPANS)} exact quote spans")
    print(f"Evidence saved to {OUT}")


if __name__ == "__main__":
    main()
