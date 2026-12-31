# DataFerry GL trial balance export: file layout and rules

Web page: https://statisfying.com/dataferry/trial-balance/

## Trial balance export layout

DataFerry GL reference

Checked against the product on 31 December 2026. DataFerry GL is in testing and not yet released, so details may change.

### The short version

Export TB, in DataFerry GL, writes a trial balance from an Oracle® NetSuite OneWorld account to a new Microsoft Excel workbook, in the layout the HappyStats importer reads.

The first sheet has four columns, **Account Code, Account Name, Amount and Category**, with one row for each account. Debits are positive, credits are negative, and the amounts add up to nil.

### The Trial Balance sheet

The first sheet is named Trial Balance. Row 1 holds the headings and the accounts start on row 2, sorted by account code as text.

| Column | What it holds |
| --- | --- |
| Account Code | The account number, stored as text so that leading zeros survive. An account with no number shows its internal ID instead, as `id:1234`, and sorts last |
| Account Name | The account's name |
| Amount | One signed number in the subsidiary's own currency. Debits are positive and credits are negative |
| Category | The account type, such as `Bank`, `Accounts Payable`, `Equity`, `Income` or `Cost of Goods Sold` |

#### Example

Illustrative. These are not a real company's figures.

Illustrative example, not a real company's figures: the first sheet of an exported trial balance

| Account Code | Account Name | Amount | Category |
| --- | --- | --- | --- |
| 0010 | Office equipment | 24,000.00 | Fixed Asset |
| 1000 | Current account | 86,400.00 | Bank |
| 1100 | Trade debtors | 61,250.00 | Accounts Receivable |
| 2100 | Trade creditors | -38,900.00 | Accounts Payable |
| 3000 | Share capital | -1,000.00 | Equity |
| 3200 | Retained earnings | -71,560.00 | Equity |
| 4000 | Sales | -412,300.00 | Income |
| 5000 | Cost of sales | 238,110.00 | Cost of Goods Sold |
| 6100 | Salaries | 114,000.00 | Expense |

### What each amount covers

- **Balance sheet accounts:** the balance at the end of the period.
- **Income statement accounts:** the fiscal year to date.
- **Retained earnings:** profits and losses of earlier fiscal years, plus anything posted directly to the account. No closing journal is posted in a NetSuite account, so the add-in's script there works this out.
- **Cumulative translation adjustment:** for a group with more than one currency, the figure that makes the translated trial balance balance. The trial balance report in your NetSuite account rounds this line separately, so the two can differ by a few pence.

### What is left out

- Summary, statistical and non-posting accounts.
- Accounts with a nil balance, unless you tick Include nil balances. Accounts never posted to are always left out.
- Totals, subtotals, formulas and currency symbols.

### The Tie-out sheet

The second sheet is for you, and HappyStats does not read it. It lists the selections you made, the total debits and credits, the number of rows, any exchange rates used and any accounts left out because they were nil.

It also names the trial balance report to run in your NetSuite account, with the settings to use, so that you can agree the file to it. **The sheet does not make that comparison for you.**

Run the report under a role that can see every type of transaction. A role that cannot see some of them gives a file and a report that agree with each other and are both incomplete.

### Choices when you export

| Choice | What you can pick |
| --- | --- |
| Subsidiary | One or more, each on its own or consolidated with its children |
| Period | The end of any month or other base period, not a quarter or a year. The dialog warns you if the period is still open |
| Comparatives | Up to four more periods, each in a file of its own |
| Adjustment periods | Included or not |
| Accounting book | The primary book, or another your role can see |
| Several entities | A workbook for each, or one workbook with a sheet for each. HappyStats reads only the first sheet of a workbook |
| Multi-period layout | One sheet with an amount column for each period. This is for review: use the standard layout for HappyStats |

### When no file is written

Export TB stops, and says why, rather than write a file that is wrong. It does this if:

- the amounts do not add up to nil;
- every amount has the same sign;
- retained earnings or the translation adjustment cannot be worked out, for example because an exchange rate is missing;
- an amount has more than 15 significant digits, which a workbook cannot show exactly.

### Related

[The DataFerry GL functions](https://statisfying.com/dataferry/functions/), [what HappyStats does with the file](https://statisfying.com/happystats/) and [questions and answers](https://statisfying.com/#faq).

---

Statisfying Ltd is a company registered in England and Wales, company number 17343447. Registered office: 71-75 Shelton Street, Covent Garden, London, WC2H 9JQ.

Oracle, Java, MySQL, and NetSuite are registered trademarks of Oracle and/or its affiliates. Microsoft, Excel, Microsoft 365 and Windows are trademarks of the Microsoft group of companies. Stripe is a trademark of Stripe, Inc. Other names may be trademarks of their respective owners. DataFerry is not endorsed by Oracle, Microsoft or Stripe.
