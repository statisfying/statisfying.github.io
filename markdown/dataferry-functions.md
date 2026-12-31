# DataFerry GL functions: DF.GL, DF.BUDGET, DF.PERIOD, DF.ACCOUNTS and DF.INFO

Web page: https://statisfying.com/dataferry/functions/

## DataFerry GL functions

DataFerry GL reference

Checked against the product on 31 December 2026. DataFerry GL is in testing and not yet released, so details may change.

### The short version

DataFerry GL is an add-in that works with Microsoft Excel, for Oracle® NetSuite OneWorld accounts. It adds five functions that return ledger figures, budgets, periods, accounts and connection details into cells.

**Debits are positive and credits are negative**, for every account type, so revenue comes back as a negative number. **Nothing refreshes on a timer:** a figure changes when you refresh, enter a formula or change a cell it depends on.

### The five functions

| Function | What it returns |
| --- | --- |
| [DF.GL](https://statisfying.com/dataferry/functions/#df-gl) | A general ledger amount for an account or group of accounts |
| [DF.BUDGET](https://statisfying.com/dataferry/functions/#df-budget) | A budget amount, in the same signs as `DF.GL` |
| [DF.PERIOD](https://statisfying.com/dataferry/functions/#df-period) | An accounting period worked out from another, such as the same period last year |
| [DF.ACCOUNTS](https://statisfying.com/dataferry/functions/#df-accounts) | The chart of accounts, as a table |
| [DF.INFO](https://statisfying.com/dataferry/functions/#df-info) | A fact about the connection, such as the company name or the last refresh |

### DF.GL

```
DF.GL(account, period, [subsidiary], [basis], [book], [department], [class], [location], [context])
```

Returns a general ledger amount, consolidated when the subsidiary you name is consolidated.

| Argument | Needed? | What it takes | If left out |
| --- | --- | --- | --- |
| `account` | Yes | One or more accounts, separated by commas. See [naming accounts](https://statisfying.com/dataferry/functions/#accounts-expression). | Not optional |
| `period` | Yes | A period name as your NetSuite account shows it (`Mar 2026`, `Q1 2026`, `FY 2026`, `Adj Mar 2026`), a date, or a range of months (`Apr 2025:Mar 2026`). A range works only with the `period` basis. | Not optional |
| `subsidiary` | No | The subsidiary name. Add `(Consolidated)` to the name to include its children, in its own currency. | Your role's default subsidiary, consolidated if it has children |
| `basis` | No | `period`: activity in the period. `ytd`: activity from the start of the fiscal year. `balance`: the balance built up since the ledger began. | `period` for income statement accounts and `balance` for balance sheet accounts. A mix of the two needs a basis |
| `book` | No | An accounting book, by name or ID | The primary book |
| `department`, `class`, `location` | No | One of each, by name or ID. A parent includes its children. | All, including transactions with none |
| `context` | No | A parent subsidiary whose currency the figure should be shown in, so that entity columns add up to the consolidated column | The subsidiary's own currency |

#### Examples

Revenue for the group, year to date, shown as a positive number:

```
=-DF.GL("4000:4999", "Mar 2026", "UK Holdings Ltd (Consolidated)", "ytd")
```

One account at one location, for the month:

```
=DF.GL("6100", "Mar 2026", "UK Trading Ltd", "period", , , , "London")
```

The last twelve months, to the period in cell B1:

```
=DF.GL("4000:4999", DF.PERIOD($B$1, -11) & ":" & $B$1, , "period")
```

### Naming accounts

The `account` argument takes any of these. Combine them with commas, or point it at a single row or column of cells.

| Write | To get |
| --- | --- |
| `4000` | Account 4000 only, even if it has accounts below it |
| `4000+` | Account 4000 and every account below it |
| `4000:4999` | Every account numbered from 4000 to 4999 |
| `type:Expense` | Every account of that type |
| `id:123` | The account with that internal ID, for a chart without account numbers |
| `special:RetainedEarnings`, `special:CTA`, `special:NetIncome` | Retained earnings, the cumulative translation adjustment, and net income |

Wildcards such as `4*` are not accepted: write the range instead. An account number with leading zeros must be entered as text, or the zeros are lost before the add-in sees them.

### DF.BUDGET

```
DF.BUDGET(account, period, [subsidiary], [category], [basis], [book], [department], [class], [location], [context])
```

Takes the same arguments as `DF.GL`, with a budget category added in fourth place. These are the differences:

- **One subsidiary at a time.** Consolidated budgets are not available in this version. A consolidated subsidiary returns `#VALUE!`, and so does leaving the subsidiary out when your default is consolidated.
- **`context` is not available.** Giving one returns `#VALUE!`.
- **`category`** is a budget category, by name or ID. Left out, it uses the default category in Settings. If your NetSuite account uses budget categories and no default is set, the cell returns `#VALUE!`.
- **`basis`** is `period` for every account type unless you say otherwise.
- **Currency.** A budget comes back in the currency your NetSuite account holds it in, without conversion. For a global budget category, that is the currency of the top-level subsidiary.
- **No budget** for what you asked returns 0, not an error.

#### Example

The variance between actual and budget for one account in one subsidiary:

```
=DF.GL($A5, $B$1, "UK Trading Ltd", "period") - DF.BUDGET($A5, $B$1, "UK Trading Ltd")
```

### DF.PERIOD

```
DF.PERIOD(period, [offset], [property], [subsidiary])
```

Works out one accounting period from another, so a pack rolls forward when you change one cell.

| Argument | Needed? | What it takes | If left out |
| --- | --- | --- | --- |
| `period` | Yes | A period, quarter or year name, or a date | Not optional |
| `offset` | No | A whole number of periods, negative for earlier. Or text such as `-1y` or `-1q` to move by years or quarters, which is the safe way to ask for last year when a year does not have twelve periods. | 0 |
| `property` | No | `name`, `start`, `end`, `year`, `quarter`, `yearstart`, `index`, `id`, `isclosed` or `isadjustment` | `name` |
| `subsidiary` | No | Whose fiscal calendar to use, and whose status `isclosed` reports | Your role's subsidiary |

#### Examples

The same period last year:

```
=DF.PERIOD($B$1, "-1y")
```

The first period of the fiscal year:

```
=DF.PERIOD($B$1, 0, "yearstart")
```

### DF.ACCOUNTS

```
DF.ACCOUNTS([subsidiary], [type], [include_inactive])
```

Returns the chart of accounts as a table with a header row. It fills the cells it needs in Microsoft 365 and Excel 2021 or later. In Excel 2016 and 2019, select a range first and enter it as an array formula.

| Argument | Needed? | What it takes | If left out |
| --- | --- | --- | --- |
| `subsidiary` | No | Only accounts available to this subsidiary | Every account your role can see |
| `type` | No | An account type such as `Expense`, or several separated by commas | Every type that takes postings |
| `include_inactive` | No | `TRUE` to include inactive accounts | `FALSE` |

The columns, in order, are Number, Name, Type, Special, Parent number, Summary, Currency, Internal ID and Inactive.

#### Example

Active expense accounts for one subsidiary:

```
=DF.ACCOUNTS("UK Trading Ltd", "Expense")
```

### DF.INFO

```
DF.INFO(property)
```

Returns one fact about the connection, for a cover sheet. These are the properties:

| Property | What it returns |
| --- | --- |
| `account`, `companyname`, `environment` | The NetSuite account ID, the company name, and whether it is a production, sandbox or release preview account |
| `user`, `role`, `subsidiary` | The signed-in user's email address, their role, and the role's default subsidiary |
| `connected`, `lastrefresh`, `lasterror` | Whether the add-in is connected, when the last full refresh finished, and the latest message |
| `openperiods` | Subsidiaries and periods used since the last full refresh that were still open |
| `adjustment`, `budgetcategory` | Whether the workbook includes adjustment periods, and its default budget category |
| `permissions` | Transaction types your role cannot see. Anything listed here may be missing from your figures |
| `licence`, `trialends` | The state of your licence, and the date the free period ends |
| `version` | The version of the add-in |

#### Example

A cover-sheet line that warns when a figure came from an open period:

```
=IF(DF.INFO("openperiods")="", "All periods closed", "Open: " & DF.INFO("openperiods"))
```

### What the error values mean

A problem always shows as an error value, never as text, because `SUM` skips text and the total would be wrong without warning.

| Value | What it means |
| --- | --- |
| `#VALUE!` | An argument is written wrongly or cannot be used here, such as an unknown basis |
| `#REF!` | The argument reads correctly, but your NetSuite account has nothing by that name, or your role cannot see it |
| `#N/A` | The figure is still loading, or the refresh could not finish. The add-in's task pane says why |
| `#NAME?` | The add-in is not loaded on this computer |

### When a figure can be too low

DataFerry GL reads only what your NetSuite role can see. If the role cannot see a type of transaction, those transactions are left out of every figure, and a trial balance still balances without them. `DF.INFO("permissions")` lists the types your role cannot see.

### Related

[The trial balance export layout](https://statisfying.com/dataferry/trial-balance/), [what DataFerry GL does](https://statisfying.com/#gl) and [questions and answers](https://statisfying.com/#faq).

---

Statisfying Ltd is a company registered in England and Wales, company number 17343447. Registered office: 71-75 Shelton Street, Covent Garden, London, WC2H 9JQ.

Oracle, Java, MySQL, and NetSuite are registered trademarks of Oracle and/or its affiliates. Microsoft, Excel, Microsoft 365 and Windows are trademarks of the Microsoft group of companies. Stripe is a trademark of Stripe, Inc. Other names may be trademarks of their respective owners. DataFerry is not endorsed by Oracle, Microsoft or Stripe.
