# Mark Amortization Schedule Line as Manual

> **Module:** `ssi_account_amortization`\
> **Model:** `account.amortization`\
> **Menu:** Financial Accounting > Periodic Processing > Amortizations\
> **Actor:** user in group _User_ of the Amortization category\
> **Requires:** `05-approve`

## Pre-Condition

- **Record:** The amortization is **In Progress**.
- **Record:** The schedule line is in **Draft**.
- **Access:** User belongs to the _User_ group of the Amortization category.

## Flow

1. Open the **Financial Accounting > Periodic Processing > Amortizations** menu.
2. Open the amortization.
3. On the **Schedule** tab, click the **Mark as Manual** button
   (`action_mark_as_manual`) on the line.

## Post-Condition

- The line status changes to **Manually Controlled** and it counts as settled; no
  journal entry is created.
