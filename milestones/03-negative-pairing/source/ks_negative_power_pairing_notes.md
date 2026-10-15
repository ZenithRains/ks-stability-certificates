# Keller–Segel：负幂熵、交叉项及比值反例

本轮直接计算记录。尚未证明任意阻尼大于趋化的全局稳定性，也未在本轮扩大上一轮的充分稳定性区间。

## 1. 方程与参数

\[
u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)+\lambda u(1-u),\qquad
v=Bu,\quad B=(I-\Delta)^{-1},\quad 0<\alpha<1.
\]

假定充分大时间后 \(0<m\le u,v\le M\)，且具有计算所需的经典正则性。令

\[
p=\frac{\alpha}{1-\alpha},\quad q=u-1,\quad z=v-1=Bq,
\quad h_p(u)=u-1+\frac{u^{-p}-1}{p},\quad A(u)=1-u^{-p}.
\]

有 \(h_p(1)=h_p'(1)=0\)、\(h_p''(u)=(p+1)u^{-p-2}>0\)。在固定正上下界内，\(h_p(u)\) 与 \((u-1)^2\) 等价。

## 2. 精确的全空间局部化熵恒等式

取 \(\phi=\phi_{\varepsilon,y}=e^{-\varepsilon\sqrt{1+|x-y|^2}}\)。设

\[
E_y=\int\phi h_p(u),\quad F_y=\int\phi q^2,
\quad X_y=\int\phi A(u)z,
\quad I_y=(p+1)\int\phi u^{-p-2}|\nabla u|^2.
\]

则

\[
E_y'+I_y+\lambda F_y+\lambda X_y
=\int(\Delta\phi)h_p(u)
+\alpha\lambda\int h_p(u)\nabla\phi\cdot\nabla v.
\tag{1}
\]

关键系数恒等式为

\[
\alpha(p+1)=p,
\qquad \alpha u+(1-\alpha)u^{-p}-1=\alpha h_p(u).
\]

第二个等式使所有局部化通量误差合并成平衡态处二阶消失的 \(h_p(u)\)。由 \(\Delta\phi\le\varepsilon^2\phi\) 及 \(|\nabla\phi|\le\varepsilon\phi\)，右侧从上方不超过

\[
(\varepsilon^2+\alpha\lambda\varepsilon\|\nabla v\|_\infty)E_y.
\]

未闭合项为 \(X_y\)。正性 \(B\ge0\) 不能直接推出这个非线性交叉项非负。

## 3. 交叉项可以严格为负

在一维周期区间，取 \(p=1\)、\(\alpha=1/2\)，

\[
u(x)=\frac54+\cos(3x),\qquad v(x)=\frac54+\frac1{10}\cos(3x).
\]

则 \(u\ge1/4\)、\(v=Bu\)。记周期平均为 \(\langle\cdot\rangle\)，有

\[
\langle u^{-1}\rangle=\frac43,\qquad
\langle \cos(3x)/u\rangle=-\frac23,
\]

从而

\[
\langle(1-u^{-1})(v-1)\rangle=-\frac1{60}.
\tag{2}
\]

这只排除逐时无条件丢弃交叉项的做法。

## 4. 与阻尼余量精确匹配的加权椭圆算子

令 \(\rho=u^{-p}\)，并定义

\[
\mathscr L_u z
=z-(1-\alpha)\rho^{-1}\nabla\cdot(\rho\nabla z)
=z-(1-\alpha)\Delta z+\alpha\nabla\log u\cdot\nabla z.
\]

密度方程精确写成

\[
u_t=\Delta u-\lambda u\mathscr L_u z.
\tag{3}
\]

在周期空间，或积分合法且边界项消失时，

\[
\int \rho z\mathscr L_u z
=\int\rho\bigl(z^2+(1-\alpha)|\nabla z|^2\bigr).
\tag{4}
\]

全空间局部化只新增
\((1-\alpha)\int\rho z\nabla\phi\cdot\nabla z\)。

空间算子具有正二次型。测试后的时间项
\(\int u^{-p-1}z u_t\) 仍需处理。映射

\[
\eta(u)=u^{-p-1}B(u-1)
\]

的线性化反对称部分为

\[
[M_{u^{-p-1}},B],
\]

其核为 \((u(x)^{-p-1}-u(y)^{-p-1})K_B(x-y)\)。因此一般不能把 \(\eta\) 直接认作某个二次可微能量的变分导数。

## 5. 交叉项的完整局部化演化

定义

\[
\begin{aligned}
D_y&=\int\phi u^{-p}\bigl[z^2+(1-\alpha)|\nabla z|^2\bigr],\\
X_{2,y}&=\int\phi A(u)Bz,\\
Z_y&=\int\phi A(u)\mathcal Q_\alpha[z],
\end{aligned}
\]

其中 \(q=(I-\Delta)z\)，

\[
\begin{aligned}
\mathcal Q_\alpha[z]={}&(1-\alpha)B(q^2)
+\frac\alpha2\bigl[z^2+B(z^2)+|\nabla z|^2\bigr]\\
&+\frac{3\alpha}2B(|\nabla z|^2)+\alpha B(|D^2z|^2)\ge0.
\end{aligned}
\]

对应的信号偏差方程为

\[
z_t=\Delta z-\lambda\bigl[(1-\alpha)z+\alpha Bz+\mathcal Q_\alpha[z]\bigr].
\]

直接求导得到

\[
\begin{aligned}
X_y'&+p\lambda D_y+\lambda(1-\alpha)X_y+\alpha\lambda X_{2,y}\\
={}&-2p\int\phi u^{-p-1}\nabla u\cdot\nabla z
+p(p+1)\int\phi u^{-p-2}z|\nabla u|^2
-\lambda Z_y+R_{X,y},
\tag{5}
\end{aligned}
\]

其中

\[
\begin{aligned}
R_{X,y}={}&-p\int u^{-p-1}z\nabla\phi\cdot\nabla u
-\int A(u)\nabla\phi\cdot\nabla z\\
&-p\lambda(1-\alpha)\int u^{-p}z\nabla\phi\cdot\nabla z.
\end{aligned}
\]

(1) 与 (5) 是精确配对关系，并未构成已证明的有限维闭合系统。具体未解决的是 \(X_{2,y}\)、\(Z_y\) 及带符号梯度项的联合控制；\(\mathcal Q_\alpha[z]\ge0\) 本身不能确定 \(Z_y\) 的符号。

## 6. 比值的逐时收缩也有反例

参数取 \(\alpha=99/100\)、\(\lambda=10000\)、\(a=9/10\)、\(k^2=2/5\)。令

\[
f_0(x)=(1-\cos kx)(1+\tfrac14\cos kx)^{16},\qquad
v_0=((1-a)-\partial_x^2)^{-1}f_0.
\]

以 \(v_0(0)\) 归一化，令 \(v=v_0/v_0(0)\)、\(f=f_0/v_0(0)\)、\(u=av+f\)。这些都是有限三角多项式，且 \(v>0\)、\(f\ge0\)、\(v(0)=1\)、\(u(0)=a\)、\((1-\partial_x^2)v=u\)。因此 \(\max v/u=1/a=10/9\)。

所有 Laurent 系数均为有理数，精确分数运算给出

\[
8.6<\left.\partial_t\log(v/u)\right|_{x=0,t=0}<8.61.
\tag{6}
\]

故 \(\sup_x v/u\) 会初始增长。对应核验脚本为 `ks_ratio_counterexample_exact.py`，输出为 `ks_ratio_counterexample_exact.txt`。

这个固定初态也排除 \(\int(v/u)^{\alpha/(1-\alpha)}\) 在所有 \(\alpha<1\) 下逐时递减：当 \(\alpha\uparrow1\) 时，幂权重集中到唯一的最大比值点；该点的对数比值增长率在 \(\alpha=1\) 的极限严格为正。此结论只针对候选泛函的单调性，不涉及解最终收敛与否。

## 7. 下一步的明确对象

优先研究 (1) 与 (5) 的联合耗散：允许 \(E_y\) 或 \(X_y\) 短暂增长，并保留 \(X_{2,y}\) 与 \(Z_y\) 的关联。任何新的逐时单调性候选都应先通过第 3、6 节的测试。完整 \(\alpha<1\) 的稳定性证明仍缺这一联合闭包。
