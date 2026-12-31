# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, models
from odoo.exceptions import ValidationError


class AccountAmortization(models.Model):
    # Adds the operating unit to the amortization and keeps it inside the
    # company of the document.
    _name = "account.amortization"
    _inherit = [
        "account.amortization",
        "mixin.single_operating_unit",
    ]

    @api.constrains(
        "operating_unit_id",
        "company_id",
    )
    def _check_operating_unit_company(self):
        """Reject an operating unit that belongs to another company.

        The record rule on operating units does not look at the company, so
        a mismatch would expose the document to another company.

        :raises ValidationError: when the company of the operating unit is
            not the company of the document
        """
        for record in self.sudo():
            unit = record.operating_unit_id
            if unit and record.company_id and unit.company_id != record.company_id:
                error_message = (
                    _(
                        """
Context: Check operating unit company
Database ID: %s
Problem: Operating unit %s belongs to company %s, not %s
Solution: Choose an operating unit of the document company
"""
                    )
                    % (
                        record.id,
                        unit.display_name,
                        unit.company_id.display_name,
                        record.company_id.display_name,
                    )
                )
                raise ValidationError(error_message)
