# Chapter 3 — Absolute Algebraic Connectivity

> 原文：Section 2, “Absolute Algebraic Connectivity”，紙本 pp. 89–92。
> 本章為研究閱讀整理；定理與公式編號沿用原文。

[上一章](Chapter2.md) · [回到索引](Fiedler1990.md) · [下一章](Chapter4.md)

## 1. 最佳解的兩種情形

對 optimal valuation `\(C\in\mathcal C(G)\)`，`\(\widehat a(G)=a(G_C)\)` 可能是：

- `\(L(G_C)\)` 的 simple eigenvalue，例如 path；
- 對每個 optimal valuation 都是 multiple eigenvalue，例如四頂點 star `\(S_4\)`，其中
  `\(\widehat a(S_4)=a(S_4)=1\)`，重數為 2。

本節主要分析 simple case。

## 2. Simple case 的最佳性條件

### Theorem 2.1

令 `\(G=(V,E)\)` 連通，`\(C\in\mathcal C(G)\)` 為 optimal valuation，並令
`\(E_0\)` 為 `\(C\)` 中正權重的邊集合。若 `\(a(G_C)\)` 是 simple，`\(y=(y_k)\)`
是對應 eigenvector，則除了

\[
\sum_{k\in V}y_k=0, \tag{14}
\]

還存在常數 `\(K>0\)` 使

\[
|y_i-y_k|=K
\quad\text{for all }(i,k)\in E_0, \tag{15}
\]

以及

\[
|y_i-y_k|\le K
\quad\text{for all }(i,k)\in E\setminus E_0. \tag{16}
\]

因此 `\(G_0=(V,E_0)\)` 必為 bipartite。

反過來，若存在向量 `\(y\)`、常數 `\(K>0\)` 與連通 spanning subgraph
`\(G_0=(V,E_0)\)` 滿足 (14)–(16)，而某個 `\(C\in\mathcal C(G)\)` 使 `\(y\)` 成為
`\(L(G_C)\)` 的 simple 第二特徵值 eigenvector，則 `\(C\)` 是 optimal。

### 證明主線

對正權重邊作保持總權重不變的微小擾動 `\(C+\varepsilon\Gamma\)`。simple eigenvalue 的一階擾動為

\[
a(G_{C+\varepsilon\Gamma})
=a(G_C)+\varepsilon
\frac{y^T L(G_\Gamma)y}{y^Ty}
+O(\varepsilon^2).
\]

最佳點的每個可行雙向擾動都必須有零一階導數，迫使所有正權重邊上的
`\((y_i-y_k)^2\)` 相等，得到 (15)。只容許單向加入零權重邊時得到 (16)。

由 `\(G_0\)` 連通且每跨一條邊 `\(y\)` 都改變 `\(\pm K\)`，相對某個根頂點的值必是
`\(y_j=y_i+u_jK\)`，其中 `\(u_j\in\mathbb Z\)`；依 `\(u_j\)` 奇偶分組即得 bipartition。

充分性使用 `\(a(G_C)\)` 對 valuation 的 concavity／Proposition 1.1 的超可加性：
若局部最大不是全域最大，沿 `\((1-\varepsilon)C+\varepsilon D\)` 會立即得到更大的值，矛盾。

## 3. 五頂點樹例子

### Example 2.2

考慮

\[
V=\{1,2,3,4,5\},\qquad
E=\{(1,3),(2,3),(3,4),(4,5)\}.
\]

選出相鄰差皆為 `\(K=5\)` 且座標和為零的向量

\[
y=(-6,-6,-1,4,9)^T.
\]

解 `\(L(G_C)y=\alpha y\)` 與總權重條件
`\(c_{13}+c_{23}+c_{34}+c_{45}=4\)`，得到

\[
\alpha=\widehat a(G)=\frac{10}{17},
\]

\[
c_{13}=c_{23}=\frac{12}{17},\qquad
c_{34}=\frac{26}{17},\qquad
c_{45}=\frac{18}{17}.
\]

Proposition 1.5 確認 `\(\alpha\)` 是第二小特徵值，Theorem 2.1 確認 valuation optimal。

## 4. Path 的閉式解

> 原論文在 Example 2.2 後直接使用編號 Theorem 2.4；本文照原編號保留。

### Theorem 2.4

對 `\(n\ge2\)` 個頂點的 path `\(P_n\)`，

\[
\widehat a(P_n)=\frac{12}{n(n+1)}. \tag{19}
\]

若邊為 `\((k,k+1)\)`，最佳權重為

\[
c_{k,k+1}=c_{k+1,k}
=\frac{6k(n-k)}{n(n+1)},
\qquad k=1,\ldots,n-1. \tag{20}
\]

取

\[
y_k=n+1-2k,
\]

則 `\(\sum_k y_k=0\)` 且每條邊的差絕對值皆為 2。式 (19)、(20) 使
`\(L(P_{n,C})y=\widehat a(P_n)y\)`，並滿足 `\(\sum c_{k,k+1}=n-1\)`；再由
Proposition 1.5 與 Theorem 2.1 完成證明。

## Repo 研究筆記

### A. 最佳 eigenvector 是等斜率的 metric coordinate

對樹而言所有 optimal edges 都必須為正，故 (15) 在每條邊成立。把
`\(|y_i-y_j|=K\)` 除以 `\(K\)` 後，`\(y\)` 沿樹每走一條邊固定變化 1。
這正是後文把 Fiedler vector 認成「到某個邊內點／頂點的 signed distance」的橋樑。

### B. Path 是很好的實作 oracle

若之後新增 `absolute_algebraic_connectivity()` 與 `optimal_valuation()`，path 測試可直接使用：

\[
\widehat a(P_n)=\frac{12}{n(n+1)},\qquad
c_k=\frac{6k(n-k)}{n(n+1)}.
\]

應同時驗證：

- `\(c_k>0\)` 且左右對稱 `\(c_k=c_{n-k}\)`；
- `\(\sum c_k=n-1\)`；
- weighted Laplacian 的第二特徵值符合閉式；
- 對應 eigenvector 與 `\((n-1,n-3,\ldots,1-n)\)` 共線。

### C. 數值最佳化的陷阱

直接對 edge weights 用一般 optimizer 時，`\(\lambda_2\)` 在重根處不可微；Theorem 2.1 又只處理 simple case。
對 tree 應優先使用 Chapter 5 的閉式。若研究一般圖，較自然的表達是 semidefinite optimization，或用
eigenspace subgradient，而不是假設 everywhere differentiable。
