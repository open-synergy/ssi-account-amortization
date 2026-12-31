# Finish Amortization

> **Module:** `ssi_account_amortization`\
> **Model:** `account.amortization`\
> **Menu:** Financial Accounting > Periodic Processing > Amortizations\
> **Actor:** the system (automated action)\
> **State:** `open` → `done`\
> **Requires:** `05-approve`

## Pre-Condition

- **Record:** Status is **In Progress**.
- **Record:** Every schedule line is either posted or marked as manual, so the residual
  amount is zero and the amortization becomes _amortized_.
- **Config:** The automated action that finishes amortized documents is installed with
  the module.

## Flow

1. Open the **Financial Accounting > Periodic Processing > Amortizations** menu.
2. Open the amortization.
3. On the **Schedule** tab, post or mark every remaining line (see
   `15-create-account-move` and `14-mark-as-manual`). The daily scheduled action also
   posts due lines.
4. No button is needed: when the last line is settled, the automated action on
   **Amortized** finishes the document.

## Post-Condition

- Status changes to **Done**.
- If a line is reopened later (`16-unmark-as-manual` or `17-cancel-account-move`), the
  automated action returns the document to **In Progress**.
