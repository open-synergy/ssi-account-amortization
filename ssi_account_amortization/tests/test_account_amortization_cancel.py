# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestAccountAmortizationCancel(YamlTransactionCase):
    """Verify the cancellation guard of account amortization."""

    def test_account_amortization_cancel(self):
        """Run the cancel scenarios."""
        self.run_yaml_scenario("test_data_account_amortization_cancel.yaml")
