# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestAccountAmortizationRounding(YamlTransactionCase):
    """Verify the schedule rounding and the allowed journal items."""

    def test_account_amortization_rounding(self):
        """Run the rounding scenarios."""
        self.run_yaml_scenario("test_data_account_amortization_rounding.yaml")

    def test_account_amortization_allowed_lines(self):
        """Run the allowed journal item scenario."""
        self.run_yaml_scenario("test_data_account_amortization_allowed_lines.yaml")
