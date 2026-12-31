# Copyright 2024 OpenSynergy Indonesia
# Copyright 2024 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestAccountAmortizationType(YamlTransactionCase):
    """Verify the master data of account amortization types."""

    def test_account_amortization_type(self):
        """Run the amortization type scenarios."""
        self.run_yaml_scenario("test_data_account_amortization_type.yaml")
