# Keller–Segel 稳定性证书

[![Release](https://img.shields.io/github/v/release/ZenithRains/ks-stability-certificates)](https://github.com/ZenithRains/ks-stability-certificates/releases)
[![License: MIT / CC BY 4.0](https://img.shields.io/badge/license-MIT%20%2F%20CC%20BY%204.0-lightgrey)](NOTICE.md)
[![冻结验证器 CI](https://github.com/ZenithRains/ks-stability-certificates/actions/workflows/verify.yml/badge.svg)](https://github.com/ZenithRains/ks-stability-certificates/actions/workflows/verify.yml)

[English](README.md) | 简体中文

本文研究全空间 $\mathbb{R}^d$ 上抛物–椭圆 Logistic Keller–Segel 方程的解向平衡态 $(u, v) = (1, 1)$ 的一致指数收敛：

$$
u_t = \Delta u - \alpha\lambda\nabla\cdot(u\nabla v) + \lambda u(1 - u), \qquad v = (I - \Delta)^{-1} u = Bu, \qquad \alpha = \chi/\mu.
$$

目标是覆盖任意维数 $d \ge 1$、任意 $\lambda > 0$ 和 $0 < \alpha < 1$。假设解全局有界且为经典解，初值有界、一致连续，并满足 $\inf_{\mathbb{R}^d} u_0 > 0$（见 [docs/model.md](docs/model.md)）。Salako 与 Shen 的全空间结果覆盖 $\alpha < 1/2$。

表中证书已通过精确有理数验算，并用 `fractions.Fraction` 独立复算（`algebra-certified`）。PDE 证明仍待外部专家审查（`pde_reviewed: false`，见 [docs/reviews/external-pde-review-checklist-20261128.md](docs/reviews/external-pde-review-checklist-20261128.md)）。

## 当前一般初值精确端点

对表中所列维数及 $0 < \alpha \le \alpha_{\max}$，相应核验规范给出 $\|u(t) - 1\|_\infty + \|v(t) - 1\|_{W^{1,\infty}} \le C e^{-\omega t}$（$t \ge 1$），常数允许依赖维数、参数与初值。

| 适用维数 | 证书给出的 $\alpha_{\max}$ | 机制与核验规范 | 已知静态方法上界 |
| --- | --- | --- | --- |
| $d = 1$ | `1141/1250` (`0.9128`) | 一维分段 $C^{1,1}$ 熵与下界反馈（[核验规范](docs/contract-piecewise-1d.md)，[证明](theory/piecewise-floor-09128.md)） | `457/500`（`0.914`，静态下界反馈）；`23/25`（`0.920`，周期剖面 $(h, c)$） |
| $1 \le d \le 2$ | `437/500` (`0.874`) | 偶数维径向信号估计（[核验规范](docs/contract-even-radial.md)，[证明](theory/even-radial-d2-d4-20261128.md)） | — |
| $1 \le d \le 3$ | `1711/2000` (`0.8555`) | 多维分段 $C^{1,1}$、`F = 0` 与奇数维径向对偶估计（[核验规范](docs/contract-piecewise-multidim.md)，[证明](theory/generalized-odd-all-d-20261128.md)） | — |
| $1 \le d \le 4$ | `843/1000` (`0.843`) | 偶数维径向信号估计（[核验规范](docs/contract-even-radial.md)，[证明](theory/even-radial-d2-d4-20261128.md)） | — |
| $1 \le d \le 5$ | `417/500` (`0.834`) | 多维分段 $C^{1,1}$、`F = 0` 与奇数维径向对偶估计（[核验规范](docs/contract-piecewise-multidim.md)，[证明](theory/generalized-odd-all-d-20261128.md)） | — |
| $1 \le d \le 6$ | `331/400` (`0.8275`) | 偶数维径向信号估计（$d = 6, 8$，[核验规范](docs/contract-even-radial-d6-d8.md)，[证明](theory/even-radial-d6-d8-20261128.md)） | — |
| $1 \le d \le 7$ | `411/500` (`0.822`) | 多维分段 $C^{1,1}$、`F = 0` 与奇数维径向对偶估计（[核验规范](docs/contract-piecewise-multidim.md)，[证明](theory/generalized-odd-all-d-20261128.md)） | — |
| $1 \le d \le 8$ | `327/400` (`0.8175`) | 偶数维径向信号估计（$d = 6, 8$，[核验规范](docs/contract-even-radial-d6-d8.md)，[证明](theory/even-radial-d6-d8-20261128.md)） | — |
| $1 \le d \le 9$ | `1629/2000` (`0.8145`) | 多维分段 $C^{1,1}$、`F = 0` 与奇数维径向对偶估计（[核验规范](docs/contract-piecewise-multidim.md)，[证明](theory/generalized-odd-all-d-20261128.md)） | — |
| 任意 $d \ge 1$ | `783/1000` (`0.783`) | 多维分段 $C^{1,1}$、`F = 0` 与维数无关信号估计（[核验规范](docs/contract-piecewise-multidim.md)，[证明](theory/generalized-odd-all-d-20261128.md)） | `79/100`（原冻结 $c = 0$ 判据）；`159/200`（`0.795`，周期剖面 $(h, c)$） |

一维七步平移校准给出的比较矩形上，$\alpha = 91301/100000$（`0.91301`）时的熵耗散裕量严格为正（[theory/shifted-positive-continuum-091301.md](theory/shifted-positive-continuum-091301.md)）。将这一结果用于一般初值的稳定性结论，仍需单独建立 PDE 核验规范。

## 结构性结论与障碍

- 静态熵检验与周期剖面上界：四项笔记分别检验了对静态熵判据的特定扩展，包括静态 $B^2$ 势能吸收（[theory/b2-potential-absorption.md](theory/b2-potential-absorption.md)）、线性矩稀释、Jensen 预解式不等式的 Bregman 支配以及边界层耦合（[theory/static-obstructions-and-homogenization-20261128.md](theory/static-obstructions-and-homogenization-20261128.md)）。在所列比较矩形上，周期逐渐增大的光滑剖面排除了固定凸 $C^{1,1}$ 熵 $h$ 与 $c \ge 0$ 在大 $\lambda$ 下的一致正瞬时耗散裕量：一维下界比较矩形在 `23/25` 处排除一致的正耗散裕量，全维平方比较矩形在 `159/200` 处排除一致的正耗散裕量。
- 周期稳态与慢行波的显式有限 $\lambda$ 刚性：固定 $0 < \alpha < 1$ 与 $a \in (0, 1)$。在任意矩形平坦环面上，满足 $\min U \ge a$ 的正经典行波只要 $\lambda > \lambda_0(\alpha, a, d)$ 且 $|c| \le c_0(\alpha, a, d)$（$c$ 按反应时间度量）就必为常数（[theory/explicit-large-lambda-steady-wave-rigidity-20261128.md](theory/explicit-large-lambda-steady-wave-rigidity-20261128.md)）。该结论包含稳态解。
- 任意波速的一维周期行波刚性：在一维情形固定 $0 < \alpha < 1$。零密度扩散（$\varepsilon = 0$）下，任意波速的正周期行波必为常数。正扩散且固定下界 $\min U \ge a$ 时，存在非显式阈值 $\Lambda(\alpha, a)$，使所有 $\lambda > \Lambda(\alpha, a)$ 的正周期行波均为常数，且阈值与周期和波速无关；非常数经典周期行波满足 $|c| \le (1 + \alpha)\|V'\|_\infty$（[theory/all-speed-1d-traveling-wave-rigidity-20261128.md](theory/all-speed-1d-traveling-wave-rigidity-20261128.md)）。
- 低密度区随流动扩张与时空泛函：在动体积两能级 ODE 中，未加权逆 KL 熵可以增长，配套一维 PDE 算例作为数值诊断（[theory/rare-trough-widening-and-track-c-vetoes-20261128.md](theory/rare-trough-widening-and-track-c-vetoes-20261128.md)）。在 $\alpha = 19/20$，用 80 个子区间上的有理数界验算认证了两能级模型中逆雅可比加权熵的增长，并由解析论证将端点增长迁移至小正扩散的短圆周（[theory/spacetime-functionals-and-obstructions-20261128.md](theory/spacetime-functionals-and-obstructions-20261128.md)）。对任意固定松弛尺度，逆 KL 熵的未来指数平均在低谷密度足够小时也会增长。在满足 $v = Bu$ 的光滑时空历史中，非常数倾斜切片的密度迹不能决定信号迹。

## 开放问题

1. 时间窗口耗散与整轨刚性：在一维 $\alpha > 23/25$ 与全维 $\alpha > 159/200$ 证明有限时间窗衰减，或在时空一致正下界条件下证明有界完整解的刚性。非平移时间周期解以及 $\lambda \to \infty$ 时下界趋于零的解族作为独立目标留待研究。
2. 一维静态精确阈值：确定有限步严格平移校准方法的上确界 $\alpha_* \in (91301/100000, 457/500]$（[theory/positive-margin-parameter-openness.md](theory/positive-margin-parameter-openness.md)，[theory/static-comparison-entropy-ceiling-0914.md](theory/static-comparison-entropy-ceiling-0914.md)），并为 `0.91301` 见证建立独立 PDE 核验规范。
3. 外部 PDE 审校：独立复核 [docs/reviews/external-pde-review-checklist-20261128.md](docs/reviews/external-pde-review-checklist-20261128.md) 列出的四步 PDE 论证。

## 复现命令

在 macOS 或 Linux 的 Python 虚拟环境中运行：

```sh
git clone https://github.com/ZenithRains/ks-stability-certificates.git
cd ks-stability-certificates
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

# 最新系数验证器与独立 Fraction 复算
python -m checker_piecewise_1d --output /tmp/ks-1d.json
python -m checker_piecewise_multidim --output /tmp/ks-multidim.json
python -I verification/multidim-20261128/independent_replay.py --output /tmp/ks-multidim-replay.json
python -m checker_even_radial --output /tmp/ks-even-d2-d4.json
python -I verification/even-radial-20261128/independent_replay.py --output /tmp/ks-even-d2-d4-replay.json
python -m checker_even_radial_d6_d8 --output /tmp/ks-even-d6-d8.json
python -I verification/even-radial-d6-d8-20261128/independent_replay.py --output /tmp/ks-even-d6-d8-replay.json

# 障碍见证与所选恒等式的精确核验（仅用 Python 标准库）
python -I verification/beyond-0914-20261128/verify_phase3_theorems.py --output /tmp/ks-phase3.json
python -I verification/dynamics-beyond-static-20261128/verify_dynamics_theorems.py --output /tmp/ks-dynamics.json
python -I -S verification/spacetime-and-rigidity-20261128/verify_spacetime_and_rigidity.py --output /tmp/ks-spacetime.json

# 冻结基准验证器、单元测试与历史校验
python -m checker --output /tmp/ks-fresh-report.json
python -m unittest discover -s tests -v
python tools/project_status.py --check --fresh-report /tmp/ks-fresh-report.json
python tools/check_import.py
python tools/check_history.py
```

一维 `0.9128` 独立复算与 `0.91301` 连续体见证复算命令见 [theory/piecewise-floor-09128.md](theory/piecewise-floor-09128.md) 与 [theory/shifted-positive-continuum-091301.md](theory/shifted-positive-continuum-091301.md)。

## 仓库结构

| 位置 | 内容 |
| --- | --- |
| [theory/](theory/) | 解析证明、障碍定理、刚性笔记与原始证明 PDF |
| [checker_piecewise_multidim/](checker_piecewise_multidim/)、[certificates-piecewise-multidim/](certificates-piecewise-multidim/) | 多维分段 $C^{1,1}$、`F = 0` 与奇数维径向对偶验证器及证书（全维，以及 $1 \le d \le D$，$D \in \{3, 5, 7, 9\}$） |
| [checker_even_radial/](checker_even_radial/)、[certificates-even-radial/](certificates-even-radial/) | 偶数维径向验证器及证书（$1 \le d \le D$，$D \in \{2, 4\}$） |
| [checker_even_radial_d6_d8/](checker_even_radial_d6_d8/)、[certificates-even-radial-d6-d8/](certificates-even-radial-d6-d8/) | 偶数维径向验证器及证书（$1 \le d \le D$，$D \in \{6, 8\}$） |
| [verification/](verification/) | 独立复算、验算记录、连续体包及动力学脚本 |
| [docs/](docs/) | 模型、核验规范、[外部 PDE 审校清单](docs/reviews/external-pde-review-checklist-20261128.md)、[PR 记录](docs/pr-chain.md)与发布说明（[v0.1.0](docs/releases/v0.1.0.md)、[v0.2.0](docs/releases/v0.2.0.md)） |
| [checker/](checker/)、`checker_*/`、`certificates*/` | 冻结历史验证器与保留证书 |
| [milestones/](milestones/)、[history/](history/)、[counterexamples/](counterexamples/) | 字节哈希校验的里程碑 00–14 与有限反例见证 |

## 许可、署名与引用

代码与验证软件采用 [MIT License](LICENSE)。数学文本、证明、文档与证书数据采用 [CC BY 4.0](LICENSE-CC-BY-4.0)（见 [NOTICE.md](NOTICE.md)）。

作者与 AI 协作记录见 [CONTRIBUTORS.md](CONTRIBUTORS.md) 与 [ATTRIBUTION.md](ATTRIBUTION.md)。引用元数据见 [CITATION.cff](CITATION.cff)。参与方式见 [CONTRIBUTING.md](CONTRIBUTING.md)。

<details>
<summary>基线冻结验证器（<code>ks-joint-entropy-v1</code>）</summary>

下表列出冻结验证器的两组基准结果（由 `tools/project_status.py --check` 校验）。完整 PR 演进与早期里程碑见 [docs/pr-chain.md](docs/pr-chain.md) 与 [history/README.md](history/README.md)。

<!-- RESULTS:BEGIN -->
| 维数范围 | 精确端点 | 小数值 | 算术状态 | PDE 审查 |
| --- | --- | --- | --- | --- |
| 任意维数 | 1563/2000 | 0.7815 | algebra-certified | pending |
| 维数 1–4 | 403/500 | 0.806 | algebra-certified | pending |
<!-- RESULTS:END -->

</details>
