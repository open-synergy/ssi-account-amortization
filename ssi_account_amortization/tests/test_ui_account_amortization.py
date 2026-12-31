# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiAccountAmortization(HttpSavepointCase):
    """Tour tests for the amortization work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the documents and cancel reason used by the tours.

        ``base.user_admin`` belongs to the validator group by default, so
        it can run every tour. The documents are owned by ``admin`` so the
        record rules do not hide them.
        """
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")
        cls.type = cls.env.ref("ssi_account_amortization.demo_amortization_type1")

        cls._create_document("TOURAM/CONFIRM")
        approve = cls._create_document("TOURAM/APPROVE")
        cls._confirm(approve)
        finish = cls._create_document("TOURAM/FINISH", period_number=1)
        cls._confirm(finish)
        finish.with_user(cls.admin).action_approve_approval()
        finish.invalidate_cache()
        cls._create_document("TOURAM/CANCEL")
        cls.env["base.cancel_reason"].create(
            {
                "name": "TOUR AM Cancel Reason",
                "code": "TOURAM",
                "global_use": True,
            }
        )

    @classmethod
    def _confirm(cls, document):
        """Confirm a document and drop the stale policy cache.

        :param document: the amortization to confirm
        """
        document.with_user(cls.admin).action_confirm()
        document.invalidate_cache()

    @classmethod
    def _create_document(cls, name, period_number=3):
        """Create one draft amortization with its schedule.

        :param name: document number used by the tour to find the row
        :param period_number: number of periods
        :return: the created ``account.amortization``
        """
        document = cls.env["account.amortization"].create(
            {
                "name": name,
                "source": "manual",
                "date": "2024-01-15",
                "date_start": "2024-02-01",
                "type_id": cls.type.id,
                "journal_id": cls.type.journal_id.id,
                "account_id": cls.type.account_id.id,
                "contra_account_id": cls.type.contra_account_id.id,
                "period_number": period_number,
                "amount": 3000.0,
                "user_id": cls.admin.id,
            }
        )
        document.action_compute_amortization_schedule()
        return document

    def _run_tour(self, action):
        """Start the amortization tour of one action as ``admin``.

        :param action: suffix of the tour name
        """
        self.start_tour(
            "/web",
            "ssi_account_amortization_account_amortization_%s" % action,
            login="admin",
        )

    def test_create(self):
        """Run the create tour.

        IK: docs/account_amortization/01-create.md
        """
        self._run_tour("create")

    def test_confirm(self):
        """Run the confirm tour.

        IK: docs/account_amortization/04-confirm.md
        """
        self._run_tour("confirm")

    def test_approve(self):
        """Run the approve tour.

        IK: docs/account_amortization/05-approve.md
        """
        self._run_tour("approve")

    def test_finish(self):
        """Run the finish tour.

        IK: docs/account_amortization/09-finish.md
        """
        self._run_tour("finish")

    def test_cancel(self):
        """Run the cancel tour.

        IK: docs/account_amortization/10-cancel.md
        """
        self._run_tour("cancel")


@tagged("post_install", "-at_install")
class TestUiAccountAmortizationType(HttpSavepointCase):
    """Tour tests for the amortization type work instructions."""

    def test_create(self):
        """Run the create tour.

        IK: docs/account_amortization_type/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_account_amortization_account_amortization_type_create",
            login="admin",
        )
