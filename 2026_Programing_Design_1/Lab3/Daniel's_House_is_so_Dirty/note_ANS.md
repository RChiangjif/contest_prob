## pC. Daniel 家真的超髒

> easy
> 出題者：小叡叡

<details>
<summary>題目敘述</summary>

給一個 r*c 的二維陣列，每格可以是 $0$、$1$ 或 $2$，求可以把高度 $1$ 和 $2$ 的垃圾疊成高度 $1, 2, 3, \ldots, k$ 時，最大的 $k$ 是多少。每個垃圾只能用一次，連高度 $1$ 都做不出來就輸出 $0$。

</details>

<details>
<summary>作法</summary>

垃圾的位置不重要，只要數出 $1$ 和 $2$ 各有幾個，記為 $c_1$、$c_2$。

做得出高度 $1$ 到 $k$ 的條件是：

1. 奇數高度的樹每棵至少要一個 $1$：$\lceil k/2 \rceil \le c_1$
2. 總高度不能超過垃圾的總高度：$k(k+1)/2 \le c_1 + 2c_2$

這兩個條件同時成立就一定做得出來：先給每棵奇數高度的樹放一個 $1$，剩下要補的高度都是偶數，每兩格用一個 $2$ 或兩個 $1$ 補都可以，條件 2 保證材料夠。

從 $k = 0$ 往上加到條件不成立為止，就可以找到答案。

也可以直接模擬，依序做每棵樹，能用 $2$ 就用 $2$，不夠再用 $1$ 補，直到做不出來。

</details>


# English version

## pC. Daniel's House Is So Dirty

> easy
> Author: 小叡叡

<details>
<summary>Problem Statement</summary>

Given an r*c 2D array where each cell is $0$, $1$ or $2$, find the largest $k$ such that the garbage of heights $1$ and $2$ can be stacked into heights $1, 2, 3, \ldots, k$. Each piece of garbage can be used only once. If even height $1$ cannot be made, print $0$.

</details>

<details>
<summary>Solution</summary>

The positions of the garbage don't matter. Just count the $1$s and the $2$s, and call the counts $c_1$ and $c_2$.

The conditions for making heights $1$ to $k$ are:

1. Every tree of odd height needs at least one $1$: $\lceil k/2 \rceil \le c_1$
2. The total height cannot exceed the total height of the garbage: $k(k+1)/2 \le c_1 + 2c_2$

If both conditions hold, the trees can always be made: first put one $1$ in each tree of odd height. The height still missing from every tree is now even, and each $2$ units of it can be filled with either one $2$ or two $1$s. Condition 2 guarantees there is enough garbage.

Start from $k = 0$ and keep increasing $k$ until a condition fails, and you will find the answer.

You can also simulate it directly: make the trees in order, use $2$s whenever possible and fill the rest with $1$s, until a tree can't be made.

</details>
