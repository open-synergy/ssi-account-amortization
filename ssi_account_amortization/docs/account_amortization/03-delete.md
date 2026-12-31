# Delete Amortization

> **Module:** `ssi_account_amortization`\
> **Model:** `account.amortization`\
> **Menu:** Financial Accounting > Periodic Processing > Amortizations\
> **Actor:** user in group _User_ of the Amortization category\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft** and the document number is still **/**.
- **Access:** User belongs to the _User_ group of the Amortization category.

## Flow

1. Open the **Financial Accounting > Periodic Processing > Amortizations** menu.
2. Select the amortization to delete.
3. Click **Action** and choose **Delete**.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- The amortization and its schedule lines are removed.
