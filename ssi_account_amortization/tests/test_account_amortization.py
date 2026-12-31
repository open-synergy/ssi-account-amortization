# Copyright 2024 OpenSynergy Indonesia
# Copyright 2024 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged
from odoo.tools.misc import format_date


@tagged("post_install", "-at_install")
class TestAccountAmortization(YamlTransactionCase):
    """Verify the workflow and behaviour of account amortization."""

    def test_account_amortization(self):
        """Run the full workflow scenarios."""
        self.run_yaml_scenario("test_data_account_amortization.yaml")

    def test_account_amortization_onchange(self):
        """Run the onchange scenarios of the amortization form."""
        self.run_yaml_scenario("test_data_account_amortization_onchange.yaml")

    def test_account_amortization_schedule_name(self):
        """Name and search a schedule line by its amortization.

        P1 (L-01): YAML cannot assert the return value of ``name_get``
        and ``name_search``.
        """
        document = self.env["account.amortization"].create(
            {
                "name": "XAMORT/NAME/001",
                "source": "manual",
                "date": "2024-01-01",
                "date_start": "2024-02-01",
                "type_id": self.env.ref(
                    "ssi_account_amortization.demo_amortization_type1"
                ).id,
                "journal_id": self.env.ref(
                    "ssi_account_amortization.demo_amortization_type1"
                ).journal_id.id,
                "account_id": self.env.ref(
                    "ssi_account_amortization.demo_amortization_type1"
                ).account_id.id,
                "contra_account_id": self.env.ref(
                    "ssi_account_amortization.demo_amortization_type1"
                ).contra_account_id.id,
                "period_number": 2,
                "amount": 200.0,
            }
        )
        document.action_compute_amortization_schedule()
        line = document.schedule_ids.sorted("date")[0]
        expected = "XAMORT/NAME/001 - %s" % format_date(self.env, line.date)
        self.assertEqual(line.name_get(), [(line.id, expected)])
        obj_line = self.env["account.amortization_schedule"]
        found = [res[0] for res in obj_line.name_search("XAMORT/NAME/001")]
        self.assertIn(line.id, found)
        self.assertFalse(obj_line.name_search("XAMORT/NOTHING"))
