# Create Amortization

> **Module:** `ssi_account_amortization`\
> **Model:** `account.amortization`\
> **Menu:** Financial Accounting > Periodic Processing > Amortizations\
> **Actor:** user in group _User_ of the Amortization category\
> **State:** `—` → `draft`\
> **Inline Actions:** `action_compute_amortization_schedule` (Compute Schedule)

## Pre-Condition

- **Data:** An **Amortization Type** exists with a direction, a journal, an account and
  a contra account.
- **Config:** An active `sequence.template` exists for this model.
- **Access:** User belongs to the _User_ group of the Amortization category.

## Flow

1. Open the **Financial Accounting > Periodic Processing > Amortizations** menu.
2. Click the **Create** button.
3. Select **Type** _(required)_. **Journal**, **Amortization Account** and
   **Amortization Contra Account** are filled from the type.
4. Select **Source** _(required)_: **Journal Entry** to amortize an existing journal
   item, or **Manual**.
5. When **Source** is **Journal Entry**, select the **Move Line**. **Amount** is filled
   from its balance.
6. Fill in **Date Transaction** _(required)_ and **Amount** _(required)_.
7. On the **Schedule** tab, fill in **Start Amortization** _(required)_ and **Period
   Number** _(required)_.
8. On the **Accounting** tab, check **Journal**, **Amortization Account** and
   **Amortization Contra Account** _(required)_, and set **Analytic Account** if needed.
9. Click **Save**.
10. On the **Schedule** tab, click **Compute Schedule** to build the schedule lines from
    **Start Amortization** and **Period Number**. The lines can only be created by this
    button; a previous schedule is replaced. Without lines there is nothing to post
    after approval.

## Post-Condition

- A new amortization is created in status **Draft** with one schedule line per period.
- Each line is rounded to the company currency; the last line absorbs the difference so
  the lines add up to **Amount**.
