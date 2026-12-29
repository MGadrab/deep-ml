<p align="center"><sub><strong>PYTHON &nbsp; · &nbsp; NUMPY &nbsp; · &nbsp; LINEAR ALGEBRA</strong></sub></p>

<h1 align="center">Deep-ML practice</h1>

<p align="center">
  <a href="https://github.com/MGadrab/deep-ml/blob/main/README.md">Progress log</a> &nbsp; · &nbsp;
  <a href="https://github.com/MGadrab/deep-ml/tree/main/problems">All solutions</a> &nbsp; · &nbsp;
  <a href="https://www.deep-ml.com/">Deep-ML</a>
</p>

I solve [Deep-ML](https://www.deep-ml.com/) exercises in Python. This example connects three of my NumPy solutions to a data quality check.

## Same shape, different customer totals

In this example, two customers place orders over three months. The first buys **1, 2 and 3** items. The second buys **4, 5 and 6**. To compare orders by month, I need a table with three rows for the months and one column per customer.

![The original rows are 1, 2, 3 and 4, 5, 6. Transposing preserves each row as a column. Reshaping in row order gives columns 1, 3, 5 and 2, 4, 6.](./matrix.png)

Both operations produce a 3 × 2 table. Both preserve the grand total of **21 items**. Only one keeps each order with the right customer.

| Check | Customer A | Customer B | Total |
| --- | ---: | ---: | ---: |
| Original purchases | 6 | 15 | 21 |
| After transpose | **6** | **15** | 21 |
| After reshape | 9 | 12 | 21 |

> [!TIP]
> **Check totals by customer.** After reshaping, A’s total is three too high and B’s is three too low. Those errors cancel out in the grand total.

## How the solutions fit together

| Python solution | Role in this example |
| --- | --- |
| [Matrix–vector product](https://github.com/MGadrab/deep-ml/blob/main/problems/0001-matrix-vector-dot-product/solution.py) | Multiply the original matrix by a vector of three ones to get the reference totals, 6 and 15. |
| [Transpose](https://github.com/MGadrab/deep-ml/blob/main/problems/0002-transpose-of-a-matrix/solution.py) | Turn each customer’s row into a column so the months line up. |
| [Reshape](https://github.com/MGadrab/deep-ml/blob/main/problems/0003-reshape-matrix/solution.py) | Fill the new table in row order. This preserves the sequence of values but changes the customer groups. |

<details>
<summary><strong>View the Deep-ML coverage chart</strong></summary>

![Coverage of solved exercises by topic and difficulty](../coverage.svg)

[See the full list of problems and solution dates](https://github.com/MGadrab/deep-ml/blob/main/README.md)

</details>
