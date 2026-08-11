# Chapter 1 — Introduction

> 原文：Section 0, “Introduction”，紙本 pp. 85–86。
> 本章為研究閱讀整理；式號沿用原文。

[回到索引](Fiedler1990.md) · [下一章](Chapter2.md)

## 1. 問題設定

令 `\(G=(V,E)\)` 為有限無向圖，頂點編號為 `\(1,\ldots,n\)`，其中
`\(n=|V|\)`。每條無序邊在求和中只計一次。

無權 Laplacian `\(L(G)\)` 由二次型定義：

\[
x^T L(G)x=\sum_{(i,k)\in E}(x_i-x_k)^2. \tag{1}
\]

圖的 algebraic connectivity `\(a(G)\)` 是 `\(L(G)\)` 的第二小特徵值。

更一般地，valuation `\(C\)` 為每條邊指定非負且對稱的權重
`\(c_{ik}=c_{ki}\)`。帶權圖記為 `\(G_C=(V,E,C)\)`，其 Laplacian 滿足

\[
x^T L(G_C)x=\sum_{(i,k)\in E}c_{ik}(x_i-x_k)^2. \tag{2}
\]

`\(a(G_C)\)` 同樣定義為 `\(L(G_C)\)` 的第二小特徵值。

## 2. Laplacian 與變分刻畫

令

\[
e=(1,1,\ldots,1)^T.
\]

Laplacian 半正定，且

\[
L(G_C)e=0. \tag{3}
\]

在所有與 `\(e\)` 正交的單位向量所成集合

\[
\mathcal S=
\left\{x\in\mathbb R^n:
\sum_{i=1}^n x_i=0,
\ \sum_{i=1}^n x_i^2=1
\right\}
\]

上，Courant–Fischer 原理給出

\[
a(G_C)=\min_{x\in\mathcal S}x^T L(G_C)x. \tag{5}
\]

## 3. Absolute algebraic connectivity

定義允許的 valuations 集合

\[
\mathcal C(G)=
\left\{C:c_{ik}\ge 0,
\ \sum_{(i,k)\in E}c_{ik}=|E|
\right\}. \tag{7}
\]

亦即邊權重平均為 1。圖的 absolute（modified）algebraic connectivity 為

\[
\widehat a(G)=\max_{C\in\mathcal C(G)}a(G_C). \tag{6}
\]

所有邊權重皆為 1 的普通圖也在 `\(\mathcal C(G)\)` 中，因此

\[
a(G)\le \widehat a(G). \tag{8}
\]

## 4. 論文目標

論文將完成樹的最佳化問題，並證明 `\(\widehat a(T)\)` 與樹的 absolute
center of gravity 及 variance 互為幾何／譜論兩面的描述：

- Section 1 準備 Laplacian、慣性與樹上 Fiedler eigenvector 的工具。
- Section 2 先研究一般圖，刻畫簡單最優特徵值的必要與充分條件。
- Section 3 把邊內點也納入，定義平方距離和 `\(S(X)\)` 與 variance。
- Section 4 對樹證明 `\(\widehat a(T)=1/v(T)\)`。

## Repo 研究筆記

### A. 目前程式已經對應的部分

- `Graph.laplacian_matrix()` 實作 `\(L=D-A\)`，與式 (2) 一致；Graph 物件中儲存的 edge weight 就是 `\(c_{ik}\)`。
- `Graph.laplacian_spectrum()` 用 `numpy.linalg.eigh` 回傳遞增特徵值，所以索引 1 是 `\(a(G_C)\)`（圖至少有兩個頂點時）。
- `Graph.spectral_layout()` 用第二、第三小特徵向量作座標；其中第二小特徵向量正是通常所稱的 Fiedler vector。

### B. 尚未實作的最佳化層

目前 `Graph` 能計算「某組既定邊權」的 `\(a(G_C)\)`，但還沒有：

1. 檢查／正規化 `\(C\in\mathcal C(G)\)`；
2. 在 `\(\mathcal C(G)\)` 上最大化 `\(a(G_C)\)`；
3. 回傳 `\(\widehat a(G)\)` 與最佳 valuation。

對樹不必做一般數值最佳化：後續主定理會給出由 center of gravity 直接計算的閉式方法。

### C. 尺度檢查

若所有邊權同乘 `\(r>0\)`，則 `\(L\)` 與所有 Laplacian 特徵值也同乘
`\(r\)`。因此式 (7) 的總權重限制不是裝飾，而是排除任意放大權重造成的無界最大值。
