# Chapter 2 — Preliminaries

> 原文：Section 1, “Preliminaries”，紙本 pp. 86–89。
> 本章為研究閱讀整理；命題編號沿用原文。

[上一章](Chapter1.md) · [回到索引](Fiedler1990.md) · [下一章](Chapter3.md)

## 1. Valuation 的基本性質

### Proposition 1.1

令 `\(G=(V,E)\)` 為圖。

1. 對任何 valuation `\(C\)`，`\(a(G_C)\ge 0\)`。令 `\(E_0\)` 為正權重邊集合，則
   `\(a(G_C)>0\)` 若且唯若 `\(G_0=(V,E_0)\)` 連通。
2. 若 `\(C,D,H\)` 為 valuations，則：
   - `\(C\le D\)`（逐邊比較）推出 `\(a(G_C)\le a(G_D)\)`；
   - 若 `\(H=C+D\)`，則
     `\(a(G_H)\ge a(G_C)+a(G_D)\)`。

這些性質直接來自式 (5) 的最小 Rayleigh quotient。

## 2. 對稱矩陣的 inertia

對稱矩陣 `\(A\)` 的 inertia 記為
`\(\operatorname{In}A=(u_+,u_-,u_0)\)`，分別是正、負、零特徵值數（含重數）。

### Proposition 1.2

設

\[
A=\begin{pmatrix}
\alpha&C^T\\
C&B
\end{pmatrix}
\]

為 `\(n\times n\)` 實對稱矩陣，`\(B\)` 為 `\((n-1)\times(n-1)\)`。
若存在 `\(u\)` 使

\[
Bu=0,\qquad C^Tu\ne0,
\]

則

\[
\operatorname{In}A=\operatorname{In}B+(1,1,-1).
\]

它在後文用來從「移除一個分岔頂點後的 block diagonal 部分」推回完整
Laplacian 的特徵值重數。

## 3. Acyclic matrix 的 eigenvector 符號

若對任意至少三個互異指標形成的 cycle product 都為零，對稱矩陣
`\(A=(a_{ik})\)` 稱為 acyclic。樹的不可約 Laplacian 正是這類矩陣。

### Proposition 1.3

令不可約 acyclic 矩陣 `\(A\)` 的特徵值依遞減順序為
`\(\lambda_1\ge\cdots\ge\lambda_n\)`。若 eigenvector `\(y=(y_i)\)` 無零座標，且恰有
`\(s\)` 個無序 pair 滿足

\[
a_{ik}y_i y_k<0,
\]

則 `\(\lambda_{s+1}\)` 是 simple eigenvalue，且 `\(y\)` 是其 eigenvector。

## 4. 樹上 algebraic connectivity eigenvector

### Proposition 1.4

對樹 `\(T_C=(V,E,C)\)`，令 `\(y\)` 是對應 `\(a(T_C)\)` 的 eigenvector。
恰有以下一種情形：

- **Case A（characteristic edge）**：所有 `\(y_i\ne0\)`，且只有一條邊
  `\((p,q)\)` 滿足 `\(y_p y_q<0\)`。任何穿過該邊的路徑上，`\(y_i\)` 嚴格單調。
- **Case B（characteristic vertex）**：存在唯一頂點 `\(v\)` 使 `\(y_v=0\)`，且
  `\(v\)` 的鄰點中同時有正、負座標。從 `\(v\)` 出發的任何路徑上，座標不是嚴格單調，就是整段為零。

### Proposition 1.5（部分逆命題）

若樹 Laplacian 的某個 eigenvector `\(y\)` 滿足：

1. 無零座標且只有一條 sign-changing edge；或
2. 恰有一個零座標 `\(y_v=0\)`，刪去 `\(v\)` 後每一分支上的座標皆為固定符號，

則 `\(y\)` 對應第二小特徵值 `\(a(T_C)\)`。

- 情形 1 中，`\(a(T_C)\)` 是 simple。
- 情形 2 中，若 `\(s=\deg(v)\)`，則重數為 `\(s-1\)`。
- 情形 2 的整個 eigenspace，可由各分支上 `\(y\)` 的 restriction 分別乘常數，再施加全座標和為零的條件得到。

證明的核心是把 `\(L(T_C)\)` 依 `\(v\)` 與其 `\(s\)` 個分支排成 arrow/block matrix：

\[
L(T_C)=
\begin{pmatrix}
a_0&a_1^T&a_2^T&\cdots&a_s^T\\
a_1&A_1&0&\cdots&0\\
a_2&0&A_2&\cdots&0\\
\vdots&\vdots&\vdots&\ddots&\vdots\\
a_s&0&0&\cdots&A_s
\end{pmatrix}. \tag{9}
\]

每個 `\(A_k\)` 是不可約 nonsingular M-matrix；再用 Proposition 1.2 計算
`\(L(T_C)-aI\)` 的 inertia。

## 5. 對稱性

### Proposition 1.6

若 `\(\Omega\)` 是圖 `\(G\)` 的 automorphism group，則在尋找
`\(\widehat a(G)\)` 時，可以只考慮「同一 edge orbit 上取相同權重」的 valuations。

### Corollary 1.7

若 `\(G\)` 是 edge-transitive，則唯一需要考慮的正規化對稱 valuation 是所有邊權皆為 1，因此

\[
\widehat a(G)=a(G).
\]

## Repo 研究筆記

### A. 正權重 support 才決定連通性

`Graph` 目前允許 weight 為 0；但 `shortest_path_distance_matrix()` 只看 adjacency
中是否有邊，不看權重是否為正。這對 Section 3 的「每條結構邊長度皆為 1」是刻意的，卻與 Proposition 1.1 的帶權 Laplacian support 不同。研究時需明確區分：

- 譜連通性：只保留 `\(c_{ij}>0\)` 的邊。
- 本 repo 的 metric distance：目前只要邊存在，就視為長度 1。

### B. 重根時不能只做 sign normalization

`Graph._normalize_eigenvector_signs()` 只固定單一 eigenvector 的正負方向。若
`\(a(T_C)\)` 有重數（典型為 center 在 degree `\(s\)` 的頂點），數值 eigensolver 可以在
`\((s-1)\)` 維 eigenspace 中任意旋轉基底；因此不同平台的 `spectral_layout()` 仍可能不同。
若研究重數／分支結構，應比較 eigenspace projector 或依分支建立理論基底，而非逐欄比較 eigenvector。

### C. 後文的兩種中心型態已在此預告

characteristic edge 與 characteristic vertex 並非只有符號圖像上的差別。主定理會證明它們分別對應：

- absolute center of gravity 落在邊內 `\(\Rightarrow\)` 最佳 `\(\widehat a(T)\)` simple；
- center 落在頂點 `\(v\)` `\(\Rightarrow\)` 重數 `\(\deg(v)-1\)`。
