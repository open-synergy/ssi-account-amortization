# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class AccountAmortizationSchedule(models.Model):
    # Propagates the operating unit of the amortization to the journal
    # entry of each schedule line. The journal items copy it from the
    # entry.
    _inherit = "account.amortization_schedule"

    def _prepare_account_move(self):
        """Add the operating unit of the amortization to the entry.

        The amortization is the only source of the operating unit, whoever
        posts the line: a user or the scheduled action.

        :return: values for ``account.move``
        :rtype: dict
        """
        res = super()._prepare_account_move()
        res["operating_unit_id"] = self.amortization_id.operating_unit_id.id
        return res
