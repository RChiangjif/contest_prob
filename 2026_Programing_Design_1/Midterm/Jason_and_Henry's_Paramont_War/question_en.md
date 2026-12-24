# Programming Design — First Midterm Programming Exam

### Problem: Jason and Henry’s Paramount War

Author: 小叡叡  
Tags: Implementation  
Estimated Difficulty: Easy

## Problem Statement

Jason and Henry used to be best friends, until they had to face each other in a student council election. Jason refused to back down, but ultimately lost to Henry by a narrow margin. However, Jason believes that he must have won in some parallel universe, so he collected their vote counts from $n$ parallel universes.

In the $i$-th parallel universe, Jason received $a_i$ votes, and Henry received $b_i$ votes.

Since you have joined the student council’s IT Department (where Jason is also the department head), Jason asks you to calculate the number of times $k$ that he defeated Henry across these $n$ parallel universes.

Jason defeats Henry if and only if $a_i > b_i$. A tie does not count as a victory.

## Input Format

The first line contains a positive integer $n$, representing the number of parallel universes Jason investigated.

The next $n$ lines each contain two non-negative integers $a_i$ and $b_i$, representing the numbers of votes received by Jason and Henry, respectively.

```text
n
a_1 b_1
a_2 b_2
...
a_n b_n
```

## Output Format

Print an integer $k$, representing the number of times Jason defeated Henry.

```text
k
```

## Constraints

$1 \leq n \leq 1000000$

$0 \leq a_i,b_i \leq 10^9$ for all $1 \leq i \leq n$

## Example 1

### Input

```text
5
10 8
7 12
20 20
100 90
3 5
```

### Output

```text
2
```

### Notes

The result in each parallel universe is listed below.

```text
i=1: 10 > 8    -> Jason wins
i=2: 7 < 12
i=3: 20 = 20
i=4: 100 > 90  -> Jason wins
i=5: 3 < 5
```

## Example 2

### Input

```text
3
0 0
0 1
1000000000 1000000000
```

### Output

```text
0
```

### Notes

The result in each parallel universe is listed below.

```text
i=1: 0 = 0
i=2: 0 < 1
i=3: 1000000000 = 1000000000
```
