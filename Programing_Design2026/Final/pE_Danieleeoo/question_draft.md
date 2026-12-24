Alice: "001000001011001110010101000100000011000000001101001000000100001011"
Bob: "1000100010011001110001110!"

Daniel 聽了 Alice 與 Bob 使用自己發明的二進制語言溝通，覺得超級無敵酷的，所以他想請你做出一套能夠使用二進制溝通的方法。

給定一個由英文小寫組成的長度為 $n$ 的字串，這個字串裡面 $m$ 字元出現的次數大於 n\*2/3。
由於 Daniel 的英文很爛，當她不知道要說什麼的時候就會一直發出 "hmmmmm" 的思考聲音，導致他給的字串 $S$ 裡面字元 `m` 的出現次數 >= $n*2/3$。

給定一個只包含英文小寫字元的長度為 n 字串，這個字串裡面 a 出現的次數大於 n\*2/3，要撰寫一個 encode function 與一個 decode function，encoder 與 decoder 僅能使用 01 字串溝通。


這是一份合法但會得到 Wrong Answer 的撰寫範例
```c
char* encoder(char* s,int n)
{
    char c[n*8];
    for(int i=0;i<n*8;++i)
        c[i]=1;
    return c;
}

char* decode(char* s)
{
    char ans[n];
    for(int i=0;i<n;++i)
        ans[i]='m';
    return ans;
}
```

你可以使用以下 `main()` 來在本機做測試，但上傳的檔案不應該包含 `main()` 
```
int main()
{
    char snd[]="helloworld";
    printf("send: %c\n",snd);
    char rcv[]=decode(encode(snd,strlen(snd)));
    printf("receive: %c\n",rcv);
}
```

分成三個階段給分
第一個階段是傳輸長度<= n\*8 
第二個階段是傳輸長度<= n\*5 
第三階段是要傳輸長度<= n\*4
