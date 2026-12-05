# Investment algorithm
Algortithm designed to pick the best investment based on investment cost, expected profit and available budget.
## DataSet
### In the DataSet the values mean:

capacity => budget

weight => cost of a project or stock

value => expected profit
## Algorithm Description
### Dynamic programming solution to 0/1 knapsac.

With a fixed budget and a list of investments, looks at them one at a time. For every possible budget, from €0 up to the full amount, the algorithm keeps a note of the best profit that can be made using the investments seen so far. When a new investment comes up, it asks, for each budget: "Is it better to skip this one, or to buy it and add its profit to the best result I already had for the money that would be left?" It keeps the better answer. Because earlier results are stored and reused, no combination is ever checked twice, which avoids the explosion of 2ⁿ subsets. After the last investment, the note for the full budget is the best possible profit, and tracing back through the notes shows which investments were bought.

### Steps
 
1. Read the capacity `W` and the `n` items (cost and expected profit each).
2. Create a table `best` with `n + 1` rows and `W + 1` columns. Row 0 is all zeros (no items, no profit).
3. For each item `i = 1..n` (cost `c`, profit `v`) and each budget `w = 0..W`:
   - skipping the item: `best[i][w] = best[i-1][w]`
   - if `c <= w`, buying it is also possible: compare with `best[i-1][w-c] + v` and keep the larger value.
4. The maximum total profit is `best[n][W]`.
5. Trace back: starting at `i = n`, `w = W`, if `best[i][w] != best[i-1][w]` then item `i` was bought; add it to the solution and reduce `w` by its cost. Move to `i - 1` and repeat.
6. Return the chosen item ids and the total profit.
 
```text
function knapsack_dp(capacity, items):
    n = length(items)
    best = table (n+1) x (capacity+1), filled with 0
 
    for i = 1 to n:
        c = items[i-1].weight
        v = items[i-1].value
        for w = 0 to capacity:
            best[i][w] = best[i-1][w]                       # skip item i
            if c <= w:
                best[i][w] = max(best[i][w],
                                 best[i-1][w - c] + v)      # take item i
 
    chosen = []
    w = capacity
    for i = n down to 1:
        if best[i][w] != best[i-1][w]:                      # item i was taken
            chosen.append(items[i-1].id)
            w = w - items[i-1].weight
 
    return reverse(chosen), best[n][capacity]
```
### Input and output
 
**Input:** one instance in JSON format, with the budget as `capacity` and one entry per investment with an `id`, a `weight` (cost of the investment, in whole euros) and a `value` (expected profit, in whole euros):
 
```json
{
  "name": "stock-pick-01",
  "capacity": 200,
  "items": [
    {"id": 0, "weight": 30, "value": 40},
    {"id": 1, "weight": 100, "value": 170},
    {"id": 2, "weight": 75, "value": 100},
    {"id": 3, "weight": 80, "value": 110}
  ]
}
```
 
**Output:** the list of chosen item ids and the total expected profit, for example `[1, 3]` with total profit `280`. The total cost of the chosen items never exceeds the capacity (here 100 + 80 = 180 <= 200).
 
### Expected strengths and weaknesses
 
**Strengths**
 
- **Guarantees the optimum.** Unlike greedy or genetic methods, the result is provably the best selection. Every small instance can be checked against brute force.
- **Predictable running time.** It takes about `n × W` steps whatever the data looks like (correlated or not), unlike branch and bound, whose speed depends heavily on the structure of the instance.
- **Fast compared with brute force.** Checking all subsets takes 2ⁿ steps; the table needs only `n × W`.
 
**Weaknesses**
 
- **Pseudo-polynomial.** The time depends on the numeric value of the budget `W`, not only on the number of items. If costs were in cents instead of euros, `W` would be 100 times larger and the table far too big.
- **Memory.** Recovering the chosen items requires the whole table.
- **Whole numbers only.** It needs integer costs, which is fine for euro-sized lots.
 
**Expected behaviour on medium data**
 
| Instance | Items `n` | Capacity `W` | Table cells (n × W) |
|---|---|---|---|
| `medium-01` | 100 | 27,745 | about 2.8 million |
| `medium-02` | 300 | 50,246 | about 15 million |
| `medium-03` | 1000 | 212,118 | about 212 million |
 
I expect the first two to run quickly and `medium-03` to be clearly the slowest and most memory-hungry (around 212 MB for a boolean "taken" table), but still feasible. Running times will be measured in the experiments and compared with the greedy baseline, which I expect to be much faster but to leave some profit on the table.
 
### Why this algorithm fits my scenario
 
Both scenarios are investment decisions that are made rarely: the student club chooses once a year, and the factory sets its capital budget once a year. In both cases there is no need for an answer in milliseconds, so waiting a few seconds for a **guaranteed optimal** selection is a good trade. A heuristic could leave profit on the table with no warning, and for the factory, where a wrong choice can lock up capital for years, that risk matters. Costs are naturally whole euros and budgets are moderate (a few thousand to a few hundred thousand), which is exactly the range where dynamic programming works well.