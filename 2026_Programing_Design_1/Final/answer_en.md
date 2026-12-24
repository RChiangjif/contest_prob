# PD1 Final Editorial（english version）

> Every problem is split into three parts: Statement (a short summary of what is asked), Approach (the knowledge you need), Notes (Final review or words from the TA).
> Try to think it through, then open the matching collapsible section — and read this together with the final problem booklet.

## pA

## pB

## pC. Scared Daniel

> easy
> Writer: 小叡叡

<details>
<summary>Statement</summary>

Given an $n \times m$ matrix $a$ and an $r \times c$ matrix $g$, count the $r \times c$ contiguous blocks of $a$ that differ from $g$ in at most $t$ cells.

</details>

<details>
<summary>Approach</summary>

Try every possible top-left corner. For each one, compare the whole block with $g$ cell by cell and count the cells that differ. If the count is at most $t$, increase the answer by one.

This takes four nested loops:

- The outer two, `i` and `j`, are the position of the block's top-left corner
- The inner two, `x` and `y`, are the position inside the block, comparing `a[i + x][j + y]` with `g[x][y]`

The block must stay inside the matrix, so the top-left corner must satisfy `i + r <= n` and `j + c <= m`.

Reference implementation:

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
<summary>Notes</summary>
</details>

## pD. Hardworking Daniel

> hard
> Writer: 小叡叡

<details>
<summary>Statement</summary>

Given a 01 string of length $n$, a maximal run of equal characters is one segment. Each operation chooses a range $[l, r]$ and reverses it. Find the minimum number of segments after exactly $k$ operations.

</details>

<details>
<summary>Approach</summary>

First count the segments in the original string and call the result $s$: start from 1 and add one for every pair of adjacent characters that differ.

Next, notice that one operation can choose a maximal stretch of the form `000...111...` or `111...000...` and reverse it, which removes 2 segments.

So every operation can remove two segments, until only two are left (one segment of `0`s and one segment of `1`s).

Exactly $k$ operations are required, but any extra operation can choose $l = r$, which changes nothing.

So the answer is:

- $s = 1$ (all characters are the same): the answer is $1$
- Otherwise: the answer is $\max(2, s - 2k)$

Reference implementation:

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
<summary>Notes</summary>

If you did not find the formula, $n$ and $k$ are both small, so bravely performing the $k$ reversals as described above also passes.

</details>

## pE

## pF. Danieleeoo

> easy
> Writer: 小叡叡

<details>
<summary>Statement</summary>

Write two functions: `encode` turns a string $S$ of $n$ lowercase English letters into a 01 string $T$, and `decode` turns $T$ back into $S$. You design the encoding yourself. It is guaranteed that more than $\frac{2}{3}n$ of the characters in $S$ are `m`.

There are three stages, each with its own limit on the length of $T$:

| Problem | Length limit | Score |
|:---:|:---:|:---:|
| F-1 | $8n$ | 10 |
| F-2 | $5n$ | 5 |
| F-3 | $4n$ | 10 |

</details>

<details>
<summary>Approach</summary>

The solutions below are not the only ones. There are other ways to do it, so feel free to come up with your own.

**F-1: 8 bits per character**

A `char` has 8 bits, so simply write the ASCII value of each character as an 8-digit binary number.

**F-2: 5 bits per character**

There are only 26 lowercase letters, and $2^5 = 32 \ge 26$. Map `a` to `z` onto 0 to 25, and 5 binary digits are enough.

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

**F-3: give `m` a shorter code**

Nothing so far uses the fact that there are many `m`s. Since `m` is the most common character, give it a short code. The other letters can then afford a longer one:

- `m`: written as `1`, 1 bit in total
- Any other letter: a `0` followed by its 5 bits, 6 bits in total

`decode` reads one bit at a time. A `1` means `m`. A `0` means the next 5 bits should be read and turned back into a letter.

Suppose $x$ characters are not `m`. Then $x < \frac{n}{3}$, and the total length is

$$(n - x) + 6x = n + 5x < \frac{8}{3}n$$

That is about $2.67n$, so this program passes F-1, F-2 and F-3:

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
<summary>Notes</summary>

**Easter egg**: Alice and Bob are using exactly the F-3 encoding above. Pass the two strings at the beginning of the problem to `decode` to see what they say:
- Alice: `ilovedaniel`
- Bob: `metoo`

</details>
