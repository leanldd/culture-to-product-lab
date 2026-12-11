#!/usr/bin/env python3
"""Culture-to-Product Lab v1 scoring model.

Scores are 1-5 per dimension. Weighted total is out of 100.
Production feasibility and risk safety also act as veto gates:
a score of 2 or below marks the concept conditional, regardless of total.
"""

import csv
from pathlib import Path

DIMENSIONS = [
    ("文化辨识度与叙事独占性", 18),
    ("动作/结构转译强度", 16),
    ("日常实用性", 14),
    ("审美差异化", 10),
    ("季节延展性", 8),
    ("离开原址后的叙事存活度", 8),
    ("价格带契合度", 8),
    ("传播与分享性", 6),
    ("生产可行性", 6),
    ("低风险性（库存/版权/文化准确性）", 6),
]

# name, suggested price band, scores in DIMENSIONS order, rationale, main risk
CONCEPTS = [
    ("月洞门书立", "¥69–129", [5, 5, 4, 5, 3, 5, 4, 4, 4, 5],
     "书脊成为门洞中的景，借景进入日常使用动作；结构简单、叙事离开园林仍成立。",
     "需证明承重与稳定性，避免只是一块月洞门造型板。"),
    ("太湖石可拼搭摆件", "¥69–129", [5, 5, 3, 5, 2, 5, 3, 5, 3, 5],
     "把叠石做成可拼搭过程，借鉴天宫藻井的可拆结构与考古盲盒的动手体验。",
     "模具与拼搭稳定性成本较高，静态摆件实用性有限。"),
    ("曲廊集章长卷", "¥29–49", [5, 5, 3, 4, 5, 3, 5, 5, 4, 5],
     "沿曲廊路线展开风琴折长卷，集章与植物季相知识结合，仪式感强。",
     "离开真实游览路线后叙事变弱，集章品类已有较多先例。"),
    ("四季植物日历手账", "¥69–129", [4, 3, 5, 4, 5, 4, 4, 4, 4, 5],
     "把园林四季编辑成全年使用的日历手账，实用频率高，季节延展天然成立。",
     "内容编辑工作量大，年份绑定会带来库存时效风险。"),
    ("有名古树植物礼盒", "¥199–249", [5, 3, 3, 4, 4, 3, 3, 4, 2, 3],
     "绑定一株真实古树的保育故事，叙事独占性最强。",
     "虚构展览没有真实古树与合作机构时不成立；活体植物还有养护与运输风险。"),
    ("漏窗光影夜灯", "¥199–249", [5, 5, 4, 5, 3, 4, 3, 5, 2, 4],
     "把漏窗纹样投射到墙面，光影本身就是框景，结构转译强。",
     "电子件、发热与维护风险高，且须避开现成的流麻发光窗组合。"),
    ("芭蕉叶桌面收纳", "¥69–129", [3, 3, 5, 4, 2, 4, 4, 3, 4, 5],
     "日常实用性强，适合桌面场景。",
     "容易退化为叶形贴图，文化辨识度与叙事独占性弱。"),
    ("园林植物香氛", "¥69–129", [3, 2, 4, 4, 5, 4, 4, 4, 3, 4],
     "四季香型延展性好，桂花、荷、梅都有明确季节联想。",
     "香气主观、持久度难控，文化元素容易只剩命名。"),
    ("四季植物刺绣冰箱贴", "¥29–49", [4, 2, 3, 4, 5, 3, 5, 4, 4, 5],
     "价格门槛低、四季系列完整，工艺表现细腻。",
     "品类已被植物园占满，没有具体古树或园林故事会被同质化惩罚。"),
    ("青苔微景观材料包", "¥69–129", [4, 4, 3, 4, 3, 4, 3, 4, 2, 3],
     "动手组装过程有体验感，连接园林微缩景观。",
     "活体养护失败、发芽率与季节限制会直接伤害体验。"),
    ("借景桌面屏风", "¥199–249", [5, 4, 3, 5, 4, 5, 3, 4, 3, 5],
     "用可更换的四季植物画面与框景结构把园林带到桌面，审美与叙事都强。",
     "体积、包装与价格门槛较高，日常实用性弱于书立和手账。"),
    ("园林四季明信片集章本", "¥29–49", [4, 3, 3, 4, 5, 3, 5, 4, 5, 5],
     "生产最容易、价格友好，四季内容完整。",
     "与曲廊集章长卷功能重叠，明信片品类本身同质化严重。"),
]


def total(scores):
    return round(sum(s / 5 * w for s, (_, w) in zip(scores, DIMENSIONS)), 1)


def verdict(scores, score_total):
    # Production feasibility is index 8; low-risk safety is index 9.
    if scores[8] <= 2 or scores[9] <= 2:
        return "有条件保留（触发否决项）"
    if score_total >= 80:
        return "优先验证"
    if score_total >= 70:
        return "保留观察"
    return "暂缓"


def main():
    rows = []
    for name, price, scores, rationale, risk in CONCEPTS:
        t = total(scores)
        rows.append({
            "概念": name,
            "建议价格带": price,
            **{dim: s for (dim, _), s in zip(DIMENSIONS, scores)},
            "总分": t,
            "结论": verdict(scores, t),
            "推荐理由": rationale,
            "主要风险": risk,
        })
    rows.sort(key=lambda r: r["总分"], reverse=True)

    out_dir = Path(__file__).parent
    csv_path = out_dir / "concept-scores-v1.csv"
    with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    md = ["# 《借景》候选概念评分 v1", "",
          "评分基于 30 个文创案例研究。维度权重合计 100，每维 1–5 分；",
          "生产可行性或低风险性 ≤2 分时触发否决项，结论为有条件保留。", "",
          "## 维度与权重", ""]
    for dim, w in DIMENSIONS:
        md.append(f"- {dim}：{w}")
    md += ["", "## 排名", ""]
    for i, r in enumerate(rows, 1):
        md.append(f"### {i}. {r['概念']} — {r['总分']} 分（{r['结论']}）")
        md.append(f"- 建议价格带：{r['建议价格带']}")
        md.append("- 分维度：" + "；".join(
            f"{dim} {r[dim]}" for dim, _ in DIMENSIONS))
        md.append(f"- 推荐理由：{r['推荐理由']}")
        md.append(f"- 主要风险：{r['主要风险']}")
        md.append("")
    md += ["## 说明", "",
           "这是第一版假设评分，不是市场验证结果。下一步应邀请目标用户对前几名概念排序并测试价格意愿，再校准权重。"]
    (out_dir / "concept-scores-v1.md").write_text("\n".join(md), encoding="utf-8")

    for i, r in enumerate(rows, 1):
        print(f"{i}. {r['概念']} {r['总分']} {r['结论']}")


if __name__ == "__main__":
    main()
