# Fiedler (1990) 閱讀索引

本文整理自 Miroslav Fiedler, “Absolute Algebraic Connectivity of Trees”,
*Linear and Multilinear Algebra* 26 (1990), 85–106，DOI:
`10.1080/03081089008817967`。原始檔為 [`fiedler1990.pdf`](fiedler1990.pdf)。
PDF 第 1 頁是下載資訊頁；論文紙本 pp. 85–106 對應 PDF 第 2–23 頁。

## 使用方式

這組 Markdown 是供本 repo 研究使用的「結構保真閱讀版」，不是逐字轉錄：

- 保留原論文的 section 編號、紙本頁碼、定義、命題、定理、關鍵公式、例子與證明主線。
- 公式編號沿用原文，方便回查 PDF。
- 每章的「Repo 研究筆記」是依目前 `Graph.py`、`test_Graph.py` 與 README 的實作脈絡新增，不屬於原文。
- 若需要引用原句或證明的逐行細節，仍應回查 PDF。

## 章節對照

| 檔案 | 原文 section | 紙本頁碼 | 主題 |
| --- | --- | --- | --- |
| [Chapter1.md](Chapter1.md) | 0 | 85–86 | Introduction |
| [Chapter2.md](Chapter2.md) | 1 | 86–89 | Preliminaries |
| [Chapter3.md](Chapter3.md) | 2 | 89–92 | Absolute Algebraic Connectivity |
| [Chapter4.md](Chapter4.md) | 3 | 93–97 | Absolute Center of Gravity and Variance |
| [Chapter5.md](Chapter5.md) | 4 | 97–106 | Main Theorem |
| [References.md](References.md) | References | 106 | 參考文獻 |

## 全文主線

對連通無向圖的每條邊給非負權重，且固定總權重為邊數。Fiedler 問：在所有這類權重中，Laplacian 的第二小特徵值最大能到多少？這個最大值記為
`\(\widehat a(G)\)`，稱為 absolute（modified）algebraic connectivity。

論文對樹得到完整答案。把每條邊視為長度 1，並允許點落在邊內；令

\[
S(X)=\sum_{k\in V}d(X,k)^2,
\qquad
v(T)=\frac{1}{|V|-1}\min_X S(X).
\]

若 `\(M\)` 是使 `\(S\)` 最小的唯一點（absolute center of gravity），則主定理為

\[
\boxed{\widehat a(T)=\frac{1}{v(T)}}.
\]

因此，這篇論文把一個「最佳化 Laplacian 邊權重」的譜問題，轉成「在度量樹上最小化頂點平方距離和」的幾何問題。

## 記號

- `\(G=(V,E)\)`：有限、無向、簡單圖；`\(n=|V|\)`。
- `\(C=(c_{ij})\)`：邊 valuation，即非負邊權重。
- `\(G_C=(V,E,C)\)`：帶權圖。
- `\(L(G_C)\)`：帶權 Laplacian。
- `\(a(G_C)=\lambda_2(L(G_C))\)`：algebraic connectivity。
- `\(\mathcal C(G)\)`：滿足 `\(c_{ij}\ge 0\)` 且 `\(\sum_E c_{ij}=|E|\)` 的 valuations。
- `\(\widehat a(G)=\max_{C\in\mathcal C(G)}a(G_C)\)`：absolute algebraic connectivity。
- `\(G_m\)`：將每條邊視為單位線段後得到的 metric graph。
- `\(B(i,j)\)`：樹中刪去邊 `\((i,j)\)` 後，位於 `\(j\)` 那一側的頂點集合。
- `\(S(X)=\sum_{k\in V}d(X,k)^2\)`。
- `\(M\)`：`\(S\)` 的最小點；對樹唯一。
- `\(v(G)=(n-1)^{-1}\min_X S(X)\)`：論文定義的 variance。

## 與目前 repo 的最短對照

`Graph.laplacian_matrix()` 與 `Graph.laplacian_spectrum()` 對應譜論一側；
`Graph.shortest_path_distance_matrix()`、`sum_squared_distances_at_vertex()`、
`sum_squared_distance_profile_on_edge()` 與 `min_sum_squared_distance()` 對應度量幾何一側。
目前程式已能求 `\(M\)` 與 `\(S(M)\)`，尚未把主定理封裝成
`\(\widehat a(T)=(n-1)/S(M)\)`，也尚未依式 (48) 建出唯一最佳邊 valuation。
