# Cancel the Account Move of a Schedule Line

> **Module:** `ssi_account_amortization`\
> **Model:** `account.amortization`\
> **Menu:** Financial Accounting > Periodic Processing > Amortizations\
> **Actor:** user in group _User_ of the Amortization category\
> **Requires:** `05-approve`

## Pre-Condition

- **Record:** The schedule line is **Posted**.
- **Access:** User belongs to the _User_ group of the Amortization category.

## Flow

1. Open the **Financial Accounting > Periodic Processing > Amortizations** menu.
2. Open the amortization.
3. On the **Schedule** tab, click the **Cancel Account Move** button
   (`action_remove_account_move`) on the line.

## Post-Condition

- The journal entry is removed (unreconciled first when the source is a journal item)
  and the line returns to **Draft**.
- A **Done** amortization returns to **In Progress**.
- The daily scheduled action posts the line again if its date is today or earlier.
