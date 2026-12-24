# Programming Design — Final Programming Exam

### Problem: Hardworking Daniel

Author: 小叡叡  
Tags: Greedy, Strings  
Estimated Difficulty: Easy to Medium

## Problem Statement

After staying up all night to study, Daniel scored a spectacular 0 on his Data Structures programming exam. He has therefore made up his mind to start studying seriously, and the first step is to fix his terrible sleep schedule.

Daniel’s schedule can be represented as an array $a$ of length $n$ consisting of $0$s and $1$s, where $0$ means that Daniel is asleep and $1$ means that he is awake.

Daniel will perform $k$ operations. In each operation, he chooses two positions $l$ and $r$ ($1 \leq l \leq r \leq n$) and reverses the order of the elements from position $l$ to position $r$. This produces a new schedule $a'$, where $a'_l=a_r, a'_{l+1}=a_{r-1}, \ldots, a'_r=a_l$. Elements outside this range do not move. If $l=r$, the schedule stays the same.

For example, reversing positions $2$ to $5$ of `000111` gives `011001`.

A segment is a maximal run of consecutive $0$s or consecutive $1$s. For example, `0011100` can be divided into `00, 111, 00`, so it has $3$ segments.

Write a program to find $m$, the minimum possible number of segments in Daniel’s schedule after the operations.

Daniel must perform exactly $k$ operations.

## Input Format

The first line contains two integers $n$ and $k$, the length of the schedule and the number of operations.

The second line contains a string $S$ of length $n$ consisting of `0` and `1`, where the $i$-th character is $a_i$. There are no spaces between the characters.

```text
n k
S
```

## Output Format

Print an integer $m$, the minimum possible number of segments after exactly $k$ operations.

```text
m
```

## Constraints

$1 \leq n < 10^3$

$0 \leq k \leq 10^2$

$S$ is a string of length $n$ consisting only of `0` and `1`.

## Example 1

### Input

```text
8 1
01010101
```

### Output

```text
6
```

### Notes

One optimal sequence of operations is listed below.

```text
start:         01010101
reverse 2..3:  00110101  -> 00, 11, 0, 1, 0, 1 (6 segments)
```

## Example 2

### Input

```text
6 2
010100
```

### Output

```text
2
```

### Notes

One optimal sequence of operations is listed below.

```text
start:         010100
reverse 2..6:  000101
reverse 4..5:  000011  -> 0000, 11 (2 segments)
```

## Example 3

### Input

```text
7 0
0011100
```

### Output

```text
3
```

### Notes

Since $k=0$, the schedule does not change.

```text
start:         0011100  -> 00, 111, 00 (3 segments)
```
