# Approve Amortization

> **Module:** `ssi_account_amortization`\
> **Model:** `account.amortization`\
> **Menu:** Financial Accounting > Periodic Processing > Amortizations\
> **Actor:** approver on the pending approval level\
> **State:** `confirm` → `open`\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` grants `approve_ok` to the actor.
- **Access:** User is an approver on the pending approval level (the _Validator_ group
  in the standard approval template).

## Flow

1. Open the **Financial Accounting > Periodic Processing > Amortizations** menu.
2. Open the amortization to approve.
3. Click the **Approve** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- When all approval levels are fulfilled, status changes to **In Progress** and the
  document number is assigned.
- Once the amortization is in progress, a daily scheduled action posts every draft
  schedule line dated today or earlier, including lines missed earlier.
- Otherwise the status stays **Waiting for Approval** for the next level.
