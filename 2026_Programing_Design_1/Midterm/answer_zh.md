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

