# DataFerry: connectors for Oracle NetSuite accounts

Web page: https://statisfying.com/

## Ledger figures, carried to and from where you work.

DataFerry, from statisfying

DataFerry™ is a family of connectors for Oracle® NetSuite accounts and the tools finance teams already use. Each one is named for the job it does.

[Request early access](https://statisfying.com/#contact)

Built by a practising UK accountant, for the same growing businesses as HappyStats.

- **DataFerry GL**: For Oracle NetSuite. In testing, not yet released
- **DataFerry Payments**: For Oracle NetSuite. In development
- **Feeds HappyStats**: A trial balance export its importer reads

### General ledger figures in your workbook, and a trial balance HappyStats can read.

DataFerry GL · for Oracle NetSuite

DataFerry GL is an add-in that works with Microsoft Excel, for Oracle NetSuite OneWorld accounts. It returns general ledger figures into cells, consolidated where you ask for them, and exports a trial balance in one step. It is in live testing against a NetSuite sandbox account and has not been released.

#### A trial balance you can file from.

Export TB writes a trial balance for a subsidiary, a consolidated group or several entities at once, in the layout the HappyStats importer reads, with a Tie-out sheet for agreeing it to the trial balance report in NetSuite. See [the file layout](https://statisfying.com/dataferry/trial-balance/).

#### General ledger figures in cells.

`DF.GL`, `DF.BUDGET`, `DF.PERIOD`, `DF.ACCOUNTS` and `DF.INFO` return figures into cells, so a management pack, a variance schedule or a statutory disclosure note refreshes rather than being rebuilt. See [the function reference](https://statisfying.com/dataferry/functions/).

#### Consolidated inside your NetSuite account, not by us.

Group figures use the exchange rates held in your NetSuite account, in a script that runs inside that account. Nothing computes a group figure on a vendor's server.

No ledger figure, account name, transaction or NetSuite token leaves your machine except to your NetSuite account.

#### Journals and budgets, written back.

A journal sheet in a documented layout posts to your NetSuite account once, with a pre-flight that refuses an unbalanced sheet, a closed period or an account the subsidiary cannot use before anything is sent. Budget rows upload the same way.

Write-back is built and still in testing. It will come to early access users first, in NetSuite sandbox accounts only.

Management pack, March 2026.xlsx

`=DF.GL("4000:4999", "Mar 2026", "UK Holdings Ltd (Consolidated)", "ytd")`

Income statement, year to date

UK Holdings Ltd (Consolidated) · March 2026 · £

Illustrative example, not a real company's figures: management pack income statement, UK Holdings Ltd (Consolidated)

| Accounts | Actual | Prior year |
| --- | --- | --- |
| Revenue · 4000:4999 | (1,284,500) | (1,250,000) |
| Cost of sales · 5000:5999 | 742,310 | 725,000 |
| Gross profit | (542,190) | (525,000) |

Illustrative. The figures are not a real company's. Debits are positive and credits negative, so revenue shows in brackets.

#### Built for the pack you already keep.

1. **Budget beside actual.** `DF.BUDGET` takes the same arguments as `DF.GL`, plus a budget category, so a variance column for a subsidiary is just one more formula.
2. **Period and entity in a cell.** Every function reads its period and subsidiary from a cell. `DF.PERIOD` works out the same period last year, so a pack rolls forward when you change one cell.
3. **Open in NetSuite.** Select a figure and open the transactions behind it in your NetSuite account, under your own login.

#### DataFerry GL at a glance

- **Status**: In testing, not yet released. Early access by request
- **Price**: Currently free for six months from the date you register. Pricing after that is not yet decided
- **Works with**: Oracle NetSuite OneWorld accounts
- **Runs on**: Windows 10 22H2 and Windows 11 only. A Mac version is not currently planned
- **Microsoft Excel versions**: 2016, 2019, 2021, 2024 and Microsoft 365, 32-bit and 64-bit
- **Functions**: [DF.GL, DF.BUDGET, DF.PERIOD, DF.ACCOUNTS and DF.INFO](https://statisfying.com/dataferry/functions/)
- **Trial balance export**: A workbook in [the layout HappyStats reads](https://statisfying.com/dataferry/trial-balance/)
- **Consolidation**: Actuals, at the exchange rates held in your NetSuite account. Budgets are for one subsidiary at a time
- **Where ledger data goes**: Only between your computer and your NetSuite account
- **Posting to NetSuite**: Journals and budgets: in testing. Coming to early access users first, in sandbox accounts only

### Payments and the ledger, kept in step.

DataFerry Payments (working name) · for Oracle NetSuite

In development. A connector for Oracle NetSuite accounts that works with Stripe, covering customers, invoice collection, payments, refunds and payout reconciliation, where you choose which system owns each record and which way each one syncs. It is being built and tested against simulated accounts and a NetSuite sandbox account. There is no release date yet.

### What people ask about DataFerry.

Questions and answers

#### Is DataFerry GL released yet?

No. It is in live testing against a NetSuite sandbox account. You can [ask for early access](https://statisfying.com/#contact).

#### What does DataFerry cost?

DataFerry GL is currently free for six months from the date you register. The six months are per NetSuite account, so a colleague who registers later shares them. Pricing after that is not yet decided. Pricing for DataFerry Payments is not yet announced.

#### Does DataFerry GL work on a Mac, or in a browser?

No. It runs in the Windows version of Microsoft Excel only. A Mac version is not currently planned.

#### Does our ledger data pass through statisfying?

No. Ledger figures, account names and transactions go only between your computer and your NetSuite account. To license the add-in, it sends us details about the user and their computer, including an email address, the NetSuite account ID and the company name.

#### Does anything need installing in our NetSuite account?

Yes. Your NetSuite administrator adds a script that reads the ledger, and gives each user a role that can use it. Users see only what their role allows.

#### Do the figures refresh by themselves?

Not on a timer. A figure changes when you refresh, enter a formula or change a cell it depends on. Otherwise it stays as it was when you saved the workbook.

#### Can it post journals and budgets to NetSuite?

Not yet. Posting is built and still in testing. It will come to early access users first, in NetSuite sandbox accounts only.

#### Can it show a consolidated budget?

Not in this version. `DF.BUDGET` returns budgets for one subsidiary at a time. `DF.GL` does return consolidated actuals.

#### Can I send a workbook to someone without the add-in?

Yes, but send a values-only copy, which the Export values copy button makes. In the original workbook, their cells can show `#NAME?` instead of figures.

#### When will DataFerry Payments be ready?

There is no release date yet. It is in development, and will connect Oracle NetSuite accounts with Stripe.

### HappyStats: from trial balance to filing-ready iXBRL.

Also from statisfying

HappyStats prepares statutory accounts under UK GAAP or IFRS, for a single company or a group, and produces the iXBRL that Companies House and HMRC accept. It imports the trial balance DataFerry GL exports.

[About HappyStats](https://statisfying.com/happystats/)

### Request early access to DataFerry.

Get in touch

Early access to DataFerry GL is for finance teams on Oracle NetSuite OneWorld who prepare management or statutory accounts in Excel workbooks. Tell us what you would like to do in Excel. For DataFerry Payments or HappyStats, mention the product in your message. We will reply within two working days.

**Please leave out passwords, sign-in links, codes and confidential financial information.**

Statisfying Ltd uses your details to reply to you. Web3Forms delivers your message and hCaptcha helps prevent spam. Our [privacy notice](https://statisfying.com/privacy/) explains what each service receives.

The form itself is on the web page: https://statisfying.com/#contact

---

Statisfying Ltd is a company registered in England and Wales, company number 17343447. Registered office: 71-75 Shelton Street, Covent Garden, London, WC2H 9JQ.

Oracle, Java, MySQL, and NetSuite are registered trademarks of Oracle and/or its affiliates. Microsoft, Excel, Microsoft 365 and Windows are trademarks of the Microsoft group of companies. Stripe is a trademark of Stripe, Inc. Other names may be trademarks of their respective owners. DataFerry is not endorsed by Oracle, Microsoft or Stripe.
