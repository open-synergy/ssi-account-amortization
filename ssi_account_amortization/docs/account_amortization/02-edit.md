# Edit Amortization

> **Module:** `ssi_account_amortization`\
> **Model:** `account.amortization`\
> **Menu:** Financial Accounting > Periodic Processing > Amortizations\
> **Actor:** user in group _User_ of the Amortization category\
> **Requires:** `01-create`\
> **Inline Actions:** `action_compute_amortization_schedule` (Compute Schedule)

## Pre-Condition

- **Record:** Status is **Draft**.
- **Access:** User belongs to the _User_ group of the Amortization category.

## Flow

1. Open the **Financial Accounting > Periodic Processing > Amortizations** menu.
2. Open the amortization to edit.
3. Click the **Edit** button.
4. Change the fields that need correction.
5. Click **Save**.
6. On the **Schedule** tab, click **Compute Schedule** to build the schedule lines from
   **Start Amortization** and **Period Number**. The lines can only be created by this
   button; a previous schedule is replaced. Without lines there is nothing to post after
   approval.

## Post-Condition

- The amortization is updated and stays in status **Draft**.
- The schedule reflects the latest **Start Amortization**, **Period Number** and
  **Amount**.
