# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestAccountAmortizationScheduleOperatingUnit(YamlTransactionCase):
    """Verify the operating unit of the posted journal entries."""

    def test_account_amortization_schedule_operating_unit(self):
        """Run the manual and scheduled posting scenario."""
        self.run_yaml_scenario(
            "test_data_account_amortization_schedule_operating_unit.yaml"
        )
