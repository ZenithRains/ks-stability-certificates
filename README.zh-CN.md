# Keller–Segel 稳定性证书

[English](README.md) | **简体中文**

代码许可：[MIT](LICENSE) · 数学文本与数据许可：[CC BY 4.0](LICENSE-CC-BY-4.0)（见 [NOTICE.md](NOTICE.md)） · 外部 PDE 审查：待审（[统一审校清单](docs/reviews/external-pde-review-checklist-20261128.md)）

本项目记录全空间 $\mathbb{R}^d$ 上抛物–椭圆 Logistic Keller–Segel 方程一致指数稳定性的 AI 辅助研究过程，包含解析证明、有理数证书、障碍定理、反例与可独立复现的核验程序。

记 $\alpha = \chi/\mu$。相对全空间经典判据 $\alpha < 1/2$（$\mu > 2\chi$），当前对任意增长率 $\lambda > 0$ 成立的一般初值有理数系数证书覆盖：一维 `0.9128`，维数不超过 2、3、4、5、7、9 分别为 `0.874`、`0.8555`、`0.843`、`0.834`、`0.822`、`0.8145`，以及任意维数 `0.783`。此外，一维七层平移校准所给比较矩形上存在 `0.91301` 的严格连续熵可行性证书；将其转化为一般初值 PDE 结论仍需另立 PDE 接受合同。对于固定的凸 $C^{1,1}$ 密度熵 $h$ 与 $c \ge 0$，当光滑周期序列的极限两值混合在各块上满足 $v = Bu$ 渐近常值及精确条件平衡时，精确有理对偶在 $\lambda \to \infty$ 时排除了所列比较矩形上的一致正单时刻 $(h, c)$ 裕量：一维下界比较机制止于 $\alpha = 23/25$，维数一致平方比较机制止于 $\alpha = 159/200$。在命题 5 的固定权重反应主导 ODE 模型中，正能级对数比对全部 $0 < \alpha < 1$ 指数衰减，这也促使后续工作考察时间窗口与整轨层面的估计。

[外部 PDE 审校清单](docs/reviews/external-pde-review-checklist-20261128.md) · [偶维 `d=2,4` 证明](theory/even-radial-d2-d4-20261128.md) · [多维分段与广义奇维核证明](theory/generalized-odd-all-d-20261128.md) · [静态障碍与均匀化上界](theory/static-obstructions-and-homogenization-20261128.md) · [时间窗口动力学](verification/dynamics-20261026-r11/README.md) · [完整 PR 记录](docs/pr-chain.md)

## 研究问题

在 $\mathbb{R}^d$ 上考虑抛物–椭圆 Logistic Keller–Segel 系统：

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

长期目标是对任意维数 $d \ge 1$、任意正增长率 $\lambda > 0$，以及具有正空间下确界的有界一致连续初值 $u_0 \in BUC(\mathbb{R}^d)$（$\inf_{\mathbb{R}^d} u_0 > 0$），在全局有界经典解前提下，证明当 $\alpha < 1$（$\mu > \chi$）时解满足一致指数稳定化 $\|u(t)-1\|_\infty + \|v(t)-1\|_{W^{1,\infty}} \le C e^{-\omega t}$（$t \ge 1$，常数 $C, \omega > 0$ 依赖于维数、参数与初值）。完整模型与假设固定在 [docs/model.md](docs/model.md) 中。

每份系数证书均通过精确有理数算术核验（不使用浮点接受），并附独立 `fractions.Fraction` 重放程序。仓库中 `algebra-certified` 仅表示有限算术条件通过，`pde_reviewed: false` 表示外部人类 PDE 独立审查尚未完成。

## 一般初值系数证书与静态方法上界

下表各系数证书均适用于任意 $\lambda > 0$ 及端点以下的全部 $0 < \alpha \le \alpha_{\max}$，假设解为全局有界经典解且 $u_0 \in BUC(\mathbb{R}^d)$、$\inf_{\mathbb{R}^d} u_0 > 0$。

| 维数范围 | 经典基准 | 此前记录（2026-10） | 当前精确端点 | 静态方法上界（对应机制） | 合同与证明 |
| --- | --- | --- | --- | --- | --- |
| $d = 1$ | $\alpha < 1/2$ | `1141/1250` (`0.9128`) | `1141/1250` (`0.9128`) | `457/500`（`0.914`，静态下界反馈）；`23/25`（`0.920`，真实剖面 $(h, c)$） | [一维分段合同](docs/contract-piecewise-1d.md) · [证明](theory/piecewise-floor-09128.md) |
| $1 \le d \le 2$ | $\alpha < 1/2$ | `169/200` (`0.845`，借用 $d \le 3$) | `437/500` (`0.874`) | — | [偶维径向合同](docs/contract-even-radial.md) · [证明](theory/even-radial-d2-d4-20261128.md) |
| $1 \le d \le 3$ | $\alpha < 1/2$ | `169/200` (`0.845`) | `1711/2000` (`0.8555`) | — | [多维分段合同](docs/contract-piecewise-multidim.md) · [证明](theory/generalized-odd-all-d-20261128.md) |
| $1 \le d \le 4$ | $\alpha < 1/2$ | `33/40` (`0.825`，借用 $d \le 5$)；`409/500` (`0.818`，原 $d \le 4$) | `843/1000` (`0.843`) | — | [偶维径向合同](docs/contract-even-radial.md) · [证明](theory/even-radial-d2-d4-20261128.md) |
| $1 \le d \le 5$ | $\alpha < 1/2$ | `33/40` (`0.825`) | `417/500` (`0.834`) | — | [多维分段合同](docs/contract-piecewise-multidim.md) · [证明](theory/generalized-odd-all-d-20261128.md) |
| $1 \le d \le 7$ | $\alpha < 1/2$ | `81/100` (`0.810`) | `411/500` (`0.822`) | — | [多维分段合同](docs/contract-piecewise-multidim.md) · [证明](theory/generalized-odd-all-d-20261128.md) |
| $1 \le d \le 9$ | $\alpha < 1/2$ | `403/500` (`0.806`) | `1629/2000` (`0.8145`) | — | [多维分段合同](docs/contract-piecewise-multidim.md) · [证明](theory/generalized-odd-all-d-20261128.md) |
| 任意 $d \ge 1$ | $\alpha < 1/2$ | `1563/2000` (`0.7815`) | `783/1000` (`0.783`) | `79/100`（原冻结 $c=0$ 判据）；`159/200`（`0.795`，真实剖面 $(h, c)$） | [多维分段合同](docs/contract-piecewise-multidim.md) · [上界证明](theory/static-obstructions-and-homogenization-20261128.md) |

表中各系数证书算术状态均为 `algebra-certified` 并附独立 `Fraction` 重放；外部人类 PDE 审查状态均为 `pde_reviewed: false`。另见 [theory/shifted-positive-continuum-091301.md](theory/shifted-positive-continuum-091301.md)，其在七层平移校准给出的比较矩形上构造了 $\alpha = 91301/100000 = 0.91301$ 的严格连续熵可行性证书；对应的一般初值 PDE 结论仍需另立接受合同。

## 近期方法与静态障碍摘要（2026-11-28）

### 多维分段 $C^{1,1}$ 熵与 `F = 0` 正势能

对局部化加权泛函 $\mathcal{E}_y(t) = \int_{\mathbb{R}^d} \phi_y(x)\big[h(u) + \frac{c}{2}(u-1)(v-1)\big]\,dx$（$c \ge 0$），取 $F = 0$ 可在任意维数 $d \ge 1$ 下通过 $G'(r) \ge c\alpha M + m_0$ 直接吸收趋化梯度项，避免引入高阶 Bochner 迹惩罚。将其与分段三次 $C^{1,1}$ 凸熵以及带自由多项式权重 $g_0(r)$ 的广义奇数维径向对偶（$D \in \{3, 5, 7, 9\}$，精确有理阶乘矩与多项式整除条件 $W_D \mid N$）结合，得到 `certificates-piecewise-multidim/` 中的五组证书（共 `1,027` 项条件、`2,289` 个 Bernstein 覆盖叶块）。详见 [theory/generalized-odd-all-d-20261128.md](theory/generalized-odd-all-d-20261128.md) 与 [docs/reviews/generalized-odd-all-d-20261128.md](docs/reviews/generalized-odd-all-d-20261128.md)。

### 偶维 Jensen–Bessel 与 Riccati 下界（$d = 2, 4$）

在二维情形，$\mathrm{K}_0(r)$ 在原点具有对数奇性（而 $r\mathrm{K}_0(r) \to 0$）。仓库对 $e^r\mathrm{K}_0(r)$ 与 $e^r\mathrm{K}_1(r)$ 使用共享的 96 区间 Jensen 积分下界（系数取有理数，来自奇数次 Taylor 下界），并配合由向后 Riccati 比较认证的 $L_D = \mathrm{K}_{D/2}/\mathrm{K}_{D/2-1}$ 有理下界：

- $d = 2$：$\ell_2(r) = 1 + \frac{r+1/2}{2r^2+3r/2+1/32}$，Riccati 残差 $\frac{320(r-1/5)^2+21/5}{r(64r^2+48r+1)^2} > 0$；结合分段熵证书，认证 $1 \le d \le 2$ 时 $\alpha \le 437/500 = 0.874$。
- $d = 4$：$\ell_4(r) = 1 + \frac{3}{2r} + \frac{3}{8r(r+1)}$，Riccati 残差 $\frac{15}{64r^2(r+1)^2} > 0$；结合分段熵证书，认证 $1 \le d \le 4$ 时 $\alpha \le 843/1000 = 0.843$。

详见 [theory/even-radial-d2-d4-20261128.md](theory/even-radial-d2-d4-20261128.md) 与 [docs/reviews/even-radial-d2-d4-20261128.md](docs/reviews/even-radial-d2-d4-20261128.md)。

### 静态障碍与真实剖面均匀化上界

五项负结果刻画了单时刻 $(h, c)$ Lyapunov 判据的边界：

1. 静态 $B^2$ 势能吸收（[theory/b2-potential-absorption.md](theory/b2-potential-absorption.md)）：将梯度矩阵 $(1, 1)$ 项限制在 $w = r$，并将代数耗散限制在 $w = 1$，即可把文中所述一维乘积盒上的静态三变量 $(u, v, B^2 u)$ 判据约化为原 $(u, v)$ 判据，保持相同裕量 $\delta$。
2. 线性矩稀释障碍（[Theorem 1](theory/static-obstructions-and-homogenization-20261128.md)）：在平衡态严格内点条件 $0 < a < 1 < \min(M, V)$ 下，对在 $(1, 1)$ 处至少二阶消失的任意被积函数 $J$，在静态测度松弛中加入 $\mathbb{E}[u(1-u)]=0$ 与 $\mathbb{E}[u-v]=0$ 可由 $(1, 1)$ 附近的稀释原子抵消，不改变耗散比值的下确界。
3. Jensen 预解式不等式的 Bregman 支配（[Theorem 2](theory/static-obstructions-and-homogenization-20261128.md)）：当 $V \le M$ 且凸 $C^1$ 函数 $\psi$ 满足 $\psi(1) = \psi'(1) = 0$ 时，所减 Jensen 被积项逐点满足 $-[\psi(u)-\psi(v)] \le -\psi'(v)(u-v)$（差为非负 Bregman 散度 $D_\psi(u\|v)$），因此在周期域或边界通量消失的全空间上不优于既有单调乘子 $\psi'(v)(u-v)$。
4. 非分离信号耦合熵的局部边界层障碍（[Theorem 3](theory/static-obstructions-and-homogenization-20261128.md)）：对 $\Psi_{\rm ex}(u,v)=A(v)(u-1)+b(v)$，附加项本身联合凸迫使 $A \equiv 0$；在总密度联合凸且 $A' \le 0$、$\partial_v\Psi_{\rm ex} \ge 0$、$V = 1/K$ 情形下，任意非平凡有界 $A$ 都会在边界带 $u = a$、$r \in (r_0, 1/K)$ 的某处产生负的比较下界增量。
5. 真实剖面常 $v$ 均匀化上界（[Theorem 4](theory/static-obstructions-and-homogenization-20261128.md)）：对增长周期环面上的光滑周期序列，若其极限两值混合满足精确条件平衡 $\mathbb{E}[u-v \mid v=r]=0$（且 $v = Bu$ 在各块上趋于常数），则纯 `Fraction` 认证的有理对偶在 $\lambda \to \infty$ 时排除固定凸 $C^{1,1}$ 熵 $h$ 与 $c \ge 0$ 在所列比较矩形光滑剖面上的一致正单时刻裕量：一维下界比较止于 $\alpha = 23/25 = 0.920$（`31` 对、`64` 项单侧连续体迹 $\le 0$），全维平方比较止于 $\alpha = 159/200 = 0.795$（`39` 对、`82` 项单侧连续体迹 $\le 0$）。

在 [Proposition 5](theory/static-obstructions-and-homogenization-20261128.md) 的固定权重 ODE 模型中，公共信号取随时间演化的加权均值，最大与最小正能级的对数比满足 $\frac{d}{d\tau}\log(s_2/s_1) = -(1-\alpha)(s_2-s_1)$，对全部 $0 < \alpha < 1$ 指数衰减。

## 后续问题

1. 时间窗口耗散与整轨刚性：在一维 $\alpha > 23/25$ 与全维 $\alpha > 159/200$ 构造有限时间窗净耗散估计，或证明有界正完整时间轨道的刚性（参见 [失配窗口与整轨归约](theory/mismatch-window-and-entire-reduction.md)、[周期与局部质量窗口](theory/periodic-mass-window-entry.md)及 [物质坐标梯度阻尼](theory/material-coordinate-damping.md)）。
2. 确定一维静态精确阈值：确定平移校准连续熵机制的临界点 $\alpha_* \in (0.91301, 0.914]$，并在存在非退化极限矩形时刻画其极限接触几何（[theory/positive-margin-parameter-openness.md](theory/positive-margin-parameter-openness.md)）。另需为一维 `0.91301` 见证建立独立 PDE 接受合同。
3. 外部 PDE 独立审查：对 [docs/reviews/external-pde-review-checklist-20261128.md](docs/reviews/external-pde-review-checklist-20261128.md) 汇总的四项共享 PDE 解析义务开展独立人工复核。

## 快速复现

在 macOS 或 Linux 的 Python 虚拟环境中运行：

```sh
git clone https://github.com/ZenithRains/ks-stability-certificates.git
cd ks-stability-certificates
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

# 2026-11-28 多维分段、偶维径向与静态障碍验证器
python -m checker_piecewise_multidim --output /tmp/ks-multidim.json
python -I verification/multidim-20261128/independent_replay.py --output /tmp/ks-multidim-replay.json

python -m checker_even_radial --output /tmp/ks-even.json
python -I verification/even-radial-20261128/independent_replay.py --output /tmp/ks-even-replay.json

python -I verification/beyond-0914-20261128/verify_phase3_theorems.py --output /tmp/ks-phase3-replay.json

# 既有冻结验证器、单元测试与历史校验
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

如需重放一维 `0.91301` 连续熵可行性证书（`0.914` 静态上界的独立重放命令见 [verification/continuum-20261016/static-ceiling-0914/README.md](verification/continuum-20261016/static-ceiling-0914/README.md)）：

```sh
entropy_pkg=verification/continuum-20261016/shifted-positive-091301
python verification/continuum-20261016/shifted-floor/replay_shifted_floor.py "$entropy_pkg/descriptor.json" --self-test --output /tmp/ks-floor-091301.json
python verification/continuum-20261016/shifted-positive/replay_positive_entropy.py --candidate "$entropy_pkg/entropy.json" --output /tmp/ks-entropy-091301.json
python verification/continuum-20261016/shifted-positive/verify_primal_independent.py "$entropy_pkg/entropy.json" /tmp/ks-entropy-091301.json --descriptor "$entropy_pkg/descriptor.json" --output /tmp/ks-independent-091301.json
```

## 既有参考轨道与前期研究

原冻结验证器（`ks-joint-entropy-v1`）保留以下两条基线参考轨道：

<!-- RESULTS:BEGIN -->
| 维数范围 | 精确端点 | 小数值 | 算术状态 | PDE 审查 |
| --- | --- | --- | --- | --- |
| 任意维数 | 1563/2000 | 0.7815 | algebra-certified | pending |
| 维数 1–4 | 403/500 | 0.806 | algebra-certified | pending |
<!-- RESULTS:END -->

- 时间窗口与轨道动力学（[PR #79 索引](verification/dynamics-20261026-r11/README.md)）：[失配窗口与整轨归约](theory/mismatch-window-and-entire-reduction.md)、[周期与局部质量窗口](theory/periodic-mass-window-entry.md)、[物质坐标梯度阻尼](theory/material-coordinate-damping.md)、[覆盖至 $\alpha=1$ 的局部吸引球](theory/endpoint-local-basin.md)、[稳态刚性与曲率代价](theory/steady-rigidity-and-curvature.md)及[近 1 有限时间恢复](theory/finite-time-recovery-near-one.md)。
- 一维连续凸熵优化（[PR #57–#59](docs/pr-chain.md)）：[0.91301 正熵构造](theory/shifted-positive-continuum-091301.md)、[0.914 闭包障碍](theory/static-comparison-entropy-ceiling-0914.md)、[参数开性](theory/positive-margin-parameter-openness.md)与[有限分段完备性](theory/finite-piece-continuum-completeness.md)。
- 历史阶段重构（[里程碑 00–14](history/README.md)）：完整保留从有界 Neumann 域小增长率判据 $\alpha^2\lambda < 16$ 到标量 KL（`0.7199`）、$4/3$ 幂熵（`0.75`）、联合熵（`0.78`）、Hessian 迹（`0.80`）、覆盖 $0<\alpha<1$ 的受限初值判据及初始冻结验证器的原始字节与重放日志（[v0.1.0](docs/releases/v0.1.0.md)）。

<details>
<summary>仓库结构</summary>

| 位置 | 内容 |
| --- | --- |
| [theory/](theory/) | 解析证明、障碍定理、研究笔记与原始证明 PDF |
| [checker_piecewise_multidim/](checker_piecewise_multidim/)、[certificates-piecewise-multidim/](certificates-piecewise-multidim/) | 多维分段 $C^{1,1}$ 熵、`F=0` 正势能与广义奇维核验证器及证书（全维、$d\le 3,5,7,9$） |
| [checker_even_radial/](checker_even_radial/)、[certificates-even-radial/](certificates-even-radial/) | 偶维 Jensen–Bessel 与 Riccati 验证器及证书（$d\le 2, 4$） |
| [verification/beyond-0914-20261128/](verification/beyond-0914-20261128/) | 一维 `23/25` 与全维 `159/200` 均匀化上界的 `Fraction` 验证器与有理对偶 |
| [checker/](checker/)、[checker_1d/](checker_1d/)、[checker_radial/](checker_radial/)、[checker_odd/](checker_odd/)、[checker_potential_1d/](checker_potential_1d/)、[checker_piecewise_1d/](checker_piecewise_1d/) | 既有冻结验证器及保留的 `certificates*/` |
| [verification/](verification/) | 算术回执、独立 `Fraction` 重放、连续体审查包与动力学数据包 |
| [docs/](docs/) | 模型、合同、审查记录、外部 PDE 审校清单、贡献指南与路线图 |
| [milestones/](milestones/)、[history/](history/) | 字节哈希校验的里程碑 00–14 与来源索引 |
| [counterexamples/](counterexamples/) | 精确有限函数上界见证与非局部熵反例 |

</details>

## 参与、许可、署名与引用

欢迎提交参数改进、证明简化、反例、动力学闭合或针对 [docs/reviews/external-pde-review-checklist-20261128.md](docs/reviews/external-pde-review-checklist-20261128.md) 的独立审查。参见 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [docs/roadmap.md](docs/roadmap.md)。

代码与验证软件采用 [MIT License](LICENSE)；数学文本、证明、文档与结构化证书数据采用 [CC BY 4.0](LICENSE-CC-BY-4.0)（见 [NOTICE.md](NOTICE.md)）。

| 贡献者 | 角色 |
| --- | --- |
| Ruiyi Zhang（[@ZenithRains](https://github.com/ZenithRains)） | 项目发起人、维护者与原始手稿作者；提出研究问题、确定方向、选定许可与发布决策 |
| ChatGPT / Codex (OpenAI) | AI 联合贡献者；数学探索、反例构造、数值搜索、精确验证程序、对抗审查与 PR 历史维护 |
| Antigravity / Gemini (Google DeepMind) | AI 联合贡献者；多维分段熵与 `F=0` 正势能统一框架、偶维 Jensen–Bessel/Riccati 下界、静态障碍与均匀化上界证明及与 Codex 交叉复核 |

详细署名与来源见 [CONTRIBUTORS.md](CONTRIBUTORS.md) 与 [ATTRIBUTION.md](ATTRIBUTION.md)，引用元数据见 [CITATION.cff](CITATION.cff)。
