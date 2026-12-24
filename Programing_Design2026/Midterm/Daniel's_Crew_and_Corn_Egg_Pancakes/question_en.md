# Programming Design — First Midterm Programming Exam

### Problem: Daniel’s Crew and Corn Egg Pancakes

Author: 小叡叡  
Tags: Circular Arrays, Palindromes  
Estimated Difficulty: Medium to Hard

## Problem Statement

Daniel is a second-year Computer Science student at National Cheng Kung University. He and his roommates love late-night snacks, and one of his roommates always orders corn egg pancakes.

After trying corn egg pancakes from every shop near the university, this roommate discovered the Popcorn Law:

A corn egg pancake is cut into $n$ pieces. The $i$-th piece contains $a_i$ kernels of corn. Its tastiness, $s_i$, is defined as the length of the longest odd-length palindrome centered at position $i$.

A sequence is a palindrome if it reads the same forward and backward. For example, $(3)$, $(2,2)$, $(1,2,2,1)$, and $(1,2,3,2,1)$ are all palindromes.

According to Daniel’s roommate, the Popcorn Law only applies to circular pancakes. Therefore, the array $a$ is circular: $a_1$ and $a_n$ are adjacent.

To find a palindrome centered at position $i$, extend equally far in both directions around the circle. The pieces must be consecutive, and each piece may appear at most once in a single palindrome. Thus, the palindrome’s length cannot exceed $n$.

For example, consider the circular array $(5,2,2,5,3)$. The longest odd-length palindrome centered at position $5$ is $(2,5,3,5,2)$, which visits positions $3,4,5,1,2$ in order. Therefore, $s_5=5$.

Daniel will only let you join his late-night snack crew if you help calculate the tastiness of every piece. Write a program to find $s_1,s_2,\ldots,s_n$.

Only odd-length palindromes are considered in this problem.

## Input Format

The first line contains a positive integer $n$, the number of pieces.

The second line contains $n$ non-negative integers $a_1,a_2,\ldots,a_n$, where $a_i$ is the number of corn kernels on the $i$-th piece. The integers are separated by spaces.

The pieces are arranged in a circle, so the first and last pieces are adjacent.

```text
n
a_1 a_2 ... a_n
```

## Output Format

Print one line containing $n$ space-separated integers $s_1,s_2,\ldots,s_n$.

Here, $s_i$ is the length of the longest odd-length palindrome centered at position $i$. Each piece may appear at most once in that palindrome, so $s_i$ cannot exceed $n$.

```text
s_1 s_2 ... s_n
```

## Constraints

$1 \leq n \leq 2000$

$0 \leq a_i \leq 10^9$ for all $1 \leq i \leq n$

## Example 1

### Input

```text
5
2 3 3 2 1
```

### Output

```text
1 1 1 1 5
```

### Notes

The longest odd-length palindrome centered at each position is listed below.

```text
i=1: {2}
i=2: {3}
i=3: {3}
i=4: {2}
i=5: {3, 2, 1, 2, 3}
```

## Example 2

### Input

```text
6
7 7 7 7 7 7
```

### Output

```text
5 5 5 5 5 5
```

### Notes

The longest odd-length palindrome centered at each position is listed below.

```text
i=1: {7, 7, 7, 7, 7}
i=2: {7, 7, 7, 7, 7}
i=3: {7, 7, 7, 7, 7}
i=4: {7, 7, 7, 7, 7}
i=5: {7, 7, 7, 7, 7}
i=6: {7, 7, 7, 7, 7}
```

## Example 3

### Input

```text
7
1 2 1 3 1 2 1
```

### Output

```text
1 3 1 7 1 3 1
```

### Notes

The longest odd-length palindrome centered at each position is listed below.

```text
i=1: {1}
i=2: {1, 2, 1}
i=3: {1}
i=4: {1, 2, 1, 3, 1, 2, 1}
i=5: {1}
i=6: {1, 2, 1}
i=7: {1}
```
