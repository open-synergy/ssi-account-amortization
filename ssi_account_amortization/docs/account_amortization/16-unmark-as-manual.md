# Unmark a Manual Schedule Line

> **Module:** `ssi_account_amortization`\
> **Model:** `account.amortization`\
> **Menu:** Financial Accounting > Periodic Processing > Amortizations\
> **Actor:** user in group _User_ of the Amortization category\
> **Requires:** `05-approve`

## Pre-Condition

- **Record:** The schedule line is **Manually Controlled**.
- **Access:** User belongs to the _User_ group of the Amortization category.

## Flow

1. Open the **Financial Accounting > Periodic Processing > Amortizations** menu.
2. Open the amortization.
3. On the **Schedule** tab, click the **Unmark as Manual** button
   (`action_unmark_as_manual`) on the line.

## Post-Condition

- The line returns to **Draft**.
- A **Done** amortization returns to **In Progress**.
