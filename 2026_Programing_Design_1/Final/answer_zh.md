# PD FINAL 題解

## 中文版

> 每題都分成三塊：**題目敘述**（簡要的題目要求）、**作法**（需要的知識與技巧）、**補充**（可能是期末常見 BUG 回顧或助教出題想法等等）
> 建議先自己想過再打開作法的折疊區塊，並配合 Final 題本服用。

## pA

## pB

## pC. Scared Daniel

> easy
> 出題者：小叡叡

<details>
<summary>題目敘述</summary>

給一個 $n \times m$ 的矩陣 $a$ 和一個 $r \times c$ 的矩陣 $g$，計算 $a$ 中有幾個 $r \times c$ 的連續區塊，和 $g$ 逐格比較後最多只有 $t$ 格不同。

</details>

<details>
<summary>作法</summary>

枚舉每個區塊的左上角，再把整個區塊和 $g$ 逐格比較，數出有幾格不同，不超過 $t$ 就把答案加一。

程式總共有四層迴圈：

- 外面兩層 `i`、`j` 是區塊左上角的位置
- 裡面兩層 `x`、`y` 是區塊內的位置，比較 `a[i + x][j + y]` 和 `g[x][y]`

區塊不能超出矩陣，所以左上角要滿足 `i + r <= n` 和 `j + c <= m`。

參考程式：

```c
#include <stdio.h>

int a[100][100], g[100][100];

int main()
{
    int n, m, r, c, t;
    scanf("%d%d%d%d%d", &n, &m, &r, &c, &t);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            scanf("%d", &a[i][j]);
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++)
            scanf("%d", &g[i][j]);

    int k = 0;
    for (int i = 0; i + r <= n; i++) {
        for (int j = 0; j + c <= m; j++) {
            int diff = 0;
            for (int x = 0; x < r; x++)
                for (int y = 0; y < c; y++)
                    if (a[i + x][j + y] != g[x][y])
                        diff++;
            if (diff <= t)
                k++;
        }
    }

    printf("%d\n", k);
}
```

</details>

<details>
<summary>補充</summary>
</details>

## pD. Hardworking Daniel

> hard
> 出題者：小叡叡

<details>
<summary>題目敘述</summary>

給一個長度為 $n$ 的 01 字串，連續相同的字元算一段。每次操作可以選一個區間 $[l, r]$ 並把它反轉，求剛好操作 $k$ 次後，字串最少有幾段。

</details>

<details>
<summary>作法</summary>

先數出原本有幾段，記為 $s$：從 1 開始，每遇到一組相鄰且不同的字元就加一。

接著可以發現一次操作可以選擇一段最長的 `000...111...` 或是 `111...000...` 來翻轉，這樣可以減少 2 段。

所以可以每個操作都減少兩段，直到剩下兩段（ 一段 `0` 與一段 `1`）

題目要求剛好操作 $k$ 次，多出來的操作選 $l = r$ 就不會有任何改變。

所以答案是：

- $s = 1$（全部都是同一種字元）：答案是 $1$
- 其他情況：答案是 $\max(2, s - 2k)$

參考程式：

```c
#include <stdio.h>

int max(int a,int b)
{
    return a>b?a:b;
}

int main()
{
    int n, k;
    char a[1001];
    scanf("%d%d", &n, &k);
    scanf("%s", a);

    int s = 1;
    for (int i = 1; i < n; i++)
        if (a[i] != a[i - 1])
            s++;

    if (s > 1)
        s = max(2, s - 2 * k );
    printf("%d\n", s);
}
```

</details>

<details>
<summary>補充</summary>

如果沒有想到公式，$n$ 和 $k$ 都不大，照著上面的方法勇敢的反轉 $k$ 次也可以通過。

</details>

## pE

## pF. Danieleeoo

> easy
> 出題者：小叡叡

<details>
<summary>題目敘述</summary>

寫兩個函式：`encode` 把長度為 $n$ 的小寫英文字串 $S$ 轉成 01 字串 $T$，`decode` 把 $T$ 還原成 $S$。編碼方式自己設計，且保證 $S$ 中超過 $\frac{2}{3}n$ 個字元是 `m`。

依照 $T$ 的長度上限分成三題：

| 題目 | 長度上限 | 分數 |
|:---:|:---:|:---:|
| F-1 | $8n$ | 10 |
| F-2 | $5n$ | 5 |
| F-3 | $4n$ | 10 |

</details>

<details>
<summary>作法</summary>

以下解答並非唯一解，除了以下解答，也有其他的方法大家可以自行思考。

**F-1：每個字元用 8 個 bit**

一個 `char` 是 8 個 bit，直接把每個字元的 ASCII 值寫成 8 位的二進位即可。

**F-2：每個字元用 5 個 bit**

小寫字母只有 26 種，而 $2^5 = 32 \ge 26$，所以把 `a` ～ `z` 對應到 0 ～ 25，用 5 位的二進位就夠了。

```c
#include <stdlib.h>

char* encode(char* s, int n)
{
    char* t = malloc(5 * n + 1);
    int k = 0;
    for (int i = 0; i < n; i++) {
        int v = s[i] - 'a';
        for (int b = 4; b >= 0; b--)
            t[k++] = '0' + (v >> b & 1);
    }
    t[k] = '\0';
    return t;
}

char* decode(char* t, int n)
{
    char* ans = malloc(n + 1);
    int k = 0;
    for (int i = 0; i < n; i++) {
        int v = 0;
        for (int b = 0; b < 5; b++)
            v = v * 2 + (t[k++] - '0');
        ans[i] = 'a' + v;
    }
    ans[n] = '\0';
    return ans;
}
```

**F-3：讓 `m` 用比較短的編碼**

前面的作法都沒有用到「`m` 很多」這個條件。既然 `m` 最常出現，就讓它的編碼短一點，其他字母長一點也沒關係：

- `m`：用 `1` 表示，共 1 個 bit
- 其他字母：先放一個 `0`，再接 5 個 bits，共 6 個 bits

`decode` 每次先讀一個 bit。讀到 `1` 就是 `m`；讀到 `0` 就再往後讀 5 個 bit，還原成對應的字母。

假設有 $x$ 個字元不是 `m`，則 $x < \frac{n}{3}$，總長度是

$$(n - x) + 6x = n + 5x < \frac{8}{3}n$$

大約是 $2.67n$，所以這份程式 F-1、F-2、F-3 都能通過：

```c
#include <stdlib.h>

char* encode(char* s, int n)
{
    char* t = malloc(6 * n + 1);
    int k = 0;
    for (int i = 0; i < n; i++) {
        if (s[i] == 'm') {
            t[k++] = '1';
        } else {
            int v = s[i] - 'a';
            t[k++] = '0';
            for (int b = 4; b >= 0; b--)
                t[k++] = '0' + (v >> b & 1);
        }
    }
    t[k] = '\0';
    return t;
}

char* decode(char* t, int n)
{
    char* ans = malloc(n + 1);
    int k = 0;
    for (int i = 0; i < n; i++) {
        if (t[k++] == '1') {
            ans[i] = 'm';
        } else {
            int v = 0;
            for (int b = 0; b < 5; b++)
                v = v * 2 + (t[k++] - '0');
            ans[i] = 'a' + v;
        }
    }
    ans[n] = '\0';
    return ans;
}
```

</details>

<details>
<summary>補充</summary>

**彩蛋**：Alice 和 Bob 用的就是上面 F-3 的編碼，把題目開頭的兩個字串丟進 `decode` 就能看到答案：
- Alice：`ilovedaniel`
- Bob：`metoo`

</details>
