# PD1 Midterm Editorial（english version）

> Every problem is split into three parts: Statement (a short summary of what is asked), Approach (the knowledge you need), Note (Midterm review or words from the Ta).
> Try to think it through, then open the matching collapsible section — and read this together with the midterm problem booklet.

## pA. NAH, I'D WIN

> easy
> Writer: 高睿

<details>
<summary>Statement</summary>

Given two integers A and B, determine whether A+B is 0, and print the corresponding string.

</details>

<details>
<summary>Approach</summary>

Read the two integers, add them, and use if-else to decide the output.

</details>

<details>
<summary>Notes</summary>

This is an easy sign-in problem, meant to bring a smile to students' faces when they read it during the exam and to let them secure 10 points smoothly (it is a Jujutsu Kaisen reference).

</details>


## pB. Mortis's Pick
> easy
> Writer: 許育瑋

<details>
<summary>Statement</summary>

Given three integers $d, v, h$, the pick stays in the air for $t = \sqrt{h / 5}$ seconds (guaranteed to be an integer from 1 to 16). Output `Yes` if $v \times t \ge d$, otherwise `No`.

</details>

<details>
<summary>Approach</summary>

Compute $t$, then compare $v \times t$ with $d$ using if-else. Some ways to get $t$:

**Loop from $t = 1$ upward until $5 \times t \times t = h$**
```c
#include <stdio.h>

int main()
{
    int d, v, h;
    scanf("%d%d%d", &d, &v, &h);
    h /= 5;
    int t = 1;
    for (;t * t < h;t++)
        ;
    if (t * v >= d)
        printf("Yes\n");
    else
        printf("No\n");
}
```
**Square both sides and skip the square root entirely**:
$v \times t \ge d \iff v^2 \times (h / 5) \ge d^2$. The largest value is $1000^2 \times 256 \approx 2.6 \times 10^8$, which fits in an `int`
```c
#include <stdio.h>

int main()
{
    int d, v, h;
    scanf("%d%d%d", &d, &v, &h);
    printf(h * v * v >= d * d * 5 ? "Yes\n" : "No\n");
}
```

</details>

<details>
<summary>Notes</summary>

- During the exam, some students used `^` to mean $a^n$. In C, `^` is `xor`, a bitwise operator, not exponentiation
- `sqrt` and `pow` are not covered in this course, and you can solve this problem without them. Some students used `sqrt`. Used correctly, it passes every test case. Within this problem's limits there is no floating-point error either (when floating-point error is possible, checking whether two values are equal may need to become $|a - b| < ε$ instead). `sqrt` requires `#include <math.h>`. Reference implementation:
  ```c
  #include <stdio.h>
  #include <math.h>

  int main()
  {
      int d, v, h;
      scanf("%d%d%d", &d, &v, &h);
      int t = (int)sqrt(h / 5);
      // int t = (int)pow(h / 5, 0.5);
      if (t * v >= d)
          printf("Yes\n");
      else
          printf("No\n");
  }
  ```
  For more on floating-point numbers, see
  - IEEE 754
  - [Float Exposed](https://float.exposed/0x3f800000) (you can check that every value in this problem's range is represented exactly as a float, so there is no error)

</details>

---

## pC. Kurumi Quits FX
> easy
> Writer: 許育瑋

<details>
<summary>Statement</summary>

Given the closing prices $a_1, \ldots, a_n$ of $n$ days, for each $i = k, k+1, \ldots, n$, output the average of the $k$ prices from day $i-k+1$ to day $i$, rounded down.

</details>

<details>
<summary>Approach</summary>

Read the $n$ prices into an array. For each $i$ from $k$ to $n$, use a loop to add up $a_{i-k+1}$ through $a_i$, divide by $k$, and print it.

- All prices are positive, so C's integer division `sum / k` already rounds down; no floating point needed
- Each day re-adds $k$ numbers, so there are at most $1000 \times 1000 = 10^6$ additions. A computer does roughly $10^8$ simple operations per second, so this is easily fast enough under this problem's limits
- The largest sum is $1000 \times 10^4 = 10^7$, which fits in an `int`

In the code, `a[0]` holds day 1, so the average for day $i+1$ is the sum of `a[i-k+1]` through `a[i]`, divided by $k$:
```c
#include <stdio.h>

int main()
{
    int n, k;
    int a[1000];
    scanf("%d%d", &n, &k);
    for (int i = 0; i < n; i++)
        scanf("%d", &a[i]);
    for (int i = k - 1; i < n; i++) {
        int sum = 0;
        for (int j = i - k + 1; j <= i; j++)
            sum += a[j];
        printf("%d\n", sum / k);
    }
}
```

Going further: if $n$ and $k$ were as large as $2 \times 10^5$, the code above could need about $10^{10}$ additions, which is far too slow. Notice that two neighbouring windows differ only by one day at each end, so there is no need to re-add everything: add the new day's price to the sum and subtract the price that leaves the window (a sliding window), so each day takes only one addition and one subtraction. The code below only needs $k$ array slots, reusing them with `i % k`:
```c
#include <stdio.h>

int main()
{
    int n, k;
    int sum = 0;
    int array[200000] = {0};

    scanf("%d%d", &n, &k);

    for (int i = 0;i < n;i++) {
        sum -= array[i % k];
        scanf("%d", &array[i % k]);
        sum += array[i % k];
        if (i >= k - 1)
            printf("%d\n", sum / k);
    }
}
```

</details>

<details>
<summary>Notes</summary>

Common bugs (all seen in actual submissions):

- **Off-by-one**: with 0-indexed storage (`a[0]` is day 1), the last window is `a[n-k]` to `a[n-1]`, and there are $n-k+1$ lines to print
  - `for (int i = k; i < n; i++)` summing `a[i-k]` to `a[i-1]`: every window is right, but the last one is missing, so only $n-k$ lines are printed
  - Summing `a[i-m+1]` ($m$ from $k-1$ down to $0$): every window is shifted two places to the right, and the last one reads `a[n]`, past the end of the array
  - Run Sample 1 first and check that there are 6 lines and the first is 101; these mistakes show up immediately
- **Input order**: the input gives $n$ first, then $k$. `scanf("%d%d", &k, &n)` swaps them
- **Reversed loop condition**: in `for (int i = 0; i > n; i++)`, `0 > n` is false from the start, so the loop never runs and nothing is read into the array
- **Array too small**
  - `int a[8];`: exactly the $n$ of Sample 1, so the sample passes, but in the real tests $n$ can be up to 1000. Size the array from the limit in Constraints, not from the samples
  - `int a[] = {0};`: when the brackets are empty, the size comes from the number of values in the braces. `{0}` has one value, so `a` has **one element** (`sizeof(a)` is 4 bytes). It is not a large array filled with zeros;
    so `a[1]`, `a[2]`, … are already out of bounds
  - Going out of bounds overwrites nearby variables (such as `n`, `k`, `sum`), giving a wrong answer or a Runtime Error. Instead, use the limit from the problem: `int a[1000];`. To start with all zeros, write `int a[1000] = {0};` (every element not listed is set to 0)

</details>

## pD. Jason and Henry's Paramount War

> easy
> Writer: 小叡叡

<details>
<summary>Statement</summary>

Given $n$ pairs of integers $a_i, b_i$, count how many satisfy $a_i > b_i$.

</details>

<details>
<summary>Approach</summary>

Use a variable `k` to count Jason's wins, initialized to 0.

Read the $n$ pairs of vote counts in a loop. For each pair, use an if statement to check `a > b`. If true, increase `k` by one. After reading all the pairs, print `k`.

Reference implementation:

```c
#include <stdio.h>

int main()
{
    int n;
    int k = 0;
    scanf("%d", &n);

    for (int i = 0; i < n; i++) {
        int a, b;
        scanf("%d%d", &a, &b);
        if (a > b)
            k++;
    }

    printf("%d\n", k);
}
```

</details>

<details>
<summary>Notes</summary>

Any resemblance to real-life events is purely coincidental.

</details>

    
## pE. The Bar Owner's Ledger

> easy
> Writer: potato

<details>
<summary>Statement</summary>

The input has multiple lines and ends at EOF. Each line gives the number of customers `n` and their total spending `m` for one day. Each customer costs a fixed 200 dollars. For each day, compute the profit `m - n * 200` and print that day's result based on its sign. At the end, print the total profit.

</details>

<details>
<summary>Approach</summary>

Use `while (scanf("%d %d", &n, &m) != EOF)` to read each day's data until the end of the input.

For each day, compute the profit and print the result based on its sign:

- Greater than 0: print `Profit`
- Less than 0: print `Loss`. **Note that the amount lost must be printed as a positive number.**
- Equal to 0: print `Break even`

Add each day's profit to a running total, and print `Total` after the loop ends.

Reference solution:

```c
#include <stdio.h>

int main(void) {
    int n, m;
    int sum = 0, profit = 0, day = 1;
    while (scanf("%d %d", &n, &m) != EOF) {
        printf("Day %d: ", day++);
        profit = m - n * 200;
        if (profit < 0) printf("Loss %d\n", -profit);
        else if (profit > 0) printf("Profit %d\n", profit);
        else printf("Break even\n");
        sum += profit;
    }
    printf("Total: %d\n", sum);

    return 0;
}
```

</details>

<details>
<summary>Notes</summary>

### 1. Where to initialize the total

During the contest, some students wrote `sum = 0` inside the `while` loop, which reset the total every time a new day was read. Pay attention to a variable's scope and to when it is initialized: a variable that accumulates across loop iterations should be declared and initialized **outside** the loop.

### 2. Handling EOF with getchar

After the contest, we found that a few students parsed the input themselves with `getchar`. The input file for test case 40 **does not end with a newline**. If your code only stores a number when it reads a space or a newline, the last number is lost and you get WA.

The correct approach is to treat EOF as the end of a number too. Here is a getchar version for reference:

```c
#include <stdio.h>

int main(void) {
    int c, num = 0, has = 0, idx = 0;
    int vals[2], day = 0, total = 0;

    do {
        c = getchar();
        if (c >= '0' && c <= '9') {
            num = num * 10 + (c - '0');
            has = 1;
        } else if (has) {          /* a space, newline, or EOF ends a number */
            vals[idx++] = num;
            num = 0;
            has = 0;
            if (idx == 2) {
                int profit = vals[1] - vals[0] * 200;
                day++;
                total += profit;
                if (profit > 0) printf("Day %d: Profit %d\n", day, profit);
                else if (profit < 0) printf("Day %d: Loss %d\n", day, -profit);
                else printf("Day %d: Break even\n", day);
                idx = 0;
            }
        }
    } while (c != EOF);

    printf("Total: %d\n", total);
    return 0;
}
```

The `do-while` loop makes sure the loop body also runs for the read that returns EOF, so the last number gets stored. Also, `c` must be declared as `int`, not `char`; otherwise EOF may not be detected correctly.

### 3. About test case 40

After internal discussion, we decided that this test case is too tricky for Introduction to Programming I, and similar test cases will not appear in the future. **Students who got WA because of this test case have had the points for it added back.**

</details>

## pF. POSITION RELATIVE TO A CIRCUMCIRCLE

> medium
> Writer: potato


<details>
<summary>Statement</summary>

Given three non-collinear points $A, B, C$ in the plane and a query point $P$, determine the position of $P$ relative to the circumcircle of $\triangle ABC$.

</details>

<details>
<summary>Approach</summary>

Follow the hints and plug in the formula. Note that the constraints guarantee $x_{max} - x_{min} \le 10^4$, so the determinant can reach $10^{12} \gt 10^9$. You therefore need to store the determinant's intermediate results in `long long` to avoid overflow.

Reference solution:
```c
#include <stdio.h>

int main(void) {
    int n;
    scanf("%d", &n);
    long long ax, ay, bx, by, cx,cy, px, py;
    for (int i = 1; i <= n; i++) {
        scanf("%lld%lld%lld%lld%lld%lld%lld%lld", &ax, &ay, &bx, &by, &cx, &cy, &px, &py);
        ax -= px;
        ay -= py;
        bx -= px;
        by -= py;
        cx -= px;
        cy -= py;

        long long az = ax * ax + ay * ay;
        long long bz = bx * bx + by * by;
        long long cz = cx * cx + cy * cy;

        long long d = ax * (by * cz - cy * bz) - ay * (bx * cz - cx * bz) + az * (bx * cy - by * cx);
        printf(d ? (d > 0 ? "INSIDE\n": "OUTSIDE\n"): "ON\n");

    }

    return 0;
}
```
</details>

<details>
<summary>Notes</summary>

1. A few contestants mistook the centroid for the circumcenter, and some computed the circumcenter by intersecting perpendicular bisectors. The hints already give a complete method for this test. We recommend reading the whole statement first and then choosing the approach that is cheapest to implement; it can save a lot of time.
2. The test data was designed to reject floating-point solutions. We want everyone to see the inherent precision limits of floating-point numbers and to get into the habit of estimating, from the given constraints, how large the values can get during the computation and whether anything can go wrong.
3. One brave contestant expanded the full 4×4 determinant directly and still got AC. Under the given constraints, the squared terms can reach $10^{20}$ without translation, so this approach should overflow in theory. It passed only because the test data did not cover that case. We are not revoking the points, but next time please work out the ranges first and make sure nothing overflows before submitting.

</details>
    
## pG. MERGE SORT

> medium
> Writer: 高睿

<details>
<summary>Statement</summary>

Fill in the blanks of the two given functions, `msort` and `merge`, to complete a merge sort that follows the special rule.
The special rule is as follows:
![截圖 2026-11-14 晚上10.08.15](https://hackmd.io/_uploads/rklPok8AGe.png)
In short: in `msort`, if the current range has size 2, do not recurse any further. Instead, directly compare the two values in the range and swap them if the left one is larger.

</details>

<details>
<summary>Approach</summary>

Merge sort is actually very similar to the binary search taught in class: both keep cutting the range in half.
Blanks (1) and (2) can be filled in just by reading the rule.
* (1): Decide when `a[l..r] contains exactly 2 elements` -> `when r-l == 1`.
* (2): `swaps them if they are wrong order`. Many places in the problem set show that the correct order is ascending (e.g., the sample output), so "wrong order" means `a[l] > a[r]`, and in that case we swap them.

For the remaining three blanks, (3), (4) and (5), there are two ways to figure out what to write.
One is to actually learn merge sort in full during the exam, or to already know it; for this route there is nothing more to explain.
The other is to observe the structure of the program and understand it at a basic level, or to simply "sense" the answer (it sounds abstract, but I think observing a program's structure and patterns is an important skill and ability).
* (3): The comment on (3) says `(3) the middle index m, which splits [l, r]  into [l, m] and [m + 1, r]`, so obviously the exact middle of [l, r] is `(l+r)/2`. Since the range length is guaranteed to be even, this value has the form x.5. Also, because the range must be split into [l, m] and [m+1, r], m has to be the smaller of the two candidate values, and `(l+r)/2` rounding down happens to satisfy exactly this condition.
    > If the values of `l` and `r` may be negative, use `l+(r-l)/2` instead, which guarantees that the result is the smaller value after halving.
* (4): First, take a look at the whole block of code:
    ```c=
    while(i <= m&& j <= r) {
        if (a[i] <= a[j])
            tmp[k++] = a[i++] ;  // a[i] is not larger than a[j]: put a[i] into tmp, then move i to the next element
        else
            tmp[k++] = /*(4)*/ ____ ;  // (4) a[j] is smaller: do the same as the line above, but with a[j] and j
    }
    while(i <= m)  tmp[k++] = a[i++];  // the right half is used up: copy what is left of the left half
    while(/*(5)*/ ____ )  tmp[k++] = a[j++];  // (5) the left half is used up: keep copying while the right half still has elements
    ```
    You can notice that (4) corresponds to `a[i++]` on line 3, and the comment on that line begins with `a[i]`; then look at the comment on line 5, which mentions `a[j]`, so fill in `a[j++]`.
    Alternatively, after noticing that (4) corresponds to `a[i++]` on line 3 and also to `a[i++]` on line 7, you can see `a[j++]` on line 8 and copy and paste it.
* (5): First, take a look at the whole block of code, which looks like this after (4) is completed:
    ```c=
    while(i <= m&& j <= r) {
        if (a[i] <= a[j])
            tmp[k++] = a[i++] ;  // a[i] is not larger than a[j]: put a[i] into tmp, then move i to the next element
        else
            tmp[k++] = a[j++] ;  // (4) a[j] is smaller: do the same as the line above, but with a[j] and j
    }
    while(i <= m)  tmp[k++] = a[i++];  // the right half is used up: copy what is left of the left half
    while(/*(5)*/ ____ )  tmp[k++] = a[j++];  // (5) the left half is used up: keep copying while the right half still has elements
    ```
    You can notice that (5) corresponds to `i <= m` on line 7, and that `i <= m` also appears on the first line, where its counterpart is `j <= r`; so copy and paste it.

And that completes this problem.
</details>

<details>
<summary>Notes</summary>

Some students produced correct output but did not follow the requirements of the problem, such as the special rule, for example by calling `qsort` directly and then returning, or by not checking for a swap and returning as soon as the range size is 2; their points will be revoked.

</details>

---

## pH. Scheherazade's English Challenge

> medium
> Writer: BIR

<details>
<summary>Statement</summary>

Read an integer $n$ ($0 \le n \le 1001$) and output its English representation, all lowercase, with a single space between words and a hyphen `-` between the tens and ones digits. The rules have five parts: 0–19 are looked up directly; 20–99 join the tens and ones words with `-`, omitting the hyphen when the ones digit is 0; 100–999 are `<hundreds> hundred`, adding ` and ` followed by the last two digits when they are not 0; 1000 and 1001 are `one thousand` and `one thousand and one`.

</details>

<details>
<summary>Approach</summary>

The statement provides two helper functions, `print_ones` and `print_tens`. Download them from the judge and **copy them into your own program** (above `main`) before using them. The main program handles four cases based on the range of $n$:

- $n < 20$: call `print_ones(n)`
- $20 \le n < 100$: call `print_tens(n / 10)`; if `n % 10 != 0`, print `-` then call `print_ones(n % 10)`
- $100 \le n < 1000$: call `print_ones(n / 100)` then print ` hundred`; let `r = n % 100`. If `r != 0`, print ` and `, then use `print_ones` if `r < 20`, otherwise `print_tens` + `print_ones`
- $n = 1000$: print `one thousand`
- $n = 1001$: print `one thousand and one`

Reference solution :

```c
#include <stdio.h>

/* Paste print_ones and print_tens (downloaded from the judge) here */

int main(void) {
    int n;
    scanf("%d", &n);

    if (n < 20) {
        print_ones(n);
    } else if (n < 100) {
        print_tens(n / 10);
        if (n % 10 != 0) {
            printf("-");
            print_ones(n % 10);
        }
    } else if (n < 1000) {
        print_ones(n / 100);
        printf(" hundred");
        int r = n % 100;
        if (r != 0) {
            printf(" and ");
            if (r < 20) {
                print_ones(r);
            } else {
                print_tens(r / 10);
                if (r % 10 != 0) {
                    printf("-");
                    print_ones(r % 10);
                }
            }
        }
    } else if (n == 1000) {
        printf("one thousand");
    } else if (n == 1001) {
        printf("one thousand and one");
    }

    printf("\n");
    return 0;
}
```

Note that `print_tens` takes the **tens digit** (2–9), not the full number 20–90; pass `n / 10`, not `n`.

</details>

<details>
<summary>Notes</summary>

Common bugs we expect to see:

- **Wrong argument to `print_tens`**: passing `n` instead of `n / 10`, so no `switch` case matches and nothing is printed
- **Spaces around `and`**: printing `and` without the surrounding spaces, or with two spaces. The statement requires **exactly one space** before and after `and`
- **Hyphen**: 20–99 need `-` between the tens and ones words, but **no hyphen** when the ones digit is 0. A common mistake is printing `twenty-`
- **Spelling**: simply misspelling the words
- **Missing 1000 and 1001**: only writing the `n < 1000` branch, leaving 1000 and 1001 with no output
- **Helper functions not copied**: assuming the judge links them automatically, leading to `undefined reference to print_ones`. The statement explicitly says to copy them into your own program

The difficulty here is not the logic but the **boundary conditions and formatting**: 0, 10–19, whole tens, whole hundreds, 1000, 1001, the spaces around `and`, and when to use a hyphen. Students should test 0, 13, 40, 101, 120, 999, 1000, and 1001 before submitting.

</details>
    
## pI. Daniel’s Crew and Corn Egg Pancakes

> hard
> Writer: 小叡叡

<details>
<summary>Statement</summary>

Given a circular array of length $n$, find the length of the longest odd-length palindrome centered at each position $i$. The first and last positions are adjacent. Each position may be used at most once within a palindrome, so its length cannot exceed $n$.

</details>

<details>
<summary>Approach</summary>

Read the $n$ numbers into an array. Then consider each position as the center and compare elements one step at a time on both sides, stopping when they differ.

There are two details to pay special attention to.

**1. The array is circular**

The reference implementation uses 0-indexed storage, so valid indices range from `0` to `n - 1`. For center `i` and distance `j`, the left and right indices are:

```c
int l = (i - j + n) % n;
int r = (i + j) % n;
```

On the right, use `% n` to wrap back to the beginning when the index exceeds `n - 1`. On the left, the index may be negative, so add `n` before taking the remainder.

**2. No position may be used twice**

Extending `j` steps on both sides gives a total length of `2 * j + 1`, so another pair can only be compared when `2 * j + 1 <= n`.

Only odd lengths are considered. Therefore, when $n$ is even, the answer is at most $n - 1$. For example, if all six numbers are equal, the answer is still 5, not 6.

Reference implementation:

```c
#include <stdio.h>

int main()
{
    int n;
    int a[2000];
    scanf("%d", &n);
    for (int i = 0; i < n; i++)
        scanf("%d", &a[i]);

    for (int i = 0; i < n; i++) {
        int len = 1;
        for (int j = 1; 2 * j + 1 <= n; j++) {
            int l = (i - j + n) % n;
            int r = (i + j) % n;
            if (a[l] != a[r])
                break;
            len += 2;
        }

        if (i > 0)
            printf(" ");
        printf("%d", len);
    }
    printf("\n");
}
```

</details>

<details>
<summary>Notes</summary>

All the operations used here are basic. Think carefully about how the indices move, get comfortable with the syntax, and keep your logic clear—you can nail this problem!

- **Negative remainders**: do not use `(i - j) % n` directly as an array index. In C, taking the remainder of a negative number may still produce a negative value, leading to an out-of-bounds access. Here, `j < n`, so adding `n` once is enough.

</details>
