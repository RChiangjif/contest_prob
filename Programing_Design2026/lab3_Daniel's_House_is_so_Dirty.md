# Programming Design — Lab 3

### Problem: Daniel’s House Is So Dirty

Author: 小叡叡  
Tags: Greedy, 2D Arrays  
Estimated Difficulty: Easy to Medium

## Problem Statement

Daniel’s house often has garbage scattered all over the place. Today, Daniel has decided to do a big cleanup.

Daniel’s house can be represented as an $r \times c$ two-dimensional array. Initially, each cell is either empty or contains a piece of garbage of height $1$ or $2$. Daniel can stack any two pieces of garbage of heights $a$ and $b$ to form a new piece of garbage of height $a+b$.

However, the garbage truck comes in the morning, and there is no way Daniel can get out of bed in time to take out the garbage. Instead, he decides to stack the garbage and disguise it as Christmas trees. Daniel wants a Christmas tree of every height, so he starts with a tree of height $1$, and then makes trees of heights $2, 3, 4, 5, \ldots$ in order.

Write a program to find $k$, the height of the tallest Christmas tree Daniel can make.

Daniel must finish the tree of height $h$ before he starts making the tree of height $h+1$. Each piece of garbage can be used in only one tree.

## Input Format

The first line contains two positive integers $r$ and $c$, the numbers of rows and columns of the array.

The next $r$ lines each contain $c$ integers separated by spaces. The $j$-th integer on the $i$-th of these lines, $a_{i,j}$, describes the cell in row $i$ and column $j$:

$a_{i,j}=0$ means that the cell is empty.

$a_{i,j}=1$ means that the cell contains a piece of garbage of height $1$.

$a_{i,j}=2$ means that the cell contains a piece of garbage of height $2$.

```text
r c
a_{1,1} a_{1,2} ... a_{1,c}
a_{2,1} a_{2,2} ... a_{2,c}
...
a_{r,1} a_{r,2} ... a_{r,c}
```

## Output Format

Print an integer $k$, the height of the tallest Christmas tree Daniel can make. If he cannot even make a tree of height $1$, print $0$.

```text
k
```

## Constraints

$r,c \geq 1$ and $1 \leq r \times c < 10^5$

$a_{i,j} \in \{0,1,2\}$ for all $1 \leq i \leq r$ and $1 \leq j \leq c$

## Example 1

### Input

```text
2 4
1 2 0 2
2 1 2 2
```

### Output

```text
4
```

### Notes

The garbage used for each Christmas tree is listed below. One piece of garbage of height $2$ is left over.

```text
height 1: 1
height 2: 2
height 3: 1 + 2
height 4: 2 + 2
```

## Example 2

### Input

```text
2 3
1 2 2
2 2 0
```

### Output

```text
2
```

### Notes

The garbage used for each Christmas tree is listed below. There is not enough garbage of height $1$ to make the third tree.

```text
height 1: 1
height 2: 2
```

## Example 3

### Input

```text
1 3
2 0 2
```

### Output

```text
0
```

### Notes

There is no garbage of height $1$, so Daniel cannot make a tree of height $1$.
