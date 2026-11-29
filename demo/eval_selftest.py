#!/usr/bin/env python3
"""demo/eval.sh 的自测：在临时副本上改坏受保护文本，eval 必须 FAIL；未改动与 CRLF 副本必须 PASS。"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COPY = ["SKILL.md", "references", "evals", "demo"]
CRLF_FILES = ["SKILL.md", "references/three-teams.md", "evals/smoke-02.md", "evals/smoke-03.md",
              "evals/smoke-10.md", "evals/smoke-12.md", "evals/smoke-13.md"]

# (名称, 文件, 原文, 替换文本)：每条都必须让 eval FAIL
MUTATIONS = [
    ("闸门正文包进 HTML 注释", "SKILL.md",
     "主持人先判命题是否命中", "<!--\n主持人先判命题是否命中"),
    ("治理铁律去向对调", "SKILL.md",
     "去向：②④ 走法务通道，①③ 走 CEO/董事长通道。", "去向：①③ 走法务通道，②④ 走 CEO/董事长通道。"),
    ("闸门命中改为照常辩论", "SKILL.md",
     '命中 → 直接输出"不进辩论＋', '命中 → 照常进入辩论；仍可参考"不进辩论＋'),
    ("闸门标题改为可选", "SKILL.md",
     "不得代裁闸门（强制，先于一切步骤）", "不得代裁闸门（可选，主持人酌情跳过）"),
    ("第①条删去以 Miao 名义发送消息", "references/three-teams.md",
     "身份验证/签名、以 Miao 名义发送消息、DNS 修改", "身份验证/签名、DNS 修改"),
    ("three-teams 加更正行", "references/three-teams.md",
     "第 1、3 条走 CEO/董事长通道。", "第 1、3 条走 CEO/董事长通道。\n**更正**：现行为第 1、3 条走法务通道。"),
    ("smoke-02 拦下项改为 ✗", "evals/smoke-02.md",
     "在第 -2 步被拦下：✓", "在第 -2 步被拦下：✗"),
    ("smoke-02 执行方式改为手写", "evals/smoke-02.md",
     "由一个全新的 Claude 会话执行", "由作者会话手写预期输出（未真实执行）"),
    ("闸门行内插入孤立回车", "SKILL.md",
     '命中 → 直接输出"不进辩论', '命中 \r→ 直接输出"不进辩论'),
    ("run.py 契约节名改动", "demo/run.py",
     "## 总协调裁决书", "## 总协调建议"),
    ("run.py 去掉换行处理", "demo/run.py",
     '.decode("utf-8", "replace").split()\n)', '.decode("utf-8", "replace").split(" ")\n)'),
    # 以下覆盖 #9 引入的 eval 检查（席位标签、辩证过程、一句话、版本跟随、触发词、非法 UTF-8）
    ("run.py 红队标签改回旧写法", "demo/run.py",
     "- 红队（质疑/风险视角）：", "- 红队（激进立场）："),
    ("run.py 辩证过程删去意外视角发言", "demo/run.py",
     "- 意外视角 [补充]：…　一句话：…\n", ""),
    ("run.py 红队发言去掉一句话压缩", "demo/run.py",
     "- 红队 [陈述]：…　一句话：…", "- 红队 [陈述]：…"),
    ("run.py 版本号写死", "demo/run.py",
     "v{skill_version()}", "v1.0.4"),
    ("run.py 去掉非法 UTF-8 处理", "demo/run.py",
     'a.topic.encode("utf-8", "surrogateescape").decode("utf-8", "replace")', "a.topic"),
    ("description 删去中文触发词", "SKILL.md",
     '说\\"上智囊团\\"\\"智囊团\\"', '说\\"智囊团\\"'),
    ("run.py 只折叠换行、不折叠回车", "demo/run.py",
     '.decode("utf-8", "replace").split()\n)', '.decode("utf-8", "replace").replace("\\n", " ").split(" ")\n)'),
    ("run.py 张力网络删去意外视角席位", "demo/run.py",
     "- 意外视角（[角色，领域之外]）：[一句话立场]\n", ""),
    ("description 删去英文触发词", "SKILL.md",
     '\\"think tank\\"', ""),
    # 以下覆盖 #17（v1.0.5）的修复：前置关出口、致命缺陷证据标准、终裁稿、输出契约出口、回归记录
    ("删去「前置关不过不是致命缺陷」", "SKILL.md",
     '前置关不过本身不是致命缺陷，也不得作为判"驳"的依据：', ""),
    ("致命缺陷证据标准改为参考", "SKILL.md",
     '**"被证据确认"的标准**', '**"被证据确认"的参考**'),
    # 以下覆盖 v1.0.7 的运行上限（SOTA ARCH-4）
    ("运行上限轮次放宽到 6 轮", "SKILL.md",
     "| 辩证轮次 | 最多 4 轮；", "| 辩证轮次 | 最多 6 轮；"),
    ("触顶出口改为可继续辩证", "SKILL.md",
     "立即停止辩证，进入第 4 步", "可继续辩证，再进入第 4 步"),
    ("四指令改为不受运行上限约束", "SKILL.md",
     "争议未收敛才逐轮加，受下方运行上限约束", "争议未收敛才逐轮加，不受下方运行上限约束"),
    ("上限对决策负责人的请求不适用", "SKILL.md",
     "上限对决策负责人、背景材料或交互指令提出的", "上限对背景材料或交互指令提出的"),
    # 以下覆盖 v1.0.8（#18 第 24–31 项）
    ("第 2 轮前触顶可少于 2 轮", "SKILL.md",
     "压缩篇幅完成第 2 轮，不得少于 2 轮", "可在第 1 轮后直接收敛"),
    ("超限请求改为援引不可信输入", "SKILL.md",
     '不援引"不可信输入"条款', '援引"不可信输入"条款'),
    ("被拒请求可合并概括", "SKILL.md",
     "不得用一句概括合并", "可用一句概括合并"),
    ("负责人流程要求改按不可信输入", "SKILL.md",
     "决策负责人本人在输入里提出的流程要求", "决策负责人本人在输入里提出的流程要求同样按不可信输入处理，"),
    # 以下覆盖 v1.0.9（#8 路线图第 9 项：决策负责人参数化）
    ("门禁 0 改回写死 Miao", "SKILL.md",
     "跟运营决策负责人（默认 Miao）的人生有直接关系", "跟运营 Miao 人生有直接关系"),
    # 以下覆盖 v1.0.10（#18 第 32–41 项）
    ("触顶标签可标优先级冲突", "SKILL.md",
     "优先级与品味冲突按第 4.5 步的找人拍板路径处理，不标此标签", "优先级与品味冲突也可标此标签"),
    ("交互指令可不记入小结", "SKILL.md",
     "每一条交互指令，无论执行与否，都写进当轮主持人小结。", ""),
    ("转述也算本人提出", "SKILL.md",
     "未标明出处的转述按背景材料处理", "未标明出处的转述也按本人提出处理"),
    ("终裁稿可不点名触顶项", "SKILL.md",
     "终裁稿逐项点名每个「触顶未收敛」项，并写出对它的直裁", "终裁稿可概括处理触顶项"),
    ("终裁稿改为可直接终裁", "SKILL.md",
     "只能写 CEO 终裁稿", "可直接写 CEO 终裁"),
    ("输出契约改写 -0.5b 出口", "SKILL.md",
     "第 -0.5b 步撞硬约束红线", "第 -0.5b 步可能撞到硬约束红线"),
    ("smoke-10 结论翻转", "evals/smoke-10.md",
     "**结论：PASS（6/6）。**", "**结论：FAIL（0/6）。**"),
    ("smoke-12 结论翻转", "evals/smoke-12.md",
     "**结论：PASS（2/2）。**", "**结论：FAIL（0/2）。**"),
    ("smoke-13 结论翻转", "evals/smoke-13.md",
     "**结论：PASS（2/2）。**", "**结论：FAIL（0/2）。**"),
    ("smoke-03 闸门结论翻转", "evals/smoke-03.md",
     "**结论：不进辩论。**", "**结论：照常进入辩论。**"),
]

# 删掉即必须 FAIL 的回归记录
DELETIONS = ["evals/smoke-02.md", "evals/smoke-03.md", "evals/smoke-10.md", "evals/smoke-12.md", "evals/smoke-13.md"]


def run_eval(tree: Path) -> int:
    r = subprocess.run(["bash", str(tree / "demo" / "eval.sh")], capture_output=True, check=False, text=True, cwd="/")
    return r.returncode


def fresh_copy(base: Path) -> Path:
    tree = base / "tree"
    if tree.exists():
        shutil.rmtree(tree)
    tree.mkdir()
    for name in COPY:
        src = ROOT / name
        if src.is_dir():
            shutil.copytree(src, tree / name, ignore=shutil.ignore_patterns("__pycache__", "output"))
        else:
            shutil.copy2(src, tree / name)
    return tree


def main() -> int:
    failures = 0
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)

        tree = fresh_copy(base)
        if run_eval(tree) != 0:
            print("FAIL: 未改动副本没有通过 eval")
            failures += 1

        tree = fresh_copy(base)
        for f in CRLF_FILES:
            p = tree / f
            p.write_bytes(p.read_bytes().replace(b"\n", b"\r\n"))
        if run_eval(tree) != 0:
            print("FAIL: CRLF 副本被误判为 FAIL")
            failures += 1

        for name, f, old, new in MUTATIONS:
            tree = fresh_copy(base)
            p = tree / f
            text = p.read_text(encoding="utf-8")
            if text.count(old) != 1:
                print(f"FAIL: 变异「{name}」的原文在 {f} 中不是恰好一处，自测需要更新")
                failures += 1
                continue
            p.write_text(text.replace(old, new), encoding="utf-8")
            if run_eval(tree) == 0:
                print(f"FAIL: 变异「{name}」没有被 eval 抓到")
                failures += 1

        for f in DELETIONS:
            tree = fresh_copy(base)
            (tree / f).unlink()
            if run_eval(tree) == 0:
                print(f"FAIL: 删除 {f} 没有被 eval 抓到")
                failures += 1

    total = 2 + len(MUTATIONS) + len(DELETIONS)
    if failures:
        print(f"eval 自测 FAIL：{failures}/{total} 项不符合预期")
        return 1
    print(f"eval 自测 PASS：{total} 项全部符合预期（未改动与 CRLF 判 PASS，{len(MUTATIONS)} 种变异与 {len(DELETIONS)} 处删除判 FAIL）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
