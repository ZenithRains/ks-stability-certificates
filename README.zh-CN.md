# Keller–Segel 稳定性证书

[English](README.md) | **简体中文**

本项目记录 logistic Keller–Segel 方程渐近稳定性的 AI 辅助研究过程：从已有的小增长率结果出发，逐步改进充分稳定条件，并保留证明、精确算术证书、反例和每一步对应的 PR。读者可以追踪一个结论如何得到、依赖哪些假设，以及怎样复核它。

**研究目标：对具有正空间下确界的有界一致连续初值，在全空间、任意维数和正增长率下，建立全局有界经典解在阻尼大于趋化强度 $\mu>\chi$ 时的一致指数稳定性。** 项目沿两条主线推进：一般初值的系数改进，以及针对受限初值、覆盖完整 $\mu>\chi$ 范围的入域与空间尺度判据。

[一般初值证明](theory/alpha-search-20261015.md) · [一维新机制证明](theory/one-dimensional-090.md) · [逐 PR 数学复核](docs/reviews/pde-20261015.md) · [研究历史](docs/pr-chain.md) · [参与研究](CONTRIBUTING.md) · [v0.1.0](https://github.com/ZenithRains/ks-stability-certificates/releases/tag/v0.1.0)

## 研究问题

在 $\mathbb R^d$ 上考虑抛物–椭圆系统

$$
\begin{cases}
n_t=\Delta n-\chi\nabla\cdot(n\nabla c)+\lambda n-\mu n^2,\\
-\Delta c+c=n,
\end{cases}
\qquad \lambda,\mu,\chi>0.
$$

正平衡态为 $n=c=\lambda/\mu$。令 $\alpha=\chi/\mu$、$u=\mu n/\lambda$、$v=\mu c/\lambda$，目标是控制 $u-1$ 的一致范数与 $v-1$ 的 $W^{1,\infty}$ 范数，并得到指数衰减。完整模型及归一化见 [model.md](docs/model.md)。

核心困难是将解的正上下界转化为适用于任意振幅的净耗散。已有反例显示，若干 KL 熵与固定正对角 Fourier 二次能量可以瞬时增长；信号比较、联合熵和有限时间入域分别提供了进一步闭合的机制。

本项目把每次研究增量作为一个可检查的记录：新的参数范围、证明修补、失败机制或新方法都可以构成 PR。数值搜索提出候选，固定有理数证书负责有限不等式的接受，解析证明负责将这些不等式连接到 PDE 结论。

## 当前结果与审查状态

以下一般初值记录适用于任意 $\lambda>0$。假设解是全局有界经典解，$u_0\in BUC(\mathbb R^d)$，且 $\inf u_0>0$。初始偏差使用一致范数描述。表中端点为 $\alpha=\chi/\mu$ 的上界，详细假设固定在 [数学合同](docs/contract.md) 中。

当前最强的精确参数范围为：

| 维数 | $\alpha$ 端点 | 证明机制 |
| --- | --- | --- |
| 一维 | 1141/1250 = 0.9128 | [密度下界反馈与分段凸熵](theory/piecewise-floor-09128.md) |
| 二至三维 | 169/200 = 0.845 | [径向 Bessel 校准](theory/radial-refinement-0845.md) |
| 四至五维 | 33/40 = 0.825 | [奇数维 Bessel 校准](theory/odd-calibrations-20261015.md) |
| 六至七维 | 81/100 = 0.81 | [奇数维 Bessel 校准](theory/odd-calibrations-20261015.md) |
| 八至九维 | 403/500 = 0.806 | [奇数维 Bessel 校准](theory/odd-calibrations-20261015.md) |
| 任意维数 | 1563/2000 = 0.7815 | [维数一致联合熵](theory/alpha-search-20261015.md) |

各行覆盖端点及以下的全部正 $\alpha$。精确算术和分别推导的 AI 解析审查均已完成；外部 PDE 独立审查待完成。原验证器保留以下两条参考轨道：

<!-- RESULTS:BEGIN -->
| 维数范围 | 精确端点 | 小数值 | 算术状态 | PDE 审查 |
| --- | --- | --- | --- | --- |
| 任意维数 | 1563/2000 | 0.7815 | algebra-certified | pending |
| 维数 1–4 | 403/500 | 0.806 | algebra-certified | pending |
<!-- RESULTS:END -->

它们分别对应 $\mu\ge2000\chi/1563$ 和 $\mu\ge500\chi/403$。短周期、缓变、小信号入域及调制振荡初值在其附加条件下覆盖 $0<\alpha<1$，具体范围见历史 11–13。

### 一维密度下界与分段凸熵轨道

[密度下界改进](theory/piecewise-floor-09128.md)达到 $\alpha\le1141/1250=0.9128$，即 $\mu\ge1250\chi/1141$。正半直线测试利用已建立的密度下界加强信号平方估计，七层严格反馈给出更紧的最终比较矩形。$C^{1,1}$ 分段凸熵与连续信号乘子在每个区间乘积上闭合正势能耗散。[分段合同](docs/contract-piecewise-1d.md)固定精确公式。全部 303 项条件由 905 个 Bernstein 叶矩形完整覆盖；独立 Fraction 程序重建下界反馈链、熵原函数与全部覆盖。此前的 [9127/10000 证书](theory/piecewise-floor-09127.md)继续保留并可独立复现。

### 连续凸熵优化

[连续优化框架](theory/continuum-entropy-optimization.md)研究固定比较矩形上的完整凸熵函数类。完成的 BV 放松存在最优解并具有强值对偶，有限原子上界收敛到该放松的最优值。在给定曲率与 Lipschitz 上界后，有限 LP 的上下界收敛到相应连续问题的最优值。[研究验证接口](docs/contract-continuum-research.md)给出精确曲率核重放方法和独立审查记录。[耦合预解算子的逼近定理](theory/continuum-regularization-gap.md)证明：对每个固定系数和比较矩形，正则类、绝对连续类与完成的 BV 类最优值相同；任意正余量都能在任意小损失内保留。比较矩形的联合优化和正则最优函数的取到性，分别构成进一步的极限问题。

[全局障碍](theory/continuum-global-obstacles.md)给出每个可行熵都满足的显式负幂下界，以及每条低信号纤维上的伴随约束。[高信号分类与增强包络](theory/continuum-upper-signal-envelope.md)确定正权单纤维组合的精确能力，利用轴障碍加强信号约束，并将标量极值归约为有限个可认证候选。[接触分析](theory/continuum-contact-equations.md)推导两条包络、单调选择条件、活跃分支 ODE、真实的局部 Puiseux 接触分支和精确线性尾条件。[接触脱离构造](theory/continuum-contact-detachment.md)在中央密度条带上给出覆盖整个信号区间的精确零余量块：先沿零曲率包络接触，再脱离为二次乘子；下侧乘子满足伴随必要界。向其余密度区间延伸这个构造，是下一步解析拼接任务。

[连续函数优化的精确界](theory/continuum-margin-bounds.md)在已建立的 `alpha=0.9125` 矩形上给出 `0.0000595277 <= P_reg <= 0.000346185406203`。本轮选定的 `alpha=0.915` 矩形上，[180 状态精确零证书](theory/positive-potential-0915-obstruction.md)证明正则类、绝对连续类和完成的 BV 类最优值均为零。对包含其列明支撑点的矩形，该障碍延伸到更大的系数。完整有理数覆盖和独立曲率核扫描认证这些界。系数纪录推进到 `1141/1250`；对可用比较矩形的联合优化决定更广泛的方法极限。

[平移正测试函数校准](theory/shifted-floor-calibration.md)通过精确有理区间证书给出更紧的最终比较矩形。在 `alpha=0.915` 时，密度下界提高到 `0.5190084425`，信号上界降到 `1.0446822749`。新的 [197 点精确对偶与全局闭包定理](theory/shifted-global-contact-obstruction.md)确定了新矩形的熵最优值：它恰为零。每个弱全局 C1 熵的势能系数都等于零，且密度熵在整个中央区间变平。一个两段二次熵在边界层中达到这个零值。等号条件把平移测试函数联系到一个候选自由边界：密度高于下界的区域与触及下界的尾部在此相接。

[混合相关修正吸收定理](theory/elliptic-mixed-correlation-absorption.md)完整刻画一类普适非负的椭圆相关量。其两个符号条件同时保证这些修正都能吸收到已有信号乘子中，因此在固定矩形的完整函数类上保持相同的正裕量可行性范围。后续相关性研究将重点寻找额外的空间信息。

[有限分段完备性定理](theory/finite-piece-continuum-completeness.md)确定了分段表示的极限：允许任意有限分段时，其最优值与正则、绝对连续和完整 BV 函数类相同。每个连续函数类中的正裕量，都能用分段常数密度曲率与分段仿射修正信号导数逼近，裕量损失可以任意小。共同的对数切线与缓慢截断处理平衡点处消失的二次权重；有理矩形允许全有理数实现。

[静态比较与熵方法上界](theory/static-comparison-entropy-ceiling.md)排除了这整套方法中的每个 `alpha >= 183/200 = 0.915`：先用核平方估计建立密度下界，再以仅依赖密度下界的静态信号反应估计、标量密度反馈和完整正势能熵类完成证明。一个显式两段密度函数让信号容量严格低于屏障值；归纳证明每个可生成矩形都包含精确零对偶的支撑。增长率至少为 9000 时，同一反例还阻断保留信号 Laplacian 的静态屏障。下一类方法可以利用解的时间演化信息，或额外的空间关联约束。

[平移矩形上的正裕量连续熵证书](theory/shifted-positive-continuum-091295.md)在 `alpha=0.9129` 和 `0.91295` 建立了严格全域正裕量。`0.91295` 的质量归一化裕量为 `21113/10000000000`，通过 1,138 个完整 Bernstein 叶块验证。接着完成的[十二次多项式构造](theory/shifted-positive-continuum-0913.md)在指定的 `alpha=0.913` 平移矩形上取得精确裕量 `2047/2500000000`，通过 1,129 个完整覆盖叶块验证。结合静态比较方法上界，这条研究路径的系数上确界位于 `(0.91301, 0.914]`；上端点及其以上的系数全部被排除。已接受的 PDE 系数轨道在冻结规则下保持 `0.9128`。

[参数开性定理](theory/positive-margin-parameter-openness.md)给出系数和比较矩形同时变化时的定量稳定估计。有限严格平移校准链的可行系数形成区间 `(0, alpha_*)`。在上端点，如果比较链仍保持严格，连续熵最优值就等于零。沿用已有矩形，在 `0.91300000001` 获得精确裕量 `1/1250000`，提供了这一延拓定理的具体实例。

[细化后的静态比较方法上界](theory/static-comparison-entropy-ceiling-0914.md)降至 `457/500 = 0.914`。新的两段容量试函数阻止反馈链跨过相应屏障，一份 269 点精确零对偶落在每个生成矩形内。在这一系数及以上，每个弱全局可行的 C1 熵都具有零势能系数，因此正势能局部接触分支的全局拼接在整个范围内受到阻断。

新的[严格全局构造](theory/shifted-positive-continuum-091301.md)达到 `alpha=0.91301`，精确归一化裕量为 `611/250000000 = 0.000002444`。21 个密度区间和 15 个信号区间上的十二次曲率多项式拼接成全局凸熵。独立精确重建验证了全部 319 个图和 1,241 个完整 Bernstein 叶块。结合参数开性与细化后的上界，有限严格平移校准链的临界系数满足 `0.91301 < alpha_* <= 0.914`。

### 一维正势能轨道

[正势能证明](theory/positive-potential-091.md)达到 $\alpha\le91/100$，即 $\mu\ge100\chi/91$。它在密度熵中加入 $\gamma\int(u-1)B(u-1)/2$，并使用一维恒等式 $\int u(v')^2=\int v(v')^2$。新的三次反应项在[正势能合同](docs/contract-potential-1d.md)下闭合联合熵证书；[AI 解析审查](docs/reviews/positive-potential-20261015.md)证明全空间局部化及较小参数延拓。

### 一维核平方轨道

[一维证明](theory/one-dimensional-090.md)利用精确 Bessel 核得到更强的信号平方分解与比较矩形。它适用于相同的全局有界经典解、正下确界 BUC 初值类，以及任意 $\lambda>0$。

| 维数范围 | 精确端点 | 小数值 | 算术状态 | PDE 审查 |
| --- | --- | --- | --- | --- |
| 一维核平方 | 901/1000 | 0.901 | algebra-certified | pending |

这给出一维条件 $\mu\ge1000\chi/901$。[0.901 精化记录](theory/one-dimensional-0901.md)保留原有 0.9 与 0.9002 证书，并沿用相同的接受规则。接受规则固定在[一维合同](docs/contract-1d.md)中。

### 径向 Bessel 校准轨道

[0.845 改进](theory/radial-refinement-0845.md)、[0.84 精化记录](theory/radial-refinement-084.md)与[径向证明](theory/radial-calibration-20261015.md)通过匹配核权重点值泛函的校准增强信号比较，适用于相同的一般初值类和任意正增长率。

| 轨道 | 精确端点 | 小数 | 算术状态 | PDE 审查 |
| --- | --- | --- | --- | --- |
| 一至三维，径向校准 | 169/200 | 0.845 | algebra-certified | pending |
| 一至四维，径向校准 | 409/500 | 0.818 | algebra-certified | pending |

[径向合同](docs/contract-radial.md)固定新规则；[AI 审查](docs/reviews/radial-calibration-20261015.md)核验径向分解、中心边界与精确积分界。

### 验证进度

[奇数维扩展](theory/odd-calibrations-20261015.md)使用五、七、九维的精确多项式 Bessel 测度。三组记录通过 33 项连续域条件和 514 个完整覆盖矩形。独立 Fraction 实现重建全部核矩、比较余量与覆盖；[奇数维合同](docs/contract-odd.md)固定接受规则。

全部保留证书分别由各自已建立的合同重放。全部 73 项测试通过，其中包括八项奇数维、十项分段验证器及九项连续 primal 的接受与拒绝控制；16 项历史核验已重放。[AI 数学复核](docs/reviews/pde-20261015.md)完成 PR #1–#15 的解析重推、范围核对与 13 项符号恒等式检查。审查进度：AI 解析复核已完成；外部独立数学审查待审。

`algebra-certified` 表示通过对应合同中的有限算术条件。PDE 推导、解的正则性、局部化和大时间极限的审查另有记录，见 [验证范围](docs/verification.md) 与 [审查标准](docs/review-rubric.md)。

[2026-10-15 系数搜索](docs/reviews/alpha-search-20261015.md)与[一维审查](docs/reviews/one-dimensional-090-20261015.md)记录新的精确见证，以及采用独立 Fraction 实现对完整覆盖的重建。

对于原比较矩形与点态联合熵机制，[精确有限函数证书](counterexamples/joint-entropy-ceilings/README.md)排除了任意维数下 $\alpha\ge79/100$、四维及以下 $\alpha\ge81/100$ 的端点，结论覆盖任意凸密度熵与信号乘子。[一维局部熵方法边界](counterexamples/one-dimensional-joint-entropy-ceiling/README.md)进一步排除了核平方比较矩形下任意凸密度熵与任意信号乘子在 `0.91` 及以上的端点。正势能判据通过新增非局部耗散项达到 `0.91`。[维数一致最优性证明](theory/dimension-uniform-signal-sharpness.md)确定精确信号常数及其标量比较边界 `4/5`。

## 快速复现

在 macOS 或 Linux 的 Python 虚拟环境中运行：

```sh
git clone https://github.com/ZenithRains/ks-stability-certificates.git
cd ks-stability-certificates
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

python -m checker --output verification/fresh-report.json
python -m checker_1d --output verification/fresh-1d-report.json
python -m checker_radial --output verification/fresh-radial-report.json
python -m checker_odd --output verification/fresh-odd-report.json
python -m checker_potential_1d --output verification/fresh-potential-report.json
python -m checker_piecewise_1d --output verification/fresh-piecewise-1d-report.json
python -m unittest discover -s tests -v
python tools/project_status.py --check --fresh-report verification/fresh-report.json
python tools/check_import.py
python tools/check_history.py
```

默认 checker 重建原两条维数轨道保留的全部四个证书；独立的 `checker_1d` 重建保留的一维核平方见证，`checker_radial` 重建保留的径向见证，`checker_odd` 重建三组奇数维见证，`checker_potential_1d` 重建正势能见证，`checker_piecewise_1d` 重建密度下界与分段凸熵见证。各验证器均输出 `ALGEBRA CERTIFIED` 及检查范围。依赖版本固定在 [requirements.txt](requirements.txt)。[历史核验记录](verification/history/summary.json) 列出较早各阶段自己的程序；最终 checker 覆盖历史 10 的联合熵证书。搜索过程与接受条件的接口见 [search/README.md](search/README.md)。

## 如何阅读

| 读者目标 | 入口 |
| --- | --- |
| 理解当前最强结果及证明机制 | [一般初值证明补充](theory/alpha-search-20261015.md)、[一维证明](theory/one-dimensional-090.md)、[主证明 TeX](theory/refined_stabilization.tex)、[PDF](theory/refined_stabilization.pdf)、[解析复核](docs/reviews/pde-20261015.md) |
| 确认适用的参数、维数与初值 | [模型](docs/model.md)、[数学合同](docs/contract.md)、各历史阶段的声明 |
| 从头追踪发现过程与失败机制 | 下方历史表、[完整 PR 顺序](docs/pr-chain.md) |
| 检查一个固定候选是否通过 | [验证说明](docs/verification.md)、[证书目录](certificates/) |
| 提出改进、修补证明或提交反例 | [贡献指南](CONTRIBUTING.md)、[下一步研究](docs/roadmap.md) |

[文献与方法审查](docs/literature-and-methods.md)逐一定义既有结果的模型与定理范围；[正势能文献审查](docs/positive-potential-literature.md)保留逆椭圆能量方法的既有归属，并说明本项目发展的模型专属组合。

[密度下界与分段熵文献评估](docs/floor-piecewise-literature.md)明确障碍对偶、Hilbert 空间及多项式熵工具的原始来源。[静态密度下界反馈边界](theory/density-floor-capacity-barrier.md)证明该机制约为 0.95315084229844 的精确阈值。

[维数相关正势能判据](theory/dimension-dependent-potential-criterion.md)给出带显式 Bochner 迹损失的进一步充分条件。其全空间证明允许熵曲率非负，并形成明确的系数搜索问题。当前已接受端点列于上表。

## 历史来源与研究顺序

研究起点是文献中的 $\alpha^2\lambda<16$ 小增长率稳定性判据。在该判据的定义域与假设下，$0<\lambda\le16$ 时 $\mu>\chi$ 满足参数条件。第一阶段[明确标注文献来源和定义域](milestones/00-literature-small-growth/proof.md)：引用的有界 Neumann 域定理与另行记录的全空间条件推导各有自己的假设。

后续材料来自 2026-10-14–15 围绕熵方法、信号比较、Fourier 相互作用和有限时间入域的 AI 辅助研究。原始研究包包含 TeX、PDF、系数、反例、程序和审计说明。2026-10-15 将这些材料重构为逐步 PR；历史日期取自保留的原始材料或恢复的时间戳。Git 提交日期对应实际重构时间，两个并行研究分支的次序依据见 [历史来源说明](history/README.md)。

PR #1–#15 已按顺序合入 `main`。每个阶段保留当时的结论与假设，较早的方法与结果可以继续独立阅读。

| 阶段 | PR | 研究增量 |
| --- | --- | --- |
| [00](milestones/00-literature-small-growth/README.md) | [#1](https://github.com/ZenithRains/ks-stability-certificates/pull/1) | 已知的小增长率稳定性及其文献来源 |
| [01](milestones/01-kl-obstructions/README.md) | [#2](https://github.com/ZenithRains/ks-stability-certificates/pull/2) | 六个 KL 熵的瞬时单调性障碍 |
| [02](milestones/02-signal-square/README.md) | [#3](https://github.com/ZenithRains/ks-stability-certificates/pull/3) | 信号平方恒等式与维数敏感的比较 |
| [03](milestones/03-negative-pairing/README.md) | [#4](https://github.com/ZenithRains/ks-stability-certificates/pull/4) | 负幂熵配对及比值单调性反例 |
| [04](milestones/04-scalar-kl/README.md) | [#5](https://github.com/ZenithRains/ks-stability-certificates/pull/5) | 任意增长率、任意维数下 $\alpha<\alpha_*\approx0.7199969$ |
| [05](milestones/05-four-thirds/README.md) | [#6](https://github.com/ZenithRains/ks-stability-certificates/pull/6) | 优化标量熵至 $\alpha\le0.75$ |
| [06](milestones/06-feedback/README.md) | [#7](https://github.com/ZenithRains/ks-stability-certificates/pull/7) | 密度下界反馈，将范围提高至 $\alpha\le0.753$ |
| [07](milestones/07-joint-078/README.md) | [#8](https://github.com/ZenithRains/ks-stability-certificates/pull/8) | 非线性椭圆乘子与联合熵，达到 $\alpha\le0.78$ |
| [08](milestones/08-fourier/README.md) | [#9](https://github.com/ZenithRains/ks-stability-certificates/pull/9) | Fourier 二次能量障碍与二次谐波反馈 |
| [09](milestones/09-trace-080/README.md) | [#10](https://github.com/ZenithRains/ks-stability-certificates/pull/10) | 保留 Hessian 迹，在 $d\le4$ 达到 $\alpha\le0.80$ |
| [10](milestones/10-refinement/README.md) | [#11](https://github.com/ZenithRains/ks-stability-certificates/pull/11) | 任意维数 $0.781$、$d\le4$ 时 $0.805$；非局部熵反例 |
| [11](milestones/11-frequency-step2/README.md) | [#12](https://github.com/ZenithRains/ks-stability-certificates/pull/12) | 短周期收缩与密度–信号锥反例 |
| [12](milestones/12-finite-time-entry/README.md) | [#13](https://github.com/ZenithRains/ks-stability-certificates/pull/13) | 任意振幅缓变初值的有限时间入域 |
| [13](milestones/13-oscillatory/README.md) | [#14](https://github.com/ZenithRains/ks-stability-certificates/pull/14) | 小信号、有界原函数与调制振荡初值 |
| [14](milestones/14-verifier-infrastructure/README.md) | [#15](https://github.com/ZenithRains/ks-stability-certificates/pull/15) | 固定 checker、合同、拒绝控制与来源记录 |

[v0.1.0](docs/releases/v0.1.0.md) 固定了初始重构快照；之后的 [PR #17](https://github.com/ZenithRains/ks-stability-certificates/pull/17) 记录逐项 AI 数学复核。[修订记录](docs/errata.md) 与[联合耗散的二次熵比较证明](docs/reviews/pde-20261015.md#6-对-e001-的精确澄清)提供当前证明的补充说明。

## 仓库结构

| 位置 | 内容 |
| --- | --- |
| [theory/](theory/) | 当前两条系数记录的证明与 PDF |
| [certificates/](certificates/) | 固定有理数见证与细分回执 |
| [checker/](checker/) | 原两条维数轨道的精确算术接受程序 |
| [checker_potential_1d/](checker_potential_1d/) | 一维正势能熵验证器 |
| [checker_piecewise_1d/](checker_piecewise_1d/) | 正密度下界与分段凸熵验证器 |
| [certificates-piecewise-1d/](certificates-piecewise-1d/) | 一维分段凸熵固定见证与完整覆盖 |
| [certificates-potential-1d/](certificates-potential-1d/) | 固定正势能见证与精确覆盖 |
| [checker_radial/](checker_radial/) | 径向 Bessel 校准与联合熵验证器 |
| [checker_odd/](checker_odd/) | 奇数维精确核校准验证器 |
| [certificates-odd/](certificates-odd/) | 覆盖九维及以下的固定证书 |
| [certificates-radial/](certificates-radial/) | 三维与四维固定径向见证 |
| [checker_1d/](checker_1d/) | 一维核平方验证器 |
| [certificates-1d/](certificates-1d/) | 固定的一维核平方见证与覆盖 |
| [milestones/](milestones/) | 各研究阶段的声明、原始材料与校验哈希 |
| [history/](history/) | 重构顺序与来源索引 |
| [counterexamples/](counterexamples/) | 单独整理的非局部熵反例；其他反例保留在相应历史阶段 |
| [verification/](verification/) | 核验回执、历史重放与审查证据 |
| [docs/](docs/) | 模型、合同、审查、贡献与后续研究说明 |

## 参与、署名与引用

可以从改进参数、简化证明、提交反例、扩大初值范围或审查现有论证开始。请在 PR 中给出明确结论、适用假设、相对已有结果的变化及复现命令；格式与接受规则见 [贡献指南](docs/contributing.md) 和 [PR 模板](.github/PULL_REQUEST_TEMPLATE.md)。[路线图](docs/roadmap.md) 列出当前优先问题。

原始手稿署名为 Ruiyi Zhang，研究与整理有实质性 AI 参与。[ATTRIBUTION.md](ATTRIBUTION.md) 记录署名、AI 协作与重构来源；[NOTICE.md](NOTICE.md) 记录代码和数学文本的许可状态。

使用 [CITATION.cff](CITATION.cff) 引用本项目，当前引用版本为 [v0.1.0](https://github.com/ZenithRains/ks-stability-certificates/releases/tag/v0.1.0)。引用具体结果时附上对应研究阶段或提交 SHA；文献结果引用原始论文。[项目信息](docs/project-information.md) 汇总简介、主题标签、署名与版本信息。
