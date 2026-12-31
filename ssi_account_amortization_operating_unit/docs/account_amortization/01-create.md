# Create Amortization

> **Module:** `ssi_account_amortization_operating_unit`
>
> **Extends:** ssi_account_amortization — model `account_amortization`, action
> `01-create`

## Additional Pre-Condition

- **Access:** The user is a member of the **Operating Unit / Multiple Operating Units**
  group (`operating_unit.group_multi_operating_unit`). Without this group the Operating
  Unit field described below is not rendered on the form. There is no error message, the
  field simply does not appear.
- **Module:** `ssi_account_amortization_operating_unit` is installed.

## Additional Fields

When this module is installed, the create form gains one field, shown only to users in
the **Operating Unit / Multiple Operating Units** group:

- **Operating Unit**: The operating unit the amortization belongs to. Displayed after
  the **Company** field and filled with the default operating unit of the user. Only
  operating units of the document **Company** can be selected. The journal entry of
  every schedule line carries this operating unit.

## Modified Validation

- Saving is rejected when the **Operating Unit** belongs to another company than the
  **Company** of the amortization.

## Modified — Record Visibility

- The Amortizations list is filtered by operating unit (record rule). A user in the
  **Operating Unit** data ownership group of the Amortization category sees documents of
  the user's company whose operating unit is in the list of operating units assigned to
  that user. This is not a Flow step.
