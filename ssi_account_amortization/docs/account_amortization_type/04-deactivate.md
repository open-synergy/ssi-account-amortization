# Deactivate Amortization Type

> **Module:** `ssi_account_amortization`\
> **Model:** `account.amortization_type`\
> **Menu:** Financial Accounting > Configuration > Miscellaneous > Amortization Types\
> **Actor:** user in group _Amortization Type_\
> **Active:** `true` → `false`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The type is active.
- **Access:** User belongs to the _Amortization Type_ configurator group.

## Flow

1. Open the **Financial Accounting > Configuration > Miscellaneous > Amortization
   Types** menu.
2. Select the type.
3. Click **Action** and choose **Archive**.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- The type is archived and hidden from the default list.
