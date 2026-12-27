Germany's central bank, the Bundesbank, is owed €1.05 trillion by the rest of the euro system, while the central banks of Spain and Italy owe €419 billion and €329 billion (October 2026). These are TARGET balances: when money moves across borders inside the euro area through TARGET, the euro area's payment system, the central banks involved build up claims and liabilities on the Eurosystem. This dataset gives the end-of-month TARGET balance of every euro area central bank, the ECB and the connected central banks outside the euro area since May 2008, from the European Central Bank.

## What stands out

- **The imbalances opened in the euro crisis, eased, then peaked in 2022.** Germany's claim rose from €70 billion in October 2008 to €751 billion in August 2012, fell back to €444 billion by July 2014, then climbed to a peak of €1.27 trillion in December 2022.
- **Italy's liability has more than halved since 2022**: from €715 billion in September 2022 to €329 billion in October 2026, as the ECB wound down its bond buying and banks repaid its cheap loans.
- **France now owes far more than it used to**: it has had a liability in most months since 2008, with spells of claims up to 2021 (the largest €62 billion, in October 2020). The liability reached a record €240 billion in October 2025 and was €223 billion in October 2026.

## Data

- `data/target-balances.csv`: one row per month and central bank: the end-of-month TARGET balance in millions of euros, positive for a claim on the Eurosystem and negative for a liability, for the 21 euro area national central banks, the ECB and, together, the central banks outside the euro area connected to TARGET.

Countries appear from the month they joined the euro (Croatia from January 2023, Bulgaria from January 2026). Across all central banks the balances sum to zero. Large balances reflect where money ends up after the ECB's asset purchases and where banks keep their reserves, as well as capital flight; economists disagree about how much risk they represent.

## Source and licence

European Central Bank, [ECB Data Portal](https://data.ecb.europa.eu/data/datasets/TGB), TARGET balances (dataset TGB, series TGB.M.xx.N.A094T.U2.EUR.E, where xx is the area code; the ECB's own balance is TGB.M.4F.E.A094T.U2.EUR.E). The [ECB's terms](https://www.ecb.europa.eu/services/using-our-site/disclaimer/html/index.en.html) allow free use provided the data appear accurately and the ECB is cited as the source; anyone selling documents that include them must say they are available free of charge, and changes must be stated. We label the package CC-BY-4.0 to match. Please credit the European Central Bank.

## Upkeep

Updated monthly. The ECB publishes each month-end position a few weeks later; a GitHub Actions job checks weekly, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. The figures quoted above are for October 2026.
