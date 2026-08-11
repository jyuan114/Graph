# Chapter 4 — Absolute Center of Gravity and Variance

> 原文：Section 3, “The Absolute Center of Gravity and the Variance of a Graph”，紙本 pp. 93–97。
> 本章為研究閱讀整理；定理與公式編號沿用原文。

[上一章](Chapter3.md) · [回到索引](Fiedler1990.md) · [下一章](Chapter5.md)

## 1. Metric graph、平方距離和與 variance

令 `\(G=(V,E)\)` 連通。把每條邊視為長度 1 的線段，除了頂點外也允許邊內點，得到
metric space `\(G_m\)`。距離 `\(d(P,Q)\)` 是兩點間最短路徑的長度。

定義

\[
S(X)=\sum_{k\in V}d(X,k)^2. \tag{21}
\]

任何使 `\(S(X)\)` 最小的 `\(M\in G_m\)` 稱為 absolute center of gravity。
再令 `\(n=|V|\)`，定義

\[
v(G)=\frac{1}{n-1}\min_{X\in G_m}S(X). \tag{22}
\]

一般圖可能有多個 absolute centers（例如 triangle）；樹則會有唯一中心。

對樹 `\(T\)` 的相鄰有序頂點 `\((i,k)\)`，`\(B(i,k)\)` 表示所有「從
`\(i\)` 到該點的唯一路徑經過 `\(k\)`」的頂點；等價地，它是刪去邊
`\((i,k)\)` 後位於 `\(k\)` 那一側的 branch。

## 2. 邊上的 quadratic profile

### Lemma 3.1

令 `\((p,q)\)` 是 `\(n\)` 頂點樹的一條邊。對該邊上點 `\(X\)`，令
`\(x=d(p,X)\in[0,1]\)`，則

\[
S(X)=S(p)+\bigl(S(q)-S(p)-n\bigr)x+nx^2. \tag{23}
\]

因此若 `\(S(q)-S(p)\ge n\)`，此邊上的最小值在 `\(p\)` 取得。

推導方式是把頂點分成 `\(B(p,q)\)` 與 `\(B(q,p)\)`：前者到 `\(X\)` 的距離相對
`\(p\)` 減少 `\(x\)`，後者增加 `\(x\)`，展開平方和後再用 `\(S(q)-S(p)\)` 消去一次項。

### Lemma 3.2

若 `\((i_1,i_2,i_3)\)` 是樹中的 2-path，則

\[
S(i_1)-2S(i_2)+S(i_3)\ge2n.
\]

等號若且唯若 `\(i_2\)` 在樹中的 degree 為 2。這是沿樹路徑的離散嚴格凸性。

## 3. 樹的唯一 center

### Theorem 3.3

令 `\(T=(V,E)\)` 為 `\(n\)` 頂點樹。`\(T_m\)` 中存在唯一 absolute center of gravity
`\(M\)`，而且恰為以下一種情形。

#### Case (i)：中心是頂點

存在 `\(u\in V\)` 使對所有 `\(k\ne u\)`，

\[
S(u)\le S(k)-n. \tag{24}
\]

此時 `\(M=u\)`，且

\[
v(T)=\frac{S(u)}{n-1}. \tag{27}
\]

#### Case (ii)：中心在邊內

存在邊 `\((p,q)\in E\)` 使

\[
|S(p)-S(q)|<n. \tag{25}
\]

此時 `\(M\)` 是該邊內唯一滿足

\[
d(M,p)=\frac{n+S(p)-S(q)}{2n},
\]

\[
d(M,q)=\frac{n+S(q)-S(p)}{2n} \tag{26}
\]

的點。`\(S(p)\)` 與 `\(S(q)\)` 是所有 vertex values 中最小的兩個，且相差小於
`\(n\)`。variance 可寫成

\[
v(T)=\frac{S(M)}{n-1}
=\frac{S(q)-n d(M,q)^2}{n-1}, \tag{28}
\]

也可完全用 `\(S(p),S(q),n\)` 表示：

\[
v(T)=
\frac{4nS(q)-\bigl(n+S(q)-S(p)\bigr)^2}{4n(n-1)}.
\]

#### 全域下界

兩種情形都滿足

\[
S(X)\ge S(M)+n d(M,X)^2
\qquad\text{for all }X\in T_m. \tag{29}
\]

這同時給出唯一性：若 `\(X\ne M\)`，右側嚴格大於 `\(S(M)\)`。

### 證明主線

1. 若每條邊兩端的 `\(S\)` 差至少 `\(n\)`，Lemma 3.1 迫使全域最小值在某頂點 `\(u\)`。
2. 用 Lemma 3.2 沿從 `\(u\)` 出發的 path 歸納，證明每走遠一段，`\(S\)` 至少按
   `\(n d^2\)` 增長，得到 (29)。
3. 否則有一條邊滿足 (25)，由式 (23) 的 quadratic minimum 得到 (26)。
4. 再向該邊兩側沿 path 歸納，得到相同的全域下界，並證明端點 `\(p,q\)` 是最小的兩個 vertex values。

### Remark 3.4

若 `\(M\)` 位於邊 `\((p,q)\)` 內，局部最小的一階條件等價於兩側距離總和相等：

\[
\sum_{k\in B(p,q)}d(M,k)
=
\sum_{k\in B(q,p)}d(M,k).
\]

## Repo 研究筆記

### A. 這一章幾乎已在 `Graph.py` 落地

| 論文概念 | 目前 API |
| --- | --- |
| vertex distance `\(d(i,j)\)` | `shortest_path_distance_matrix()` |
| vertex value `\(S(i)\)` | `sum_squared_distances_at_vertex(i)` |
| 邊上 `\(S(X)\)` | `sum_squared_distance_profile_on_edge(u, v)` |
| 某邊最小點 | `min_sum_squared_distance_on_edge(u, v)` |
| 全圖 center(s) 與 `\(S(M)\)` | `min_sum_squared_distance()` |

若圖是非空連通樹，`min_sum_squared_distance()` 理論上應只回傳一個 point；其
`value` 是 `\(S(M)\)`，故 `\(v(T)=\text{value}/(n-1)\)`。

### B. 為什麼程式回傳 piecewise quadratic

Lemma 3.1 的單一 quadratic 只對樹成立。一般圖中，從邊內點 `\(X\)` 到某頂點的最短路徑可能在
`\(p\)` 端與 `\(q\)` 端之間切換，因此每個頂點貢獻

\[
\min\{x+d(p,k),\ 1-x+d(q,k)\}^2,
\]

總和自然是 piecewise quadratic。`Graph.sum_squared_distance_profile_on_edge()` 的 switch points
就是兩條路徑等長的位置。對 tree 而言每個頂點固定屬於某一側，應退化成單一 segment；這可作為重要回歸測試。

### C. 邊權重與 metric 長度是兩件事

原論文的 `\(c_{ij}\)` 是 Laplacian valuation，不是 edge length。Section 3 的每條結構邊長固定為 1。
因此目前 distance API 忽略 Graph 儲存的 weight，和論文設定一致。未來若另加 weighted shortest-path，應使用不同 API 名稱，不能悄悄改變這組研究函式的語意。

### D. 建議的 tree-specific 驗證

對每條樹邊 `\((p,q)\)`：

- profile 應只有一段；
- 係數應是 `\(a=n\)`、`\(b=S(q)-S(p)-n\)`、`\(c=S(p)\)`；
- 全域結果應只有一個 center；
- 應滿足 (29)，可在所有 vertices 與每條邊的臨界點抽查。
