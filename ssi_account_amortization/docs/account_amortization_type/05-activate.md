# Activate Amortization Type

> **Module:** `ssi_account_amortization`\
> **Model:** `account.amortization_type`\
> **Menu:** Financial Accounting > Configuration > Miscellaneous > Amortization Types\
> **Actor:** user in group _Amortization Type_\
> **Active:** `false` → `true`\
> **Requires:** `04-deactivate`

## Pre-Condition

- **Record:** The type is archived.
- **Access:** User belongs to the _Amortization Type_ configurator group.

## Flow

1. Open the **Financial Accounting > Configuration > Miscellaneous > Amortization
   Types** menu.
2. In the search filters, choose **Archived**.
3. Select the type.
4. Click **Action** and choose **Unarchive**.

## Post-Condition

- The type is active again.
