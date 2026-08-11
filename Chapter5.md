# Chapter 5 — Main Theorem

> 原文：Section 4, “Main Theorem”，紙本 pp. 97–106。
> 本章為研究閱讀整理；定理與公式編號沿用原文。

[上一章](Chapter4.md) · [回到索引](Fiedler1990.md) · [參考文獻](References.md)

## 1. 從 eigenvector 反解 edge valuation

### Lemma 4.1

令 `\(T=(V,E)\)` 為至少兩個頂點的樹。給定兩個 vertex valuations
`\(y=(y_i)\)`、`\(z=(z_i)\)`，滿足

\[
\sum_{i\in V}z_i=0, \tag{33}
\]

以及每條邊上

\[
y_i\ne y_j\qquad ((i,j)\in E), \tag{34}
\]

則存在唯一對稱 edge valuation `\(C=(c_{ij})\)`（此處不先要求非負）使

\[
\sum_{j:(i,j)\in E}c_{ij}(y_i-y_j)=z_i
\qquad (i\in V). \tag{35}
\]

對每條有序邊 `\((i,j)\)`，解為

\[
c_{ij}=c_{ji}
=\frac{1}{y_i-y_j}
\sum_{k\in B(j,i)}z_k. \tag{36}
\]

證明對頂點數歸納：移除 leaf `\(s\)` 與其 incident edge `\((s,t)\)`，先由 leaf equation
唯一決定 `\(c_{st}\)`，再把 `\(z_t\)` 替換為 `\(z_t+z_s\)`，化成小一階的樹。

## 2. 中心在頂點時的 valuation

### Lemma 4.2

令 `\(w\)` 是樹 `\(T\)` 中 degree `\(s\ge2\)` 的頂點，`\(B_1,\ldots,B_s\)` 是以
`\(w\)` 為根的分支。定義

\[
y_w=0,
\qquad
y_i=K_t d(w,i)\quad (i\in B_t), \tag{39}
\]

其中每個 `\(K_t\ne0\)`，並選到

\[
\sum_{i\in V}y_i=0. \tag{40}
\]

則存在唯一 `\(C_w\in\mathcal C(T)\)`，使 `\(y\)` 是 `\(L(T_{C_w})\)` 對應
`\(a(T_{C_w})\)` 的 eigenvector。這個 `\(C_w\)` 不依賴各 `\(K_t\)` 的選擇，且：

- `\(a(T_{C_w})\)` 的重數為 `\(s-1\)`；
- `\(a(T_{C_w})\)` 滿足

\[
a(T_{C_w})=\frac{|E|}{S(w)}. \tag{41}
\]

證明把 Lemma 4.1 中的 `\(z_i\)` 設為 `\(\gamma y_i\)`。在某個分支內可化為

\[
c_{ij}=\gamma\sum_{k\in B(i,j)}d(w,k), \tag{44}
\]

再由正規化 `\(\sum_E c_{ij}=|E|\)` 得

\[
|E|=\gamma S(w). \tag{46}
\]

## 3. 樹的 absolute algebraic connectivity

### Theorem 4.3（主定理）

令 `\(T=(V,E)\)` 為樹，`\(M\)` 是 metric tree `\(T_m\)` 的 absolute center of gravity。
則

\[
\boxed{\widehat a(T)=\frac{1}{v(T)}}. \tag{47}
\]

因為樹有 `\(|E|=|V|-1\)`，也可寫成

\[
\widehat a(T)=\frac{|V|-1}{S(M)}.
\]

達成最大值的 edge valuation `\(C=(c_{ij})\)` 唯一。對邊 `\((i,j)\)`，將方向選成
`\(B(i,j)\)` 是不含 `\(M\)` 的那一側，則

\[
\boxed{
c_{ij}=rac{1}{v(T)}
\sum_{k\in B(i,j)}d(M,k)
}. \tag{48}
\]

若 `\(M\)` 落在 `\((i,j)\)` 內，兩側的距離總和由 Remark 3.4 相等，所以從任一側計算
都得到同一個 `\(c_{ij}\)`。

### Case A：`\(M\)` 在邊內

此時 `\(\widehat a(T)\)` 是 `\(L(T_C)\)` 的 simple eigenvalue。設 `\(B_1,B_2\)` 為
包含 `\(M\)` 的邊之兩側分支；在整體 scalar multiple 不計下，對應 eigenvector 為 signed distance：

\[
y_j=d(M,j)\quad(j\in B_1),
\qquad
y_j=-d(M,j)\quad(j\in B_2).
\]

所以每條 edge 上 `\(|y_i-y_j|=1\)`，唯一 sign-changing edge 正是包含 `\(M\)` 的邊。

### Case B：`\(M\)` 是頂點

令 `\(s=\deg(M)\)`。除單頂點樹外，必有 `\(s\ge2\)`，而
`\(\widehat a(T)\)` 的重數為 `\(s-1\)`。

對每個以 `\(M\)` 為根的分支 `\(B_t\)`，定義 branch-distance vector

\[
y_j^{(t)}=
\begin{cases}
d(M,j),&j\in B_t,\\
0,&j\notin B_t.
\end{cases}
\]

整個 `\(\widehat a(T)\)` eigenspace 恰由

\[
y=\sum_{t=1}^s k_t y^{(t)} \tag{49}
\]

組成，其中係數不全為零，且需滿足與常數向量正交的條件

\[
\sum_{t=1}^s k_t
\sum_{j\in V}y_j^{(t)}=0. \tag{50}
\]

## 4. 主定理證明架構

### 4.1 Simple case

Theorem 2.1 允許把 eigenvector 尺度調成

\[
|y_i-y_j|=1\quad((i,j)\in E),
\qquad
\sum_{k\in V}y_k=0. \tag{51–52}
\]

Proposition 1.4 給出唯一 sign-changing edge `\((i,j)\)`。在該邊內取點
`\(\widetilde M\)` 使

\[
d(\widetilde M,i)=y_i,
\qquad
d(\widetilde M,j)=-y_j. \tag{54}
\]

沿樹的單調性與單位 edge difference 表明 `\(y_k\)` 就是相對
`\(\widetilde M\)` 的 signed distance。由

\[
S(i)=\sum_k y_k^2+n y_i^2,
\qquad
S(j)=\sum_k y_k^2+n y_j^2, \tag{55–56}
\]

再套 Theorem 3.3，可證 `\(\widetilde M=M\)`。

Lemma 4.1 接著給出 optimal weights；利用 `\(\sum_E c_{ij}=n-1\)` 與每條邊
`\((y_i-y_j)^2=1\)`：

\[
n-1
=\sum_{(i,j)\in E}c_{ij}(y_i-y_j)^2
=\widehat a(T)\sum_{i\in V}y_i^2.
\]

而 `\(\sum_i y_i^2=S(M)\)`，所以

\[
\widehat a(T)=\frac{n-1}{S(M)}=\frac1{v(T)}.
\]

### 4.2 Multiple case

若 optimal eigenvector 有零座標，選一個非零座標數最多者。利用 Chapter 2 的 block form、
Proposition 1.2 與一個保持總 edge weight 的 block perturbation，證明：

1. 零座標只有中心候選頂點 `\(v\)` 一個；
2. 每個以 `\(v\)` 為根的分支都參與 eigenspace；
3. eigenvalue 重數恰為 `\(s-1\)`，其中 `\(s=\deg(v)\)`；
4. 每個分支上的 eigenvector 必是到 `\(v\)` 距離函數的常數倍。

第 4 點使用下一個引理。完成後套 Lemma 4.2，得到

\[
a(T_C)=\frac{n-1}{S(v)}. \tag{69}
\]

再與 edge-center 情形比較，排除真正的 `\(M\)` 落在邊內，最後推出 `\(M=v\)`，完成 (47)。

## 5. Rooted tree 上的獨立最佳化引理

### Lemma 4.4

令 `\(T_r=(V,E)\)` 為由 leaf root `\(r\)` 向外定向的 rooted tree。考慮所有 vertex valuations
`\(x=(x_i)\)`，滿足

\[
x_r=0,
\qquad
x_i<x_j\quad\text{if }(i,j)\in E.
\]

對有向邊 `\((i,j)\)`，令 `\(B(i,j)\)` 為以 `\(j\)` 開始的 descendant side。則

\[
\min_x
\sum_{(i,j)\in E}
\frac{1}{x_j-x_i}
\sum_{k\in B(i,j)}x_k \tag{64}
\]

若且唯若

\[
x_i=K d(r,i)
\qquad(K>0)
\]

時取得。

證明把 rooted tree 沿 root 鏡射成一棵對稱無向樹，將 `\(x\)` 奇對稱延拓為
`\(y\)`，再結合 Lemma 4.1、automorphism symmetry 與 Theorem 2.1。其研究意義是：
在固定順序與根值下，最佳 eigenvector 在每條邊上必有相同斜率。

### Example 4.5

對三頂點 directed path `\(1\to2\to3\)`，`\(0=x_1<x_2<x_3\)`，目標為

\[
\frac{x_2+x_3}{x_2-x_1}
+\frac{x_3}{x_3-x_2}.
\]

最小值恰在 `\(x_2=K,x_3=2K\)` 取得，且最小值為 5。

## 6. 結論

### Corollary 4.5

任何樹的 absolute algebraic connectivity 都是有理數。因為 center 是頂點或邊上的有理位置，
`\(S(M)\)` 為有理數，再由 `\(\widehat a(T)=(n-1)/S(M)\)` 得證。

### Remark 4.6

有理性不是一般圖的性質。對 cycle `\(C_n\)`，edge-transitivity 給出

\[
\widehat a(C_n)=a(C_n)
=2\left(1-\cos\frac{2\pi}{n}\right),
\]

它不必是有理數。

## Repo 研究筆記

### A. 目前程式距離完整閉式只差一層薄封裝

對非空連通 tree：

```text
center_result = graph.min_sum_squared_distance()
S_M = center_result.value
n = number of vertices
variance = S_M / (n - 1)
absolute_algebraic_connectivity = (n - 1) / S_M
```

仍須先驗證 graph 確實是 tree；`n=1` 時式 (22) 分母為零，API 應明確決定是拒絕或另作約定。

### B. 式 (48) 是最佳權重演算法

對每條 edge `\((i,j)\)`：

1. 找出刪邊後不含 `\(M\)` 的 component `\(B(i,j)\)`；
2. 累加其中所有 vertices 到 `\(M\)` 的距離；
3. 除以 `\(v(T)\)`。

得到的 weights 應驗證：

- 每個 `\(c_{ij}>0\)`；
- `\(\sum_Ec_{ij}=n-1\)`；
- 加權 Laplacian 的 `\(\lambda_2=1/v(T)\)`；
- 若 center 在 edge 內，`\(\lambda_2\)` simple；若在 vertex `\(M\)`，重數為
  `\(\deg(M)-1\)`。

### C. 兩個立即可用的 sanity checks

- **Star `\(S_n\)`**：center 是 hub，`\(S(M)=n-1\)`，所以 `\(v(T)=1\)`、
  `\(\widehat a(T)=1\)`；式 (48) 給每條 edge weight 1，重數 `\(n-2\)`。
- **Path `\(P_n\)`**：本章公式必重現 Chapter 3 的
  `\(\widehat a(P_n)=12/[n(n+1)]\)` 與
  `\(c_{k,k+1}=6k(n-k)/[n(n+1)]\)`。

### D. 浮點結果與「有理數」結論

目前 `Graph.py` 全部以 `float`／NumPy 計算，所以即使數學上結果為 rational，也只會得到近似值。
若研究需要驗證 Corollary 4.5，可在 tree-specific 路徑中用整數 `\(S(p),S(q)\)` 與式 (26)、(28)
透過 `fractions.Fraction` 保留 exact arithmetic；一般圖的 piecewise profile 則仍可維持 float API。

### E. `spectral_layout()` 的解讀

當 center 在邊內，第二 eigenvector 的理論方向由 signed distance 唯一決定（差 scalar/sign）。
當 center 是 degree `\(s>2\)` 的頂點，第二特徵值重數 `\(s-1\)`，layout 取到的是該空間中任意正交基底；
此時圖形的旋轉／分支方向不是主定理指定的唯一幾何物件。
