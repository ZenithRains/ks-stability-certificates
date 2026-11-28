# Keller–Segel 稳定性证书

[English](README.md) | **简体中文**

[![代码许可: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)
[![数学文本与文档: CC BY 4.0](https://img.shields.io/badge/Math%20%26%20Docs-CC%20BY%204.0-lightgrey.svg)](LICENSE-CC-BY-4.0)
[![算术核验: 精确有理数 / Fraction](https://img.shields.io/badge/Arithmetic-Exact%20Rational%20%2F%20Fraction-success.svg)](docs/verification.md)
[![外部 PDE 独立审查: 待审](https://img.shields.io/badge/External%20PDE%20Review-Pending-orange.svg)](docs/reviews/external-pde-review-checklist-20261128.md)

---

> **这个仓库最迷人的数学悬念：**
> 对全空间 $\mathbb{R}^d$ 上带趋化强度 $\chi$ 与 Logistic 阻尼 $\mu$ 的抛物–椭圆 Keller–Segel 方程，经典一般初值稳定阈值止步于 $\mu > 2\chi$（$\alpha = \chi/\mu < 0.5$），而线性稳定性一直延伸到 $\mu > \chi$（$\alpha < 1$）。
>
> 借助精确有理数计算机辅助证明，本项目将**任意正增长率 $\lambda > 0$** 下的一般初值认证上界一路推进至：**一维 `0.9128`**（连续体见证 `0.91301`）、**二维 `0.874`**、**三维 `0.8555`**、**四维 `0.843`**、**五维 `0.834`**、**七维 `0.822`**、**九维 `0.8145`** 与**全维 `0.783`**——随后又严格证出一堵**真实剖面均匀化高墙**：无论利用 $v = (I - \Delta)^{-1} u$ 的任何单时刻非局部空间恒等式，一切单时刻 $(h, c)$ Lyapunov 放松都会在 **1D `23/25 = 0.920`** 与 **全维 `159/200 = 0.795`（`< 0.80`）** 被光滑高频常信号振荡剖面彻底锁死。
>
> **然而令人着迷的反差在于**：恰恰是这些击败一切单时刻熵泛函的常信号两能级振荡，在反应主导动力学下满足精确对数比定律 $\frac{d}{d\tau}\log(s_2/s_1) = -(1-\alpha)(s_2 - s_1) < 0$，对**全部 $0 < \alpha < 1$** 都会指数坍缩！跨越静态天花板，如今已纯粹聚焦为一场**跨时间动力学之战**。

[外部 PDE 专家统一审校清单](docs/reviews/external-pde-review-checklist-20261128.md) · [偶维 `d=2,4` 突破证明](theory/even-radial-d2-d4-20261128.md) · [高维分段与广义奇维核证明](theory/generalized-odd-all-d-20261128.md) · [静态障碍与真实剖面均匀化高墙](theory/static-obstructions-and-homogenization-20261128.md) · [时间窗口动力学轨道](verification/dynamics-20261026-r11/README.md) · [完整 PR 演进史](docs/pr-chain.md)

---

## 核心研究问题

考虑 $\mathbb{R}^d$ 上的抛物–椭圆 Logistic Keller–Segel 系统：

$$
\begin{cases}
n_t = \Delta n - \chi\nabla\cdot(n\nabla c) + \lambda n - \mu n^2, \\
-\Delta c + c = n,
\end{cases}
\qquad \lambda,\mu,\chi > 0.
$$

令 $\alpha = \chi/\mu$、$u = \mu n / \lambda$、$v = \mu c / \lambda = (I - \Delta)^{-1} u = Bu$，将正平衡态归一化为 $(u, v) = (1, 1)$：

$$
u_t = \Delta u - \alpha\lambda\nabla\cdot(u\nabla v) + \lambda u(1 - u), \qquad v = Bu.
$$

**终极研究目标：** 对任意维数 $d \ge 1$、任意正增长率 $\lambda > 0$，以及任意具有正空间下确界的有界一致连续初值 $u_0 \in BUC(\mathbb{R}^d)$（$\inf_{\mathbb{R}^d} u_0 > 0$），在全局有界经典解前提下，证明只要 $\alpha < 1$（$\mu > \chi$），解就以一致指数速率收敛至平衡态（$\|u(t)-1\|_\infty + \|v(t)-1\|_{W^{1,\infty}} \le Ce^{-\omega t}$）。完整模型与假设固定于 [docs/model.md](docs/model.md)。

> **学术核验纪律：** 仓库中每一个新端点都经过**零浮点精确有理数验证**与独立纯标准库 `fractions.Fraction` 完整覆盖重放。全仓库严格区分 `algebra-certified`（有限算术合同通过）与 `pde_reviewed: false`（外部人类 PDE 学者独立审查待完成），绝不自动升级为已审定理。

---

## 全维度一般初值进展全景

下表全部一般初值记录均覆盖**任意 $\lambda > 0$**、$u_0 \in BUC(\mathbb{R}^d)$（$\inf u_0 > 0$）以及对应端点以下的全部 $0 < \alpha \le \alpha_{\max}$。

| 维数范围 | 经典基准 | 此前 `v0.1.0` / 2026-10 纪录 | **当前精确有理纪录** | 相对旧纪录提升 | 已证精确静态天花板 | 对应合同与证明入口 |
| --- | :---: | :---: | :---: | :---: | :---: | --- |
| **$d = 1$** | `0.500` | `1141/1250` (`0.9128`)<br>*连续体见证 `0.91301`* | **`1141/1250`** (`0.9128`)<br>*见证 **`91301/100000`** (`0.91301`)* | — | `0.914`（自由测度）<br>**`23/25 = 0.920`**（真实剖面） | [一维分段合同](docs/contract-piecewise-1d.md) · [0.91301 构造](theory/shifted-positive-continuum-091301.md) |
| **$1 \le d \le 2$** | `0.500` | `169/200` (`0.8450`, 借用 $d\le 3$) | **`437/500`** (`0.8740`) | **`+0.0290`** | — | [偶维径向合同](docs/contract-even-radial.md) · [证明](theory/even-radial-d2-d4-20261128.md) |
| **$1 \le d \le 3$** | `0.500` | `169/200` (`0.8450`) | **`1711/2000`** (`0.8555`) | **`+0.0105`** | — | [高维分段合同](docs/contract-piecewise-multidim.md) · [证明](theory/generalized-odd-all-d-20261128.md) |
| **$1 \le d \le 4$** | `0.500` | `33/40` (`0.8250`, 借用 $d\le 5$)<br>`409/500` (`0.8180`, 旧 $d\le 4$) | **`843/1000`** (`0.8430`) | **`+0.0180`**<br>*（较旧 $d\le 4$ **`+0.0250`**）* | — | [偶维径向合同](docs/contract-even-radial.md) · [证明](theory/even-radial-d2-d4-20261128.md) |
| **$1 \le d \le 5$** | `0.500` | `33/40` (`0.8250`) | **`417/500`** (`0.8340`) | **`+0.0090`** | — | [高维分段合同](docs/contract-piecewise-multidim.md) · [证明](theory/generalized-odd-all-d-20261128.md) |
| **$1 \le d \le 7$** | `0.500` | `81/100` (`0.8100`) | **`411/500`** (`0.8220`) | **`+0.0120`** | — | [高维分段合同](docs/contract-piecewise-multidim.md) · [证明](theory/generalized-odd-all-d-20261128.md) |
| **$1 \le d \le 9$** | `0.500` | `403/500` (`0.8060`) | **`1629/2000`** (`0.8145`) | **`+0.0085`** | — | [高维分段合同](docs/contract-piecewise-multidim.md) · [证明](theory/generalized-odd-all-d-20261128.md) |
| **全部 $d \ge 1$** | `0.500` | `1563/2000` (`0.7815`) | **`783/1000`** (`0.7830`) | **`+0.0015`** | `79/100`（局部 $c=0$）<br>**`159/200 = 0.795`**（真实剖面） | [高维分段合同](docs/contract-piecewise-multidim.md) · [天花板证明](theory/static-obstructions-and-homogenization-20261128.md) |

*说明：表中每一项均已通过精确有理算术认证（`algebra-certified`）、纯标准库 `Fraction` 独立重放（`0` 偏差）及双 AI 对抗审查；外部人类 PDE 独立审查状态均为 `pde_reviewed: false`。*

### 研究全景：从经典阈值到静态高墙与动力学前沿

```mermaid
flowchart LR
    A["经典基准<br/>alpha < 0.5 (mu > 2 chi)"] --> B["标量与联合熵<br/>全维 0.7815 · 1D 0.9128"]
    B --> C["分段 C^{1,1} 熵 + F=0 正势能<br/>+ 广义奇偶维 Bessel 核"]
    C --> D["全线新一般初值纪录<br/>2D 0.874 · 3D 0.8555 · 4D 0.843<br/>5D 0.834 · 7D 0.822 · 9D 0.8145 · 全维 0.783"]
    B --> E["一维连续体见证<br/>0.91301 < alpha_* <= 0.914"]
    D --> F["五项精确静态阻塞定理<br/>B^2 吸收 · 线性稀释 · Bregman 支配<br/>真实剖面高墙: 1D 0.920 与 全维 0.795"]
    E --> F
    F --> G["未解动力学终极战场 (0.92 -> 1)<br/>有限时间窗净耗散<br/>整轨 Liouville 刚性 · 大 lambda PDE 演化"]
```

---

## 核心新突破与精确障碍（2026-11-28）

### 1. 高维分段 $C^{1,1}$ 熵 + 通用 `F = 0` 正势能 + 广义奇维阶乘矩对偶
在局部化能量 $\mathcal{E}_y(t) = \int_{\mathbb{R}^d}\phi_y\big[h(u) + \frac{c}{2}(u-1)(v-1)\big]\,dx$ 中直接取 `F = 0`（利用 $u \le M$ 将高维趋化梯度吸收进 $G'(r) \ge c\alpha M + m_0$），无需承受 Bochner 迹惩罚即可在任意维数 $d \ge 1$ 上释放正势能与分段三次 $C^{1,1}$ 凸熵的红利；同时对奇数维 $D \in \{3, 5, 7, 9\}$ 解锁自由多项式径向对偶权重 $g_0(r)$（以 $W_D \mid N$ 整除性消除原点奇性、全程精确有理阶乘矩），一举刷新全维与全部奇数维纪录（`5` 份新证书，`1,027` 项条件，`2,289` 个完整覆盖叶块，`0` 重放偏差）。详见 [theory/generalized-odd-all-d-20261128.md](theory/generalized-odd-all-d-20261128.md)。

### 2. 偶维统一 96 区间 Jensen–Bessel + Riccati 有理认证（$d = 2, 4$）
针对二维对数奇异核 $w_2(r) = r\mathrm{K}_0(r)$ 不存在全局代数 ODE 子解的本质障碍，我们为 $e^r\mathrm{K}_0(r)$ 与 $e^r\mathrm{K}_1(r)$ 建立共享的 **96 等分区间 Jensen 初等积分有理下界**，并配合向后 Riccati 比较认证的有理对数导数下界：
- **$d = 2$**：$\ell_2(r) = 1 + \frac{r+1/2}{2r^2+3r/2+1/32}$（严格正残差 $\frac{320(r-1/5)^2+21/5}{r(64r^2+48r+1)^2}$），将 $d \le 2$ 一举跃升 **`+0.0290`** 至 **`437/500 = 0.874`**；
- **$d = 4$**：$\ell_4(r) = 1 + \frac{3}{2r} + \frac{3}{8r(r+1)}$（四阶渐近精确匹配，残差 $\frac{15}{64r^2(r+1)^2}$），将 $d \le 4$ 拉升至 **`843/1000 = 0.843`**。

详见 [theory/even-radial-d2-d4-20261128.md](theory/even-radial-d2-d4-20261128.md) 与 [docs/reviews/even-radial-d2-d4-20261128.md](docs/reviews/even-radial-d2-d4-20261128.md)。

### 3. 五项精确静态阻塞定理与真实剖面均匀化天花板
为什么不能再靠更精巧的单时刻空间不等式把 $(h, c)$ 泛函推过 1D `0.920` 或全维 `0.80`？五项精确负结果完整刻画了静态方法的边界：

1. **静态 $B^2$ 两行吸收定理**（[theory/b2-potential-absorption.md](theory/b2-potential-absorption.md)）：在梯度矩阵对角线取 $w = r$、在代数耗散取 $w = 1$，两行即证静态三变量 $(u, v, B^2 u)$ 准则无法提供超越 $(u, v)$ 的任何裕量。
2. **线性矩稀释阻塞定理**（[Theorem 1](theory/static-obstructions-and-homogenization-20261128.md)）：在静态测度松弛中加入 $\mathbb{E}[u(1-u)]=0$ 与 $\mathbb{E}[u-v]=0$ 会被近 $(1,1)$ 稀释原子彻底抵消，下确界零提升。
3. **Jensen 预解式不等式的 Bregman 支配定理**（[Theorem 2](theory/static-obstructions-and-homogenization-20261128.md)）：一切凸预解式积分不等式 $\int(\psi(u)-\psi(v))\,dx \ge 0$ 均被已有单调信号乘子 $\int\psi'(v)(u-v)\,dx$ 逐点弱支配。
4. **非分离信号耦合熵的局部边界层阻塞**（[Theorem 3](theory/static-obstructions-and-homogenization-20261128.md)）：$A(v)(u-1)+b(v)$ 型耦合要么在独立联合凸下退化为 $A\equiv 0$，要么在总密度联合凸下于 $V = 1/K$ 地板边界带产生负比较增量。
5. **真实剖面常 $v$ 均匀化天花板**（[Theorem 4](theory/static-obstructions-and-homogenization-20261128.md)）：通过增长周期环面上的宏观平台与完整细胞元构造满足精确条件平衡 $\mathbb{E}[u - v \mid v = r] = 0$ 的**真实光滑周期剖面序列**，由纯标准库 `Fraction` 认证了两份有限有理对偶，严格排除固定 $(h, c)$ 泛函在 **1D `23/25 = 0.920`**（31 对、64 项单侧连续体迹 $\le 0$）与 **全维 `159/200 = 0.795 < 0.80`**（39 对、82 项单侧连续体迹 $\le 0$）上获得一致正单时刻裕量。

与之形成鲜明对比的是，在固定权重常 $v$ 反应–趋化模型中（[Proposition 5](theory/static-obstructions-and-homogenization-20261128.md)），任意两能级的对数比对**全部 $0 < \alpha < 1$** 指数坍缩至平衡态——直接指明跨过静态高墙的出路在真正的**多时刻 / 有限时间窗 / 整轨动力学**。

---

## 开放挑战与待解悬念（欢迎加入）

1. **击穿静态高墙（`1D > 0.920` 与 `全维 > 0.795`）：** 构造真正跨时间的有限时间窗净耗散泛函，或证明有界正整轨（entire trajectory）的 Liouville 刚性（衔接口见 [失配窗口与整轨归约](theory/mismatch-window-and-entire-reduction.md)、[周期与局部质量窗口](theory/periodic-mass-window-entry.md)、[物质坐标梯度阻尼](theory/material-coordinate-damping.md)）。
2. **锁定一维静态精确临界点 $\alpha_* \in (0.91301, 0.914]$ 并闭合 PDE 合同：** 刻画极限接触几何（[参数开性定理](theory/positive-margin-parameter-openness.md)）并将七层平移下界见证正式升级为独立 PDE 验收合同。
3. **外部人类 PDE 独立审校（`pde_reviewed: false` $\to$ `true`）：** 我们已将全部四项共享 PDE 解析审校义务整理为清晰清单：[docs/reviews/external-pde-review-checklist-20261128.md](docs/reviews/external-pde-review-checklist-20261128.md)。

---

## 一键精确复现

在 macOS 或 Linux 的 Python 虚拟环境中运行：

```sh
git clone https://github.com/ZenithRains/ks-stability-certificates.git
cd ks-stability-certificates
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

# 1. 复现 2026-11-28 全维/奇维、偶维 d=2,4 与静态均匀化天花板验证器
python -m checker_piecewise_multidim --output /tmp/ks-multidim.json
python -I verification/multidim-20261128/independent_replay.py --output /tmp/ks-multidim-replay.json

python -m checker_even_radial --output /tmp/ks-even.json
python -I verification/even-radial-20261128/independent_replay.py --output /tmp/ks-even-replay.json

python -I verification/beyond-0914-20261128/verify_phase3_theorems.py --output /tmp/ks-phase3-replay.json

# 2. 复现全部既有冻结验证器、单元测试与仓库完整性校验
python -m checker --output /tmp/ks-fresh-report.json
python -m checker_1d --output /tmp/ks-fresh-1d.json
python -m checker_radial --output /tmp/ks-fresh-radial.json
python -m checker_odd --output /tmp/ks-fresh-odd.json
python -m checker_potential_1d --output /tmp/ks-fresh-potential.json
python -m checker_piecewise_1d --output /tmp/ks-fresh-piecewise-1d.json
python -m unittest discover -s tests -v
python tools/project_status.py --check --fresh-report /tmp/ks-fresh-report.json
python tools/check_import.py
python tools/check_history.py
```

如需同时重放一维 `0.91301` 连续体正熵见证与 `0.914` 静态天花板包：

```sh
entropy_pkg=verification/continuum-20261016/shifted-positive-091301
python verification/continuum-20261016/shifted-floor/replay_shifted_floor.py "$entropy_pkg/descriptor.json" --self-test --output /tmp/ks-floor-091301.json
python verification/continuum-20261016/shifted-positive/replay_positive_entropy.py --candidate "$entropy_pkg/entropy.json" --output /tmp/ks-entropy-091301.json
python verification/continuum-20261016/shifted-positive/verify_primal_independent.py "$entropy_pkg/entropy.json" /tmp/ks-entropy-091301.json --descriptor "$entropy_pkg/descriptor.json" --output /tmp/ks-independent-091301.json
```

---

## 既有冻结参考轨道与历史演进

原 `ks-joint-entropy-v1` 冻结验证器保持原字节不动，保留其两条基线参考轨道：

<!-- RESULTS:BEGIN -->
| 维数范围 | 精确端点 | 小数值 | 算术状态 | PDE 审查 |
| --- | --- | --- | --- | --- |
| 任意维数 | 1563/2000 | 0.7815 | algebra-certified | pending |
| 维数 1–4 | 403/500 | 0.806 | algebra-certified | pending |
<!-- RESULTS:END -->

- **时间窗口与整轨动力学研究（[PR #79 索引](verification/dynamics-20261026-r11/README.md)）：** [失配窗口与整轨归约](theory/mismatch-window-and-entire-reduction.md)、[周期与局部质量窗口](theory/periodic-mass-window-entry.md)、[物质坐标梯度阻尼](theory/material-coordinate-damping.md)、[覆盖至 $\alpha=1$ 的局部吸引球](theory/endpoint-local-basin.md)、[稳态刚性与曲率代价](theory/steady-rigidity-and-curvature.md)及[近 1 有限时间恢复](theory/finite-time-recovery-near-one.md)。
- **一维连续凸熵优化与 `0.914` 上界（[PR #57–#59](docs/pr-chain.md)）：** [0.91301 正熵构造](theory/shifted-positive-continuum-091301.md)、[0.914 闭包障碍](theory/static-comparison-entropy-ceiling-0914.md)、[参数开性](theory/positive-margin-parameter-openness.md)与[有限分段完备性](theory/finite-piece-continuum-completeness.md)。
- **历史阶段重构（[里程碑 00–14](history/README.md)）：** 按原始字节哈希完整保存了从经典小增长率判据 $\alpha^2\lambda < 16$ 到标量 KL（`0.7199`）、$4/3$ 幂熵（`0.75`）、联合熵（`0.78`）、Hessian 迹（`0.80`）、覆盖全范围 $0<\alpha<1$ 的受限初值定理及冻结验证器基建的全过程（[v0.1.0](docs/releases/v0.1.0.md)）。

<details>
<summary><strong>仓库目录速览</strong></summary>

| 位置 | 内容 |
| --- | --- |
| [theory/](theory/) | 解析证明、障碍定理、研究笔记与原始证明 PDF |
| [checker_piecewise_multidim/](checker_piecewise_multidim/) 与 [certificates-piecewise-multidim/](certificates-piecewise-multidim/) | 高维分段 $C^{1,1}$ 熵 + `F=0` 正势能 + 广义奇维核验证器与证书（全维、$d\le 3,5,7,9$） |
| [checker_even_radial/](checker_even_radial/) 与 [certificates-even-radial/](certificates-even-radial/) | 偶维 Jensen–Bessel + Riccati 验证器与证书（$d\le 2, 4$） |
| [verification/beyond-0914-20261128/](verification/beyond-0914-20261128/) | 1D `23/25` 与全维 `159/200` 真实剖面均匀化天花板的纯 `Fraction` 验证器与有理对偶 |
| [checker/](checker/)、[checker_1d/](checker_1d/)、[checker_radial/](checker_radial/)、[checker_odd/](checker_odd/)、[checker_potential_1d/](checker_potential_1d/)、[checker_piecewise_1d/](checker_piecewise_1d/) | 既有冻结验证器及各自保留的 `certificates*/` |
| [verification/](verification/) | 算术回执、纯标准库 `Fraction` 独立重放、连续体审查包与动力学数据包 |
| [docs/](docs/) | 模型、合同、独立审查记录、外部 PDE 审校清单、贡献指南与路线图 |
| [milestones/](milestones/) 与 [history/](history/) | 字节哈希锁定的里程碑 00–14 与来源索引 |
| [counterexamples/](counterexamples/) | 精确有限函数上界见证与非局部熵反例 |

</details>

---

## 参与、双许可、署名与引用

- **参与研究：** 欢迎推进参数端点、简化证明、补充反例，或对照 [外部 PDE 审校清单](docs/reviews/external-pde-review-checklist-20261128.md) 参与独立数学审查。详见 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [docs/roadmap.md](docs/roadmap.md)。
- **双许可协议（[NOTICE.md](NOTICE.md)）：** 全部代码与验证软件采用 **[MIT License](LICENSE)**；全部数学文本、证明、文档与证书数据采用 **[CC BY 4.0](LICENSE-CC-BY-4.0)**。
- **人机协作署名（[CONTRIBUTORS.md](CONTRIBUTORS.md) · [ATTRIBUTION.md](ATTRIBUTION.md)）：**

| 贡献者 | 角色 |
| --- | --- |
| **Ruiyi Zhang**（[@ZenithRains](https://github.com/ZenithRains)） | 项目发起人、维护者与原始手稿作者；提出研究问题、确定方向、选定许可与发布决策 |
| **ChatGPT / Codex (OpenAI)** | AI 联合贡献者；数学探索、反例构造、数值搜索、精确验证程序、独立对抗审查与 PR 历史维护 |
| **Antigravity / Gemini (Google DeepMind)** | AI 联合贡献者；高维分段熵与 `F=0` 正势能统一框架、偶维 Jensen–Bessel/Riccati 下界、静态阻塞与均匀化高墙证明及双 AI 交叉核验 |

- **引用方式：** 请使用 [CITATION.cff](CITATION.cff)（引用具体数学结论时附上对应里程碑或提交 SHA）。
