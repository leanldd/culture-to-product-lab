# Culture-to-Product Lab｜文化产品实验室

A decision-support prototype that helps small museums, exhibition teams, independent cultural-creative brands and IP merchandise developers decide **which cultural element should become which product** — before sampling or committing inventory.

帮助小型博物馆、展览团队、独立文创品牌和 IP 周边开发者判断：**一个文化元素应该做成什么产品，哪个概念值得做，哪个应该淘汰**——在打样和投入库存之前。

**Live demo / 在线演示：** [English](https://leanldd.github.io/culture-to-product-lab/?lang=en) · [中文](https://leanldd.github.io/culture-to-product-lab/?lang=zh)

**Demo case / 演示案例：** 《借景：江南园林的植物与四季》 *Borrowed Scenery: Jiangnan Gardens, Plants and the Four Seasons* (a fictional exhibition)

## What it does / 它做什么

- Decomposes cultural elements (moon gates, lattice windows, covered corridors, Taihu rocks, seasonal plants) into product opportunities
- Scores 12 candidate concepts on 10 weighted dimensions: cultural recognisability & narrative exclusivity, action/structure translation, everyday usefulness, aesthetic differentiation, seasonal extensibility, narrative survival away from the original site, price-band fit, shareability, production feasibility, and low risk (inventory / copyright / cultural accuracy)
- Applies veto gates: concepts with very low production feasibility or high risk are flagged as conditional regardless of total score
- Recommends a three-tier product line (entry / main / gift) instead of a single hero product
- Explains every recommendation and rejection — never just a total score

## How it was built / 怎么做出来的

1. **Benchmark research** — 30 real cultural-creative products across 6 categories, source-verified (`research-30-cases.md` / `.csv`). Key finding: fridge magnets and plush are the most homogenised default categories; standout products translate structure/action or carry an exclusive narrative instead of pasting patterns.
2. **Scoring model v1** — 12 concepts × 10 dimensions, weighted to 100, with production/risk veto gates (`concept-scores-v1.md` / `.csv`, `scoring.py`).
3. **Interactive prototype** — adjustable weights, live re-ranking, constraint toggles (no electronics, no live plants), concept detail cards, recommended product line.
4. **Validation (planned)** — an async questionnaire testing ranking, purchase intent, price landing points and unaided cultural-origin recognition is designed (`validation-questionnaire.md`) and will be run with stranger respondents via survey platforms. Scores are hypotheses until then.

## Recommended product line (v1) / 推荐产品线

| Tier | Concept | Price band |
|---|---|---|
| Entry 入门款 | 曲廊集章长卷 Covered-corridor stamp scroll | ¥29–49 |
| Main 主力款 | 月洞门书立 Moon-gate bookends | ¥69–129 |
| Gift 礼品款 | 借景桌面屏风 Borrowed-scenery desk screen | ¥199–249 |

Highest-scoring but vetoed: 漏窗光影夜灯 (lattice-window light, 84.4) — electronics and maintenance risk. *Users liking a concept does not automatically make it worth producing.*

## Run it / 运行

Open `index.html` in a browser, or serve the folder with any static host (GitHub Pages works as-is). No build step, no backend, no external dependencies.

## Roles & attribution / 分工与署名

- **Dandan Lu （陆丹丹）** — cultural research, problem definition, benchmark study, scoring-model design, aesthetic judgement, product trade-offs, validation design
- **AI-assisted** — concept divergence, copy drafting, code prototype, visual drafts

This project does not claim AI-generated work as solely hand-built. The scoring logic is intentionally transparent so every judgement can be inspected and challenged.

## Background / 背景

Built from a landscape-architecture background (Politecnico di Milano, 110/110) combined with a Master of Information Systems (University of Melbourne): rational problem decomposition, city-and-culture observation, and pushing ideas into products people can use and buy.
