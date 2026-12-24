# Programming Design — Final Programming Exam

### Problem: Scared Daniel

Author: 小叡叡  
Tags: 2D Arrays, Brute Force  
Estimated Difficulty: Easy to Medium

## Problem Statement

Daniel loves horror movies, but he always pays the price afterward. Every time he finishes one, he feels as if ghosts are watching him wherever he goes, and even the most ordinary things start to look like ghosts.

Tonight, Daniel has just finished another horror movie. What he sees in front of him can be represented as an $n \times m$ matrix $a$, and the face of the ghost from the movie can be represented as an $r \times c$ matrix $g$.

Let $t$ be Daniel’s scare level after the movie. The more scared he is, the less something has to look like the ghost for him to mistake it for one. When his scare level is $t$, Daniel sees a ghost in an $r \times c$ block of consecutive rows and consecutive columns of $a$ if at most $t$ cells of the block contain a different integer from the cell at the same position in the ghost’s face.

Two cells are considered different whenever their positions are different, even if they contain the same integer.

Daniel is too scared to look any longer, so he asks you to count the ghosts for him. Write a program to find $k$, the number of blocks in which Daniel sees a ghost.

Blocks at different positions are counted separately, even if they overlap. The ghost’s face cannot be rotated or flipped, and a block must lie entirely within the matrix $a$.

## Input Format

The first line contains five integers $n$, $m$, $r$, $c$, and $t$: the numbers of rows and columns of what Daniel sees, the numbers of rows and columns of the ghost’s face, and Daniel’s scare level.

The next $n$ lines each contain $m$ non-negative integers. The $j$-th integer on the $i$-th of these lines is $a_{i,j}$.

The next $r$ lines each contain $c$ non-negative integers. The $j$-th integer on the $i$-th of these lines is $g_{i,j}$.

Integers on the same line are separated by spaces.

```text
n m r c t
a_{1,1} a_{1,2} ... a_{1,m}
a_{2,1} a_{2,2} ... a_{2,m}
...
a_{n,1} a_{n,2} ... a_{n,m}
g_{1,1} g_{1,2} ... g_{1,c}
g_{2,1} g_{2,2} ... g_{2,c}
...
g_{r,1} g_{r,2} ... g_{r,c}
```

## Output Format

Print an integer $k$, the number of blocks in which Daniel sees a ghost.

```text
k
```

## Constraints

$1 \leq r \leq n \leq 100$

$1 \leq c \leq m \leq 100$

$0 \leq t \leq r \times c$

$0 \leq a_{i,j} \leq 10^9$ for all $1 \leq i \leq n$ and $1 \leq j \leq m$

$0 \leq g_{i,j} \leq 10^9$ for all $1 \leq i \leq r$ and $1 \leq j \leq c$

## Example 1

### Input

```text
4 5 2 2 1
1 0 1 0 0
0 1 0 1 0
1 0 1 1 1
0 0 0 1 0
1 0
0 1
```

### Output

```text
6
```

### Notes

Daniel sees a ghost in every block with at most $1$ mismatched cell, that is, a cell that does not match the ghost’s face. Every ghost is listed below by its top-left cell and its bottom-right cell, where $(i,j)$ is the cell in row $i$ and column $j$ of the matrix $a$.

```text
ghost 1: top-left (1,1), bottom-right (2,2), mismatched cells: 0
ghost 2: top-left (1,3), bottom-right (2,4), mismatched cells: 0
ghost 3: top-left (2,2), bottom-right (3,3), mismatched cells: 0
ghost 4: top-left (2,4), bottom-right (3,5), mismatched cells: 1
ghost 5: top-left (3,1), bottom-right (4,2), mismatched cells: 1
ghost 6: top-left (3,3), bottom-right (4,4), mismatched cells: 1
```

## Example 2

### Input

```text
3 3 2 2 0
7 7 7
7 7 7
7 7 7
7 7
7 7
```

### Output

```text
4
```

### Notes

Since $t=0$, a block must match the ghost’s face exactly. Overlapping blocks are counted separately.

```text
ghost 1: top-left (1,1), bottom-right (2,2), mismatched cells: 0
ghost 2: top-left (1,2), bottom-right (2,3), mismatched cells: 0
ghost 3: top-left (2,1), bottom-right (3,2), mismatched cells: 0
ghost 4: top-left (2,2), bottom-right (3,3), mismatched cells: 0
```

## Example 3

### Input

```text
3 3 3 3 2
5 0 5
0 1 0
2 2 2
5 0 5
0 9 0
3 2 3
```

### Output

```text
0
```

### Notes

The ghost’s face is as large as the matrix $a$, so the only block is the one from $(1,1)$ to $(3,3)$. It has $3$ mismatched cells, which is more than $t=2$, so Daniel does not see any ghosts.
