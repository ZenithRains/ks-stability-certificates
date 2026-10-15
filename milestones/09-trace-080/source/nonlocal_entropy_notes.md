# 局部归一化负幂熵：已验证的扩散结构与剩余项

本记录不参与 α≤4/5、d≤4 定理的证明。以下等式在体积归一化的平坦环面上陈述，以保证积分合法。全空间局部化及完整 Keller–Segel 演化的符号尚未闭合。

设 B=(I−Δ)^{-1}，核为对称正周期核 K，u>0，v=Bu。对 p>0 定义

\[
\mathscr D_p(u)=\int v^{p+1}B(u^{-p})-\int u.
\]

## 1. 测量空间不均匀性

由于 B(u^{-p})≥(Bu)^{-p}=v^{-p}，且 ∫v=∫u，

\[
\mathscr D_p(u)=\int v\,[v^pB(u^{-p})-1]\ge0.
\]

每一个正常数态都使该量为零。严格 Jensen 不等式和严格正的周期核表明，零值只可能来自常数 u。它不需要预先固定质量，也不把整体密度的正常数升降算作空间偏差。

## 2. 纯扩散的精确耗散

若 u_t=Δu，则 v_t=Δv。设

\[
F(a,b)=a^{p+1}b^{-p}.
\]

对任意向量 A,C，

\[
D^2F(a,b)[(A,C),(A,C)]
=p(p+1)a^{p+1}b^{-p}\left|\frac A a-\frac C b\right|^2\ge0.
\]

在双重积分中用对角导数 ∇x+∇y 分部积分；它作用于 K(x−y) 为零。因此

\[
\frac d{dt}\mathscr D_p
=-p(p+1)\iint K(x-y)v(x)^{p+1}u(y)^{-p}
\left|\nabla\log v(x)-\nabla\log u(y)\right|^2dx\,dy\le0.
\]

严格正、光滑状态下可用平滑周期核近似来证明积分步骤，再以正核收敛处理 Bessel 核。

## 3. 完整方程的未闭合项

取 p=α/(1−α)，A=B(u^{-p})，T=B(v^{p+1})。负幂方程为

\[
(u^{-p})_t=\Delta(u^{-p})-\alpha\lambda\nabla\cdot(u^{-p}\nabla v)
+p\lambda u^{-p}(v-1)-p(p+1)u^{-p-2}|\nabla u|^2.
\]

配合 v_t=Δv+λ(v−Qα)，得到

\[
\begin{aligned}
\mathscr D_p'={}&-\mathcal I_p+\lambda\Bigl[
\mathscr D_p+\int u^2-(p+1)\int Av^p\mathcal Q_\alpha[u,v]\\
&\hspace{21mm}+p\int Tu^{-p}v+\alpha\int u^{-p}\nabla v\cdot\nabla T
\Bigr],
\end{aligned}
\]

其中 𝓘p 是上一节的非负双重积分耗散。方括号在每个正常数态上为零。它的一般符号尚未证明；正核、Jensen 不等式或纯扩散耗散均不能单独决定这个符号。

这一结构保留了两个空间点及其密度—信号关联。接下来的具体问题是能否估计方括号的正部，或加入整体密度偏差后得到有限时间净耗散。它仍然属于研究候选。
