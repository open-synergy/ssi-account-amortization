# Confirm Amortization

> **Module:** `ssi_account_amortization`\
> **Model:** `account.amortization`\
> **Menu:** Financial Accounting > Periodic Processing > Amortizations\
> **Actor:** user in group _User_ of the Amortization category\
> **State:** `draft` → `confirm`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Record:** The schedule lines have been computed.
- **Config:** An active `policy.template` for this model grants `confirm_ok` for state
  `draft` to the actor's group.
- **Config:** An active `approval.template` for this model matches this record.
- **Access:** User belongs to the _User_ group of the Amortization category.

## Flow

1. Open the **Financial Accounting > Periodic Processing > Amortizations** menu.
2. Open the amortization to confirm.
3. Click the **Confirm** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Waiting for Approval**.
- Approval records are created for each approver level.
