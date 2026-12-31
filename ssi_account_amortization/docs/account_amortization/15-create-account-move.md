# Create Account Move for a Schedule Line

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
3. On the **Schedule** tab, click the **Create Account Move** button
   (`action_create_account_move`) on the line.

## Post-Condition

- A journal entry with the amortization and contra items is created and posted; the line
  status changes to **Posted**.
- When the source is a journal item, the new item is reconciled with it.
- Once the amortization is in progress, a daily scheduled action posts every draft
  schedule line dated today or earlier, including lines missed earlier.
