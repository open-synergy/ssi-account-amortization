# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiAccountAmortization(HttpSavepointCase):
    """Tour tests for the amortization operating unit delta."""

    @classmethod
    def setUpClass(cls):
        """Grant admin the group and operating units used by the tour.

        The multi operating unit group renders the Operating Unit field.
        The second operating unit is assigned so that the tour can pick a
        value that differs from the default one.
        """
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")
        cls.env.ref("operating_unit.group_multi_operating_unit").sudo().write(
            {"users": [(4, cls.admin.id)]}
        )
        unit = cls.env.ref("operating_unit.b2b_operating_unit")
        cls.admin.sudo().write({"assigned_operating_unit_ids": [(4, unit.id)]})

    def test_field_ou(self):
        """Run the delta tour of the amortization create form.

        IK: docs/account_amortization/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_account_amortization_operating_unit_account_amortization_field_ou",
            login="admin",
        )
