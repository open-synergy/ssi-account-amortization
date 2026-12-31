# Create Amortization Type

> **Module:** `ssi_account_amortization`\
> **Model:** `account.amortization_type`\
> **Menu:** Financial Accounting > Configuration > Miscellaneous > Amortization Types\
> **Actor:** user in group _Amortization Type_

## Pre-Condition

- **Data:** A journal and two accounts (amortization and contra) exist.
- **Access:** User belongs to the _Amortization Type_ configurator group.

## Flow

1. Open the **Financial Accounting > Configuration > Miscellaneous > Amortization
   Types** menu.
2. Click the **Create** button.
3. Fill in **Name** _(required)_ and **Code** _(required)_.
4. Select **Direction** _(required)_: **Debit** or **Credit**.
5. Select **Journal**, **Amortization Account** and **Amortization Contra Account**
   _(required)_.
6. Click **Save**.

## Post-Condition

- The amortization type is available on new amortizations.
