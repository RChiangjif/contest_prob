# Programming Design — Final Programming Exam

### Problem: Danieleeoo

Author: 小叡叡  
Tags: Strings, Encoding  
Estimated Difficulty: Easy to Medium

## Problem Statement

Alice: 001000001011001110010101000100000011000000001101001000000100001011  
Bob: 1000100010011001110001110

Daniel heard Alice and Bob talking in a binary language they had invented themselves, and he thought it was the coolest thing ever. Now he wants you to build him a way to communicate in binary too.

Daniel wants to send a message $S$, a string of $n$ lowercase English letters. However, his English is terrible. Whenever he does not know what to say, he makes a long "hmmmmm" sound while he thinks. As a result, more than $\frac{2}{3}n$ of the characters in $S$ are the letter `m`.

Write two functions, `encode` and `decode`. The function `encode` turns $S$ into a binary string $T$ consisting only of the characters `'0'` and `'1'`, and `decode` turns $T$ back into $S$. You may design the encoding yourself. You do not need to implement `main()`.

Note: Please do not cheat by using global variables to pass information between the two functions. This will not work on the judge.

## Scoring

Let $|T|$ be the length of $T$. Your score is as follows.

| Problem | Limit | Score |
|:---:|:---:|:---:|
| F-1 | $\lvert T \rvert \leq 8n$ | 10 |
| F-2 | $\lvert T \rvert \leq 5n$ | 5 |
| F-3 | $\lvert T \rvert \leq 4n$ | 10 |

Each stage is a separate problem on the judge. Submit your program to every stage you want to pass.

## Constraints

$1 \leq n \leq 10^5$

$S$ is a string of length $n$ consisting only of lowercase English letters.

The character `'m'` appears more than $\frac{2}{3}n$ times in $S$.

## Input Format

Your program should not read any input. The judge calls your functions, which must be declared as follows.

```c
char* encode(char* s, int n);
char* decode(char* t, int n);
```

The function `encode` receives the string $S$ as a `char*` pointer, and its length $n$.

The function `decode` receives the string $T$ returned by `encode`, and $n$, the length of the original message $S$ (not the length of $T$).

## Output Format

Your program should not print anything.

The function `encode` must return a string $T$ consisting only of the characters `'0'` and `'1'` (not the numbers `0` and `1`).

The function `decode` must return a string $S'$ equal to $S$.

Both $T$ and $S'$ must be allocated with `malloc` and end with `'\0'`, as shown in the sample program. Do not return a local array!!!

The `'\0'` is not counted in the length of a string, but you must allocate one extra character for it.


The judge reads both $T$ and $S'$ up to the first `'\0'`.

Any information after the first `'\0'` in $T$ will be erased before $T$ is passed to `decode`.


## Sample Program

You can download two files from the judge under problem F-1.

`sample.c`: a program that follows the required format but gets Wrong Answer.

`main.c`: a `main()` function for testing your `encode` and `decode` on your own computer. Do not submit `main()` to the judge, or you will get Compiler Error.

## Easter Egg

If you figure out what Alice and Bob are saying at the beginning of this problem, tell a TA to claim a piece of candy! Answers after the exam ends do not count.
