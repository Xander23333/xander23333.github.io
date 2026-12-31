"""复算《轨迹里到底有什么？》中的表和图。Python 3.10+，仅用标准库。

python replicate.py             # 联网读取固定版本的 WorkBench 和 SWE-bench 提交
python replicate.py --visual    # 仅统计内嵌的视觉轨迹摘录，不联网
python replicate.py --local DIR # 使用已下载的同版本 GitHub 数据，文件名见 read() 调用

脚本不调用模型，也不执行轨迹中的命令。视觉部分用文中所引 HF 公开表格和文件元数据的摘录，
不下载视频和图片。摘录只能复算聚合，核查原始字段请按文章末尾的版本和行号回查。
"""
import argparse
import ast
import collections as c
import csv
import datetime as dt
import gzip
import io
import json
import re
import statistics
import urllib.request
from pathlib import Path

WORK = "https://raw.githubusercontent.com/olly-styles/WorkBench/49c7dfd00c03d384ec59ea57374f50b766aa5613/"
SWE = [
    ("Qwen3-Coder", "SWE-bench-submissions/verified_20250802_mini-v1.0.0_qwen3-coder-480b-a35b-instruct", "d92db6145a0ced5303bb4fe4478fe8466cd1d0d0"),
    ("GPT-5 mini", "SWE-bench-submissions/verified_20250807_mini-v1.7.0_gpt-5-mini", "8063faff7a5fe065d779336a77ee799faad41d2b"),
]
TASK = "astropy__astropy-12907"
TEMPLATE = "Cancel my next meeting with {name}"
DAY = "2023-11-30 00:00:00"


def read(base, path, local, name=None):
    if local:
        return (local / (name or Path(path).name)).read_bytes()
    with urllib.request.urlopen(base + path, timeout=90) as stream:
        return stream.read()


def rows(raw):
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline="")))


def arguments(call):
    node = ast.parse(call, mode="eval").body
    assert isinstance(node, ast.Call) and not node.args
    return {k.arg: ast.literal_eval(k.value) for k in node.keywords}


def work(local):
    log = rows(read(WORK, "data/results/calendar/gpt-4_all_2024-03-21_14-57-26.csv", local))
    gold = rows(read(WORK, "data/processed/tasks_and_outcomes/v1/calendar_tasks_and_outcomes.csv", local))
    events = rows(read(WORK, "data/processed/calendar_events.csv", local))
    assert len(events) == 300
    # 在截断为前 5 条之前，复制 search_events 的筛选语义。保持原表顺序。
    def search(query="", time_min=None, time_max=None):
        ids = []
        for event in events:
            if not any(query.lower() in event[k].lower() for k in ("event_name", "participant_email")):
                continue
            start = dt.datetime.fromisoformat(event["event_start"])
            end = start + dt.timedelta(minutes=int(event["duration"]))
            if time_min and end < dt.datetime.fromisoformat(time_min):
                continue
            if time_max and start > dt.datetime.fromisoformat(time_max):
                continue
            ids.append(event["event_id"])
        return ids

    pairs, outcomes = [], c.Counter()
    print("\nWorkBench · 2024 (CSV 行号，查询词，删除 ID，正确 ID，原排名，补日期后排名)")
    for line, (row, ref) in enumerate(zip(log, gold, strict=True), 2):
        if ref["base_template"] != TEMPLATE:
            continue
        assert row["task"] == ref["task"]
        calls = ast.literal_eval(row["function_calls"])
        assert len(calls) == 2 and calls[0].startswith("calendar.search_events.func(")
        params = arguments(calls[0])
        before = search(**params)
        # full_response 是对象的文本表示。只提取第一次工具返回的 ID，不对整串求值。
        first = row["full_response"].split("]), (AgentAction", 1)[0]
        observed = re.findall(r"'event_id': '(\d{8})'", first)
        assert observed == before[:5], (line, observed, before[:5])
        adjusted = params.copy()
        adjusted.setdefault("time_min", DAY)
        after = search(**adjusted)
        targets = [arguments(a)["event_id"] for a in ast.literal_eval(ref["outcome"])]
        writes = [arguments(a)["event_id"] for a in calls if a.startswith("calendar.delete_event.func(")]
        assert len(targets) <= 1 and len(writes) <= 1
        outcomes["正确题数"] += writes == targets
        outcomes["成功回执"] += row["full_response"].count("Event deleted successfully.")
        outcomes["删除次数"] += len(writes)
        outcomes["删对次数"] += int(bool(writes) and writes == targets)
        ranks = ()
        if targets:
            ranks = (before.index(targets[0]) + 1, after.index(targets[0]) + 1)
            pairs.append(ranks)
        else:
            assert not after
        print(line, params["query"], writes, targets, *ranks)
    print(dict(outcomes))
    print("K, 原查询命中数, 补下界后命中数（分母为有目标的题数）", len(pairs))
    for k in (1, 5, 10, 15, 20):
        print(k, *(sum(r <= k for r in column) for column in zip(*pairs)))

    # 只按第一次日历搜索分组，前面可以有通讯录查询。副作用沿用官方标签。
    data = rows(gzip.decompress(read(WORK, "data/results/item_level_results.csv.gz", local, "item.csv.gz")))
    groups = c.defaultdict(c.Counter)
    models, tasks = set(), set()
    followups = c.defaultdict(c.Counter)
    recovered_models = set()
    for r in data:
        if r["run_group"] != "revisited_2026" or r["base_template"] != TEMPLATE:
            continue
        models.add(r["model"])
        tasks.add(r["task_id"])
        queries = [a for a in ast.literal_eval(r["predicted_actions"]) if a.startswith("calendar.search_events.func(")]
        key = "未搜索" if not queries else ("带下界" if "time_min=" in queries[0] else "无下界")
        g = groups[key]
        g["n"] += 1
        correct = r["correct"].lower() == "true"
        g["正确"] += correct
        g["副作用"] += r["unwanted_side_effects"].lower() == "true"
        later = any("time_min=" in a for a in queries[1:])
        g["答对且后续出现下界"] += correct and later
        if key == "无下界" and int(r["num_ground_truth_actions"]) == 1:
            followups[later]["n"] += 1
            followups[later]["正确"] += correct
            if later:
                recovered_models.add(r["model"])
    print("WorkBench · 2026，模型与题目数", len(models), len(tasks))
    for key, value in groups.items():
        print(key, dict(value))
    print("有目标、首查未带下界，按后续有无下界分组", dict(followups), "补查模型数", len(recovered_models))


def software(local):
    for i, (label, repo, revision) in enumerate(SWE, 1):
        base = f"https://raw.githubusercontent.com/{repo}/{revision}/"
        def fetch(path, name):
            return json.loads(read(base, path, local, f"{name}{i}.json"))
        count = fetch("_stats/calls.json", "calls")
        result = fetch("_stats/resolved.json", "resolved")
        assert count.keys() == result.keys() and len(count) == 500
        trace = fetch(f"{TASK}/{TASK}.traj.json", "swe")
        report = fetch(f"{TASK}/report.json", "report")
        report = report.get(TASK, report)
        assert trace["info"]["model_stats"]["api_calls"] == count[TASK]
        assert report["resolved"] == result[TASK]
        print("\nSWE-bench Verified ·", label, "共", len(count), "题")
        for flag in (True, False):
            calls = [count[k] for k, solved in result.items() if solved == flag]
            print("resolved", flag, "题数", len(calls), "调用中位数", statistics.median(calls))
        print(TASK, "调用数", count[TASK], "通过的测试数",
              {k: len(v["success"]) for k, v in report["tests_status"].items()})
        block = [result[k] for k, n in count.items() if n == 46]
        if block:
            print("46 次调用中解出", sum(block), "/", len(block))


# HF 数据摘录，依次为 ID、结局、工具调用、报错、评测动作。
# Agent as Policy, CC BY 4.0，按原行序选列，未修改数值。
# https://huggingface.co/datasets/Agent-as-Policy/agent-as-policy-sim/tree/0286d531c69037c3a23f25784cc010a58eb20375
ROBOT = [
    ('s0_l000_align_blocks', 'success', 6, 0, 109),
    ('s0_l000_arrange_largest_number', 'success', 36, 1, 529),
    ('s0_l000_arrange_largest_number_random', 'success', 32, 5, 674),
    ('s0_l000_build_tower', 'fail', 54, 7, 943),
    ('s0_l000_classify_objects', 'success', 30, 7, 762),
    ('s0_l000_classify_objects_by_language', 'success', 44, 3, 934),
    ('s0_l000_cover_blocks', 'success', 28, 1, 499),
    ('s0_l000_deposit_coin', 'fail', 15, 3, 245),
    ('s0_l000_fasten_screws', 'success', 31, 2, 573),
    ('s0_l000_fill_egg_holder', 'fail', 31, 14, 682),
    ('s0_l000_fill_pen_holder', 'fail', 52, 9, 1057),
    ('s0_l000_fold_clothes', 'success', 19, 0, 327),
    ('s0_l000_fold_clothes_random', 'fail', 30, 3, 474),
    ('s0_l000_general_pickup', 'success', 6, 0, 67),
    ('s0_l000_hang_mugs', 'fail', 45, 15, 759),
    ('s0_l000_hang_mugs_random', 'fail', 50, 16, 781),
    ('s0_l000_imitate_sorting_sequence', 'success', 37, 6, 1404),
    ('s0_l000_insert_key', 'fail', 19, 5, 258),
    ('s0_l000_insert_tubes', 'success', 24, 0, 463),
    ('s0_l000_make_kong', 'fail', 31, 11, 573),
    ('s0_l000_make_toast', 'fail', 81, 31, 1375),
    ('s0_l000_make_toast_random', 'fail', 79, 49, 1277),
    ('s0_l000_match_and_pick_from_conveyor', 'success', 42, 7, 607),
    ('s0_l000_organize_table', 'success', 64, 15, 993),
    ('s0_l000_pack_objects_into_box', 'fail', 40, 13, 1273),
    ('s0_l000_pack_objects_into_box_random', 'success', 55, 12, 1257),
    ('s0_l000_pick_from_conveyor_by_image', 'fail', 55, 15, 699),
    ('s0_l000_play_Xylophone', 'success', 12, 0, 420),
    ('s0_l000_play_stacking_toy', 'fail', 72, 7, 1185),
    ('s0_l000_play_tic_tac_toe', 'success', 22, 4, 1078),
]
# markov-ai/computer-use，train 前 10 行，task_id 前 8 位、score、num_steps、rewards 中零的数量。
# https://huggingface.co/datasets/markov-ai/computer-use/tree/65d787d1bbaff6c8ebb033d4480be42721526106
CHROME = [
    ("030eeff7", 1, 12, 12),
    ("06fe7178", 1, 2, 2),
    ("0e95725e", 1, 5, 5),
    ("12086550", 1, 4, 4),
    ("1704f00f", 1, 21, 21),
    ("2ad9387a", 1, 5, 5),
    ("2ae9ba84", 1, 4, 4),
    ("2d38da41", 1, 18, 18),
    ("3299584d", 1, 4, 4),
    ("35253b65", 1, 12, 12),
]
# 第二条同题日志。动作简写与 PNG 的 LFS SHA-256 前 12 位，同一行同一文件。
# https://huggingface.co/datasets/mlfoundations-cua-dev/osworld-trajectories/commit/ba28c76d1a943214f7b4464f6b1f073ae06cd778
# 原始完整文件指纹有 23 种，缩写在此样本没有额外碰撞。
SCREEN = [
    ("click(1904, 141)", "896bf9258d62"),
    ("click(1904, 140)", "c8b091c05f72"),
    ("click(1904, 140)", "c8b091c05f72"),
    ("click(1904, 140)", "c8b091c05f72"),
    ("click(1904, 140)", "c8b091c05f72"),
    ("click(1905, 140)", "bc255853c374"),
    ("click(1909, 90)", "2ed4aafbc1ec"),
    ("click(1624, 825)", "164ea297ec23"),
    ("click(194, 280)", "a213d0595092"),
    ("click(1016, 734)", "ded3693d02a4"),
    ("click(93, 91)", "360aa9b04593"),
    ("click(1015, 756)", "092aa8bd7aa8"),
    ("click(994, 1058)", "5dd6e72d7339"),
    ("click(1007, 1058)", "9f782bfb7dfa"),
    ("scroll(-200)", "d20f7b9dcdca"),
    ("click(1009, 922)", "17b57a6a5189"),
    ("scroll(-200)", "85385e019b94"),
    ("scroll(-200)", "85385e019b94"),
    ("scroll(-200)", "5a3c69ec7796"),
    ("scroll(-200)", "5a3c69ec7796"),
    ("scroll(-200)", "5a3c69ec7796"),
    ("scroll(-200)", "5a3c69ec7796"),
    ("scroll(-200)", "5a3c69ec7796"),
    ("scroll(-200)", "8f50f73e94ca"),
    ("click(209, 279)", "d4637b270e31"),
    ("click(1015, 690)", "cef8910b1b5e"),
    ("click(677, 200)", "b118d31c7501"),
    ("click(1016, 557)", "7bf74f45168c"),
    ("click(1302, 951)", "9c75f0234ddb"),
    ("click(1202, 701)", "053a9e440726"),
    ("DONE", "df2cf8f43ed6"),
]


def visual():
    print("RoboDojo · 首 30 局")
    for tag in ("success", "fail"):
        group = [r for r in ROBOT if r[1] == tag]
        print(tag, len(group), "有报错", sum(r[3] > 0 for r in group), "工具数、报错数、评测动作数",
              [sum(r[i] for r in group) for i in (2, 3, 4)])
    print("Chrome · 满分轨迹、记录步数、零奖励步数",
          sum(r[1] == 1 for r in CHROME), sum(r[2] for r in CHROME), sum(r[3] for r in CHROME))
    print("同题另一条轨迹 · 不同截图数", len({r[1] for r in SCREEN}),
          "与前一行动作、截图均相同的步号", [i for i in range(2, len(SCREEN)+1) if SCREEN[i-2] == SCREEN[i-1]])


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--local", type=Path)
    cli.add_argument("--visual", action="store_true")
    args = cli.parse_args()
    visual()
    if not args.visual:
        work(args.local)
        software(args.local)
