# Cancel Amortization

> **Module:** `ssi_account_amortization`\
> **Model:** `account.amortization`\
> **Menu:** Financial Accounting > Periodic Processing > Amortizations\
> **Actor:** user in group _Validator_ of the Amortization category\
> **State:** `draft` | `confirm` | `open` → `cancel`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**, **Waiting for Approval** or **In Progress**.
- **Record:** Every schedule line is in **Draft**. A posted or manual line makes the
  cancellation fail.
- **Config:** An active `policy.template` grants `cancel_ok` to the actor's group.
- **Data:** At least one cancel reason allowed for this model exists.
- **Access:** User belongs to the _Validator_ group of the Amortization category.

## Flow

1. Open the **Financial Accounting > Periodic Processing > Amortizations** menu.
2. Open the amortization to cancel.
3. Click the **Cancel** button.
4. In the wizard that appears, select the **Reason**.
5. Click **Confirm**.
6. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Cancelled**.
