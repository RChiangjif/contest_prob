# PD FINAL 題解


## 中文版

> 每題都分成三塊：**題目敘述**（簡要的題目要求）、**作法**（需要的知識與技巧）、**補充**（可能是期中常見 BUG 回顧或助教出題想法等等）
> 建議先自己想過再打開作法的折疊區塊，並配合 Final 題本服用。

## pA. NAH, I'D WIN

> easy
> 出題者：高睿

<details>
<summary>題目敘述</summary>

給定兩個整數 A、B，判斷 A+B 是否為 0，並輸出對應字串

</details>

<details>
<summary>作法</summary>

讀進來相加並用 if else 即可

</details>

<details>
<summary>補充</summary>

這題是希望讓大家在考場讀到題目會心一笑後順利拿到 10 分的簽到題（咒術迴戰梗）

</details>

## pB. Mortis's Pick
> easy
> 出題者：許育瑋

<details>
<summary>題目敘述</summary>

給三個整數 $d, v, h$，pick 的飛行時間是 $t = \sqrt{h / 5}$（保證是 1 ～ 16 的整數），判斷 $v \times t \ge d$ 是否成立，成立輸出 `Yes`，否則輸出 `No`。

</details>

<details>
<summary>作法</summary>

先算出 $t$，再用 if else 比較 $v \times t$ 和 $d$。算 $t$ 有幾種方式：

**用迴圈從 $t = 1$ 開始往上試，直到 $5 \times t \times t = h$**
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
**兩邊平方，完全不算根號**：
$v \times t \ge d \iff v^2 \times (h / 5) \ge d^2$。最大是 $1000^2 \times 256 \approx 2.6 \times 10^8$，`int` 放得下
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
<summary>補充</summary>

- 現場看到有人使用 `^` 嘗試表達 $a^n$ ，但 `^` 在 C 語言中代表 `xor` 這個位元運算操作，不是次方
- `sqrt`、`pow` 不在課程範圍，不會也能寫出這題。現場也看到有人使用 `sqrt` ，如果正確使用的話，能通過這題的所有測資。此外，在題目的範圍限制下，也不會有浮點數誤差(若有浮點數誤差，可能需要在比較兩值是否相同時，改成檢查 $|a - b| < ε$)。要使用 `sqrt` 需要 `#include <math.h>` ，參考實作如下:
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
  關於浮點數，可參考
  - IEEE 754
  - [Float Exposed](https://float.exposed/0x3f800000) (可發現題目範圍給定的值都可以完整用浮點數表示，因此沒有誤差)

</details>

---

## pC. Kurumi Quits FX
> easy
> 出題者：許育瑋

<details>
<summary>題目敘述</summary>

給 $n$ 天的收盤價 $a_1, \ldots, a_n$，對每個 $i = k, k+1, \ldots, n$，輸出第 $i-k+1$ 天到第 $i$ 天這 $k$ 個數的平均（無條件捨去）。

</details>

<details>
<summary>作法</summary>

先把 $n$ 個數讀進陣列，再對每個 $i$（從 $k$ 到 $n$）用一個迴圈把 $a_{i-k+1}$ 到 $a_i$ 加起來，除以 $k$ 輸出。

- 價格都是正整數，C 的整數除法 `sum / k` 本來就是無條件捨去，不需要用浮點數
- 每一天都重新加 $k$ 個數，最多加 $1000 \times 1000 = 10^6$ 次。電腦 1 秒大約能做 $10^8$ 次這種簡單運算，所以這個寫法在這題的限制下完全來得及
- 總和最大 $1000 \times 10^4 = 10^7$，`int` 放得下

程式碼中 `a[0]` 存第 1 天，所以第 $i+1$ 天的平均是 `a[i-k+1]` 到 `a[i]` 的總和除以 $k$：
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

進階：如果 $n$、$k$ 都到 $2 \times 10^5$，上面的寫法最多要加約 $10^{10}$ 次，就來不及了。觀察相鄰兩天的視窗只差頭尾各一天，所以不用每天重加：總和加上新的一天、減掉離開視窗的那一天（滑動視窗），每天只要做兩次加減。下面的寫法連陣列都只開 $k$ 格，用 `i % k` 重複使用：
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
<summary>補充</summary>

常見 BUG（都是現場看到的）：

- **範圍差一**：程式用 0-indexed 存（`a[0]` 是第 1 天），最後一個視窗是 `a[n-k]` 到 `a[n-1]`，總共要輸出 $n-k+1$ 行
  - `for (int i = k; i < n; i++)` 加總 `a[i-k]` 到 `a[i-1]`：每個視窗都對，但少了最後一個，只輸出 $n-k$ 行
  - 加總 `a[i-m+1]`（$m$ 從 $k-1$ 到 $0$）：視窗整個往後偏了兩格，最後還會讀到 `a[n]`，超出陣列
  - 寫完先拿範例 1 跑，數一下輸出是不是 6 行、第一行是不是 101，這類錯誤馬上就會發現
- **輸入順序**：題目是先 $n$ 再 $k$，寫成 `scanf("%d%d", &k, &n)` 兩個就對調了
- **迴圈條件寫反**：`for (int i = 0; i > n; i++)` 一開始 `0 > n` 就不成立，迴圈一次都不會跑，陣列根本沒讀到資料
- **陣列太小**
  - `int a[8];`：剛好是範例 1 的 $n$，範例會過，但正式測資 $n$ 最大是 1000。陣列大小要看「限制」寫的上限，不是看範例
  - `int a[] = {0};`：中括號裡不寫大小時，大小由後面大括號裡有幾個值決定。`{0}` 只有一個值，所以 `a` 只有 **1 格**（`sizeof(a)` 是 4 bytes），不是「很大、全部是 0」的陣列，
    寫到 `a[1]`、`a[2]`… 就已經超出陣列
  - 超出陣列會蓋到旁邊的變數（例如 `n`、`k`、`sum`），可能答案錯，也可能直接 Runtime Error。正確寫法：照題目上限開 `int a[1000];`，想要全部是 0 就寫 `int a[1000] = {0};`（沒寫到的格子都會補 0）

</details>

    
    
## pD. Jason and Henry's Paramount War

> easy
> 出題者：小叡叡

<details>
<summary>題目敘述</summary>

給定 $n$ 個 $a_i, b_i$，計算有幾個滿足 $a_i > b_i$。

</details>

<details>
<summary>作法</summary>

用一個變數 `k` 記錄 Jason 獲勝的次數，一開始設為 0。

接著用迴圈讀入 $n$ 組得票數。每讀到一組，就用 if 判斷 `a > b`，若成立把 `k` 加一。所有資料讀完後，輸出 `k` 即可。

參考程式：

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
<summary>補充</summary>

故事若有相似純屬巧合

</details>

    
    
    
    
## pE. The Bar Owner's Ledger

> easy
> 出題者：potato

<details>
<summary>題目敘述</summary>

輸入有多行，每行給定當天的來客人數 `n` 與總消費金額 `m`，讀到 EOF 為止。每位客人的成本固定為 200 元，請算出每天的利潤 `m - n * 200`，依照正負輸出當天結果，最後輸出總利潤。

</details>

<details>
<summary>作法</summary>

用 `while (scanf("%d %d", &n, &m) != EOF)` 讀取每一天的資料，直到檔案結尾。

每讀入一天，就計算當天的利潤，並依照正負號輸出：

- 大於 0：輸出 `Profit`
- 小於 0：輸出 `Loss`，**注意虧損金額要轉成正數再輸出**
- 等於 0：輸出 `Break even`

同時把每天的利潤累加到總和，迴圈結束後再輸出 `Total`。

官解參考：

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
<summary>補充</summary>

### 1. 總和變數的初始化位置

賽中發現有些同學把 `sum = 0` 寫在 `while` 迴圈裡面，導致每讀一天就把總和清空一次。請注意變數的作用範圍與初始化時機：需要跨迴圈累加的變數，應該在迴圈**外面**宣告並初始化。

### 2. 使用 getchar 處理 EOF

賽後發現少數同學用 `getchar` 自行解析輸入。由於第 40 筆測資的檔案結尾**沒有換行**，如果只在讀到空白或換行時才把數字存起來，最後一個數字就會被漏掉，導致 WA。

正確的做法是把 EOF 也視為「一個數字的結束」。以下提供 getchar 的寫法供參考：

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
        } else if (has) {          /* 空白、換行、EOF 都會結束一個數字 */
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

這裡用 `do-while`，讓讀到 EOF 的那一次也會執行迴圈本體，最後一個數字才會被存進去。另外，`c` 必須宣告成 `int` 而不是 `char`，否則可能無法正確判斷 EOF。

### 3. 關於第 40 筆測資

經內部討論，我們認為這個考點對程設一來說太過刁鑽，未來不會再出現類似的測資。**因為這筆測資而 WA 的同學，我們已經將該筆分數補上。**


</details>
    


## pF. POSITION RELATIVE TO A CIRCUMCIRCLE

> medium
> 出題者：potato

<details>
<summary>題目敘述</summary>

給定平面上三個不共線的點 $A, B, C$ 與一個查詢點 $P$，判斷 $P$ 相對於 $\triangle ABC$ 外接圓的位置。

</details>

<details>
<summary>作法</summary>

根據hint的指示將公式輸入即可，注意到題目的範圍$x_{max} - x_{min} \le 10^4$，考慮行列式最大值會到$10^{12}\gt10^9$，因此需要以long long儲存行列式的中間產物避免溢位。

官解參考:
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
<summary>補充</summary>

1. 有少數同學把重心誤當成外心，也有同學用中垂線交點求外心。題目已經在 Hint 中給出完整的判定方法，建議先完整讀過題目，再選擇實作成本最低的做法，可以省下不少時間。
2. 測資特意卡掉了浮點數的做法，希望大家體會浮點數在精度上的先天限制，並養成習慣：先根據題目給的範圍估算計算過程中的數值大小，判斷會不會出錯。
3. 有勇者直接展開四階行列式並成功 AC。依題目範圍，未平移時平方項可達 $10^{20}$，這種做法理論上會溢位，是測資沒有涵蓋到這個情況才讓它通過。我們不會收回分數，但希望大家下次能先算好範圍，確認不會溢位再送出。
    

</details>
    
## pG. MERGE SORT

> medium
> 出題者：高睿

<details>
<summary>題目敘述</summary>

給定兩個 function `msort` 與 `merge` 進行填空來完成符合 special rule 的 merge sort
special rule 如下：
![截圖 2026-11-14 晚上10.08.15](https://hackmd.io/_uploads/rklPok8AGe.png)
簡單來講就是 msort 中，要確保若該區間大小為 2，則不要繼續遞迴，而是直接判斷區間中這兩個值的大小關係，並在左值較大時做交換。

</details>

<details>
<summary>作法</summary>

merge sort 其實和上課時講過的二分搜的概念很像，都是不斷的切半。
(1) 和 (2) 在閱讀 rule 後就可以得出該寫什麼了。
* (1)：判斷什麼時候 `a[l..r] contains exactly 2 elements` -> `when r-l == 1`。
* (2)：`swaps them if they are wrong order` 題本的各種地方都可以看出正確的排序是升序（例如 Sample output），所以 wrong order 就是 a[l] > a[r] 時，讓它們做交換。

剩下的三個空格 (3), (4), (5) 有兩個方向可以得知怎麼做。
一個是真的在考場學會完整的 merge sort 或者原本就知道，這條路線就是閱讀不過多闡述。
另一個則是透過對程式結構的觀察與簡單的理解，或者通靈（聽起來很抽象，但我覺得觀察程式的結構與規律是重要技巧與能力）。
* (3) 的註解寫 `(3) the middle index m, which splits [l, r]  into [l, m] and [m + 1, r]`，那顯然 [l, r] 的正中間是 `(l+r)/2`，在區間保證長度為偶數的條件下是 x.5 的形式，又剛好因為要分成 [l, m] 與 [m+1, r]，所以 m 應該是較小值，於是 (l+r)/2 剛好向下取整滿足了這個條件。
    > 如果 l,r 的數值可能為負數，則使用 l+(r-l)/2 才能保證結果為取半後較小值。
* (4)：先看一下整個區域的程式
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
    發現 (4) 對應到的是第 3 行的 `a[i++]`，且該行註解第一個直接寫到 a[i]，那直接看第 5 行的註解，看到 `a[j]`，於是填入 `a[j++]`。
    也可以在發現 (4) 對應到第 3 行的 `a[i++]` 且對應到第 7 行的 `a[i++]` 後，看到第 8 行的 `a[j++]` 並複製貼上。
* (5)：先看一下整個區域的程式，在完成 (4) 後長這樣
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
    發現 (5) 對應到的是第 7 行的 `i <= m`，而 `i <= m` 在第 1 行也有出現，且對應的是 `j <= r`，於是複製貼上

然後就完成這題了。
</details>

<details>
<summary>補充</summary>

有些同學的輸出雖然是對的，卻沒有按照題目的要求如 special rule，例如直接呼叫 qsort 並 return，或者沒有在區間大小為 2 時就檢查是否交換並且 return，分數會被收回。
    
</details>

## pH. Scheherazade's English Challenge

> medium
> 出題者：BIR

<details>
<summary>題目敘述</summary>

讀入一個整數 $n$（$0 \le n \le 1001$），輸出它的英文唸法，全小寫，單字間以一個空白分隔，十位與個位間用連字號 `-`。規則分四段：0–19 直接查表；20–99 十位與個位用 `-` 連接，個位為 0 時不加；100–999 為 `<百位> hundred`，後兩位不為 0 時加上 ` and ` 與後兩位唸法；1000 與 1001 分別是 `one thousand` 與 `one thousand and one`。

</details>

<details>
<summary>作法</summary>

題本提供了兩個輔助函式 `print_ones` 與 `print_tens`，需從 judge 下載後**複製到自己的程式**（放在 `main` 之前）才能使用。主程式依 $n$ 的範圍分五種情況：

- $n < 20$：呼叫 `print_ones(n)`
- $20 \le n < 100$：呼叫 `print_tens(n / 10)`；若 `n % 10 != 0`，先印 `-` 再呼叫 `print_ones(n % 10)`
- $100 \le n < 1000$：先 `print_ones(n / 100)` 再印 ` hundred`；令 `r = n % 100`，若 `r != 0` 則印 ` and `，再依 `r` 是否小於 20 決定用 `print_ones` 或 `print_tens` + `print_ones`
- $n = 1000$：直接印 `one thousand`
- $n = 1001$：直接印 `one thousand and one`

範例程式：

```c
#include <stdio.h>

/* print_ones 與 print_tens 從 judge 下載後貼在這裡 */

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

注意 `print_tens` 的參數是**十位數字**（2–9），不是 20–90；呼叫時要傳 `n / 10`，不是 `n`。

</details>

<details>
<summary>補充</summary>

常見 BUG（預期會看到的）：

- **`print_tens` 參數傳錯**：傳 `n` 而不是 `n / 10`，導致 `switch` 沒有對應 case，什麼都沒印出來
- **`and` 前後空白**：只印 `and` 沒印前後空白，或印了兩個空白。題目要求 `and` 前後**各一個空白**
- **連字號**：20–99 的十位與個位之間要用 `-`，但個位為 0 時**不能**加。常見錯誤是 `twenty-` 多了一個連字號
- **拼字**：就拼錯字
- **1000 與 1001 漏處理**：只寫到 `n < 1000` 的分支，`1000` 與 `1001` 沒有對應輸出
- **輔助函式沒複製**：以為 judge 會自動連結，結果編譯錯誤 `undefined reference to print_ones`。題本已明確要求「請複製到自己的程式」

這題的難點不在邏輯，而在**邊界條件與格式**：0、10–19、整十、整百、1000、1001、`and` 的空白、連字號的有無。建議寫完後拿 0、13、40、101、120、999、1000、1001 這幾組測資自己跑一次。
</details>
    
## pI. Daniel’s Crew and Corn Egg Pancakes

> hard
> 出題者：小叡叡

<details>
<summary>題目敘述</summary>

給一個長度為 $n$ 的環狀陣列，對每個位置 $i$，求以 $a_i$ 為中心的最長長度迴文。陣列頭尾相接，同一個迴文中，每個位置最多只能使用一次，因此長度不能超過 $n$。

</details>

<details>
<summary>作法</summary>

先把 $n$ 個數讀進陣列，再依序把每個位置當作中心，從中心向左右兩邊一格一格比較，直到不同。

這題有兩個地方需要特別注意。

**1. 陣列是環狀的**

範例程式使用 0-indexed，合法索引是 `0` 到 `n - 1`。以位置 `i` 為中心、向外走 `j` 格時，左右兩邊的索引分別為：

```c
int l = (i - j + n) % n;
int r = (i + j) % n;
```

右邊超過 `n - 1` 時，用 `% n` 回到開頭；左邊可能小於 0，所以先加上 `n` 再取餘數。

**2. 同一個位置不能使用兩次**

向左右各走 `j` 格後，總長度為 `2 * j + 1`，所以只能在 `2 * j + 1 <= n` 時繼續比較。

題目只要求奇數長度，因此當 $n$ 為偶數時，答案最多是 $n - 1$。例如六個數全部相同，答案仍然是 5，而不是 6。

參考程式：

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
<summary>補充</summary>

用到的操作都很基本，只要好好思考 index 的移動、熟悉語法、邏輯在線，就能穩穩拿下！

- **負數取餘數**：不要直接用 `(i - j) % n` 當索引。在 C 中，負數取餘數可能仍為負數，會存取到陣列外。這裡 `j < n`，所以先加一次 `n` 就足夠。

</details>


---

