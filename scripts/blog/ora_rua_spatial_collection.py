"""Package all ten recorded Spatial tasks without dropping capped generations.

Preserves raw source bytes and video hashes. No model inference is performed.
"""

import argparse
import hashlib
import html
import json
from pathlib import Path
import shutil
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "public/blog/2026-12-ora-rua/pear-evidence/spatial"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    source = args.source.resolve()
    expanded = source / "expanded"
    result = json.loads((expanded / "results.json").read_text())
    validation = json.loads((expanded / "outputs/validation.json").read_text())
    assert not result["errors"] and not validation["errors"]
    assert len(result["tasks"]) == 10
    assert sum(t["turns"] for t in result["tasks"]) == result["total_turns"] == 87
    assert sum(bool(t["success"]) for t in result["tasks"]) == 8
    assert [t["task_id"] for t in result["tasks"] if not t["success"]] == [4, 8]
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = {"kind": "independent_public_checkpoint_simulation_collection", "source": str(source),
                "tasks": 10, "trial": 0, "turns": 87, "successes": 8,
                "capped_task_ids": [4, 8], "files": []}

    def copy(src, relative):
        target = OUT / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, target)
        sha = digest(target)
        assert sha == digest(src)
        manifest["files"].append({"path": str(relative), "sha256": sha, "bytes": target.stat().st_size,
                                  "source": str(src)})

    for name in ["results.json", "scope.json", "all-turns.jsonl", "README.md", "VIDEO-SHA256SUMS", "all-task-videos.zip"]:
        copy(expanded / name, name)
    for relative in ["outputs/validation.json", "outputs/run-metadata.json", "logs/inference-cleanup.json"]:
        copy(expanded / relative, f"provenance/{Path(relative).name}")
    for script in sorted((expanded / "scripts").glob("*")):
        if script.is_file() and script.suffix in {".py", ".sh"}:
            copy(script, f"provenance/scripts/{script.name}")
    rows, cards = [], []
    for task in result["tasks"]:
        task_id = task["task_id"]
        run = source / task["raw_dir"]
        summary = json.loads((source / task["summary"]).read_text())
        assert summary["success"] == task["success"]
        assert summary["turns"] == task["turns"]
        if not task["success"]:
            assert summary["end_reason"] == "per_turn_token_cap"
        turn_paths = sorted(run.glob("turn-*"))
        assert len(turn_paths) == task["turns"]
        assert sum(json.loads((p / "generation.json").read_text())["generated_tokens"] for p in turn_paths) == task["generated_tokens"]
        for path in sorted(run.rglob("*")):
            if path.is_file() and path.suffix in {".json", ".txt", ".png"}:
                copy(path, f"raw/task{task_id}/{path.relative_to(run)}")
        copy(expanded / f"transcripts/task{task_id}.txt", f"transcripts/task{task_id}.txt")
        video = expanded / task["video"]
        assert digest(video) == task["video_sha256"]
        replay = json.loads((expanded / f"videos/task{task_id}.json").read_text())
        assert replay["all_states_equal"] and not replay["all_saved_images_equal"]
        copy(video, task["video"])
        copy(expanded / f"videos/task{task_id}.json", f"videos/task{task_id}.json")
        poster = OUT / f"posters/task{task_id}.jpg"
        poster.parent.mkdir(exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-frames:v", "1",
                        "-vf", "scale=640:-2", "-q:v", "3", str(poster)], check=True)
        status = "满足 LIBERO 判据" if task["success"] else "单轮 token 上限截断"
        status_class = "success" if task["success"] else "capped"
        rows.append(f'<tr><td><a href="#task{task_id}">{task_id}</a></td><td>{status}</td><td>{task["turns"]}</td><td>{task["generated_tokens"]:,}</td><td><a href="raw/task{task_id}/summary.json">summary</a></td></tr>')
        cards.append(f'''<section class="task" id="task{task_id}"><div class="task-heading"><h2>Task {task_id}</h2><span class="{status_class}">{status}</span></div>
<p class="instruction">{html.escape(task['instruction'])}</p>
<video controls playsinline preload="none" poster="posters/task{task_id}.jpg" src="videos/task{task_id}.mp4" aria-label="Task {task_id} 双视角原生动作重放"></video>
<p class="stats">{task['turns']} 轮 · {task['native_steps']} 个原生控制步 · {task['generated_tokens']:,} 个生成 token</p>
<p class="links"><a href="transcripts/task{task_id}.txt">完整 CoT 与动作</a><a href="raw/task{task_id}/summary.json">原始 summary</a><a href="videos/task{task_id}.json">重放校验</a></p></section>''')
    copy(expanded / "videos/all-10-tasks.mp4", "videos/all-10-tasks.mp4")
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json",
                            str(OUT / "videos/all-10-tasks.mp4")], capture_output=True, text=True, check=True)
    seconds = float(json.loads(probe.stdout)["format"]["duration"])
    manifest["compilation_seconds"] = seconds
    manifest["limits"] = {
        "scope": "One trial per task, local budgets and a different runtime from the paper. This is not a paper benchmark reproduction.",
        "runtime": "Task 0/1 sequential generation on rp-4090-48-4. Task 2–9 round batching on rp-4090-48-5. Same formal revision, BF16 TP2; not token-identical execution.",
        "video": "20 Hz native-action replay omits inference waiting, adds a one-second hold and may render terminal frames not supplied to the model.",
        "images": "Replay robot states agree. Rerendered pixels differ from saved model-input PNGs, which remain in raw/.",
        "capped_thinking_counts": "Task 4/8 retain all generated token IDs. A count of tokens before a closing thinking marker does not include an unterminated thinking suffix."
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    raw_zip = OUT / "all-raw-records.zip"
    with zipfile.ZipFile(raw_zip, "w", zipfile.ZIP_DEFLATED) as archive:
        for folder in ["raw", "transcripts", "provenance"]:
            for path in sorted((OUT / folder).rglob("*")):
                if path.is_file():
                    archive.write(path, path.relative_to(OUT))
        for name in ["manifest.json", "results.json", "scope.json", "README.md", "all-turns.jsonl"]:
            archive.write(OUT / name, name)
    css = '''*{box-sizing:border-box}html{scroll-padding-top:20px}body{margin:0;background:#fff;color:#3c4043;font:16px/1.8 Arial,"Noto Sans CJK SC",sans-serif}main{max-width:1100px;margin:auto;padding:30px 28px 65px}a{color:#185abc;text-underline-offset:3px}header{display:flex;justify-content:space-between;gap:15px;font-size:13px;color:#5f6368;margin-bottom:30px}h1{font-size:32px;line-height:1.4;color:#202124}h2{font-size:21px;color:#202124;margin:0}p{margin:15px 0}.note{font-size:13px;color:#5f6368}.notice{background:#f5f8fe;padding:17px 20px;border-left:3px solid #1a73e8;font-size:14px}.links{display:flex;gap:12px 22px;flex-wrap:wrap;font-size:13px}.table-wrap{overflow-x:auto;margin:27px 0}table{width:100%;border-collapse:collapse;font-size:13px;min-width:600px}td,th{text-align:left;padding:10px 14px;border-bottom:1px solid #e8eaed;white-space:nowrap}th{background:#f8f9fa}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:25px}.task{border:1px solid #e8eaed;border-radius:9px;padding:20px;min-width:0}.task-heading{display:flex;align-items:center;justify-content:space-between;gap:12px}.success,.capped{font-size:11px;border-radius:15px;padding:3px 9px;background:#e8f0fe;color:#185abc}.capped{background:#fce8e6;color:#a52714}.instruction{font-size:14px;line-height:1.65;min-height:70px}.stats{font-size:12px;color:#5f6368}video{display:block;width:100%;height:auto;border-radius:7px;background:#f8f9fa}.overview{margin:28px 0 35px}.overview video{max-height:550px}details{font-size:14px;margin:20px 0}summary{cursor:pointer;color:#185abc}a:focus-visible,summary:focus-visible{outline:2px solid #1a73e8;outline-offset:4px}@media(max-width:700px){main{padding:22px 18px 50px}h1{font-size:27px}.grid{grid-template-columns:1fr}.task{padding:16px}.instruction{min-height:0}.notice{padding:14px;font-size:13px}}'''
    body = f'''<header><a href="../../#tools">← 返回文章</a><a href="../">精读空间推理原文</a></header>
<h1>PEAR · LIBERO-Spatial 全部 10 项任务</h1>
<p>每项 trial 0，完整保留 87 轮生成。8 项满足 LIBERO 自动成功判据，Task 4 与 8 在单轮 8,192 token 上限处截断，未被删除或重试。</p>
<div class="notice">这组记录用于分析 CoT 与闭环行为。每项仅一个初始状态，采用本地生成预算、BF16 视觉权重和不同于论文的推理环境，不能作为论文基准成功率复现。成功仅指模拟器返回的判据。</div>
<p class="links"><a href="all-raw-records.zip">下载全部原始记录</a><a href="all-task-videos.zip">下载全部视频 ZIP</a><a href="all-turns.jsonl">87 轮生成数据</a><a href="manifest.json">文件哈希与范围</a><a href="results.json">全部结果</a></p>
<div class="overview"><h2>顺序合辑 · {seconds:.2f} 秒</h2><p class="note">20 Hz 原生动作仿真重放，省略模型推理等待，不能据视频时长判断完整任务耗时。</p><video controls playsinline preload="none" poster="posters/task0.jpg" src="videos/all-10-tasks.mp4" aria-label="全部十项任务双视角重放合辑"></video></div>
<details><summary>重放画面与原始观测有什么区别？</summary><p>重放逐轮机器人 state 与保存状态一致，重渲染 RGB 存在像素差异。模型实际输入是 raw/ 中保留的原始 PNG。额外渲染的终帧没有作为模型观测，视频也不能证明模型自主确认完成。末次夹爪命令与终止方式以各项 summary 和 action 为准。</p><p>前两项复用此前逐项生成的记录，后八项采用同轮批处理。新增记录的耗时字段是 batch round 的耗时，不能当作单请求延迟。精确设置与验证在下载包和各项元数据中。</p></details>
<div class="table-wrap" role="region" aria-label="十项任务完整结果" tabindex="0"><table><thead><tr><th>任务</th><th>结局</th><th>轮数</th><th>生成 token</th><th>原始记录</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
<div class="grid">{''.join(cards)}</div>'''
    (OUT / "index.html").write_text(f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>PEAR 全10任务原始记录与视频</title><style>{css}</style></head><body><main>{body}</main></body></html>')
    for file in manifest["files"]:
        assert digest(OUT / file["path"]) == file["sha256"]
    print(f"Packaged 10 tasks, 87 turns, 8 successes and 2 capped runs. Verified {len(manifest['files'])} file hashes.")


if __name__ == "__main__":
    main()
