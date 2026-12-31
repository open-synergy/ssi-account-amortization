# Copyright 2019 OpenSynergy Indonesia
# Copyright 2020 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.tools.misc import format_date


class AccountAmortizationSchedule(models.Model):
    """One amortization period of an ``account.amortization``.

    Each record holds the date and amount of one period, its state (draft,
    manually controlled or posted) and the journal entry that it posts.
    """

    _name = "account.amortization_schedule"
    _description = "Amortization Schedule"

    def _compute_amortization_state(self):
        """Copy the state of the parent amortization onto each line."""
        for document in self:
            document.amortization_state = document.amortization_id.state

    @api.depends(
        "manual",
        "move_id",
    )
    def _compute_state(self):
        """Derive the line state from the manual flag and the entry."""
        for record in self:
            state = "draft"

            if record.manual:
                state = "manual"

            if record.move_id:
                state = "post"

            record.state = state

    amortization_id = fields.Many2one(
        string="Amortization",
        comodel_name="account.amortization",
        ondelete="cascade",
    )
    date = fields.Date(
        string="Date",
        required=True,
    )
    amount = fields.Float(
        string="Amount",
        required=True,
    )
    move_line_id = fields.Many2one(
        string="Move Line",
        comodel_name="account.move.line",
        readonly=True,
        ondelete="restrict",
    )
    move_id = fields.Many2one(
        string="# Move",
        comodel_name="account.move",
        related="move_line_id.move_id",
        compute_sudo=True,
    )
    amortization_state = fields.Selection(
        string="Amortization State",
        selection=[
            ("draft", "Draft"),
            ("confirm", "Waiting for Approval"),
            ("open", "In Progress"),
            ("done", "Done"),
            ("cancel", "Cancelled"),
        ],
        readonly=True,
        compute="_compute_amortization_state",
        store=False,
        compute_sudo=True,
    )
    manual = fields.Boolean(
        string="Manual",
        readonly=True,
    )
    state = fields.Selection(
        string="State",
        selection=[
            ("draft", "Draft"),
            ("manual", "Manually Controlled"),
            ("post", "Posted"),
        ],
        compute="_compute_state",
        store=True,
        compute_sudo=True,
    )

    def name_get(self):
        """Name each line by its amortization and period date.

        :return: list of ``(id, name)``
        :rtype: list
        """
        result = []
        for record in self:
            name = "%s - %s" % (
                record.amortization_id.display_name,
                format_date(self.env, record.date),
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name="", args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search lines by the number of their amortization.

        :param name: text typed by the user
        :param args: additional search domain
        :param operator: comparison operator
        :param limit: maximum number of records
        :param name_get_uid: user used to read the names
        :return: IDs of the matching lines
        """
        domain = list(args or [])
        if name:
            domain.append(("amortization_id.name", operator, name))
        return self._search(domain, limit=limit, access_rights_uid=name_get_uid)

    def action_create_account_move(self):
        """Post the entry of each line and refresh the residual."""
        for document in self:
            document._create_account_move()
            document.write(
                {
                    "state": "post",
                }
            )
            document.amortization_id._compute_move_line()

    def action_remove_account_move(self):
        """Delete the posted entry of each line and return it to draft.

        The entry is unreconciled first when the amortization has a source
        journal item.
        """
        for document in self:
            document._remove_account_move()
            document.write(
                {
                    "state": "draft",
                }
            )

    def action_mark_as_manual(self):
        """Flag each line as settled outside this module."""
        for record in self:
            record.write(
                {
                    "manual": True,
                }
            )

    def action_unmark_as_manual(self):
        """Remove the settled-outside-the-module flag from each line."""
        for record in self:
            record.write(
                {
                    "manual": False,
                }
            )

    def _remove_account_move(self):
        """Delete the journal entry of a single line.

        The source journal item is unreconciled first, when there is one.
        """
        self.ensure_one()

        if self.amortization_id.move_line_id:
            self._unreconcile_account_move()

        move = self.move_id
        self.write({"move_line_id": False})
        move.with_context(force_delete=True).unlink()

    def _unreconcile_account_move(self):
        """Unreconcile the journal item of a single line."""
        self.ensure_one()
        self.move_line_id.remove_move_reconcile()

    def _create_account_move(self):
        """Create and post the journal entry of a single line.

        The entry holds the amortization item and its contra item. The
        amortization item is stored on the line and reconciled with the
        source journal item when there is one.

        :return: the posted ``account.move``
        """
        self.ensure_one()
        obj_move = self.env["account.move"]
        obj_aml = self.env["account.move.line"]
        move = obj_move.create(self._prepare_account_move())
        aml = obj_aml.with_context(check_move_validity=False).create(
            self._prepare_amortization_aml(move)
        )
        self.write({"move_line_id": aml.id})
        obj_aml.with_context(check_move_validity=False).create(
            self._prepare_contra_amortization_aml(move)
        )
        move.action_post()

        if self.amortization_id.move_line_id:
            self._reconcile_account_move()
        return move

    def _reconcile_account_move(self):
        """Reconcile the source journal item with the posted line item."""
        self.ensure_one()
        aml_to_be_reconcile = self.amortization_id.move_line_id
        aml_to_be_reconcile += self.move_line_id
        aml_to_be_reconcile.reconcile()

    def _prepare_account_move(self):
        """Prepare the header values of the journal entry.

        Override this method to add values.

        :return: values for ``account.move``
        :rtype: dict
        """
        self.ensure_one()
        amortization = self.amortization_id
        return {
            "name": "/",
            "journal_id": amortization.journal_id.id,
            "date": self.date,
            "ref": amortization.name,
        }

    def _prepare_amortization_aml(self, move):
        """Prepare the values of the amortization journal item.

        Partner and analytic account come from the source journal item.
        Override this method to add values.

        :param move: journal entry that receives the item
        :return: values for ``account.move.line``
        :rtype: dict
        """
        self.ensure_one()
        debit, credit = self._get_aml_amount()
        amortization = self.amortization_id
        partner_id = (
            amortization.move_line_id.partner_id
            and amortization.move_line_id.partner_id.id
            or False
        )
        analytic_id = (
            amortization.move_line_id.analytic_account_id
            and amortization.move_line_id.analytic_account_id.id
            or False
        )
        return {
            "move_id": move.id,
            "name": _("Amortization"),
            "account_id": amortization.account_id.id,
            "debit": debit,
            "credit": credit,
            "partner_id": partner_id,
            "analytic_account_id": analytic_id,
        }

    def _prepare_contra_amortization_aml(self, move):
        """Prepare the values of the contra journal item.

        The analytic account comes from the amortization. Override this
        method to add values.

        :param move: journal entry that receives the item
        :return: values for ``account.move.line``
        :rtype: dict
        """
        self.ensure_one()
        debit, credit = self._get_aml_amount(True)
        amortization = self.amortization_id
        analytic_id = amortization.analytic_id and amortization.analytic_id.id or False
        return {
            "move_id": move.id,
            "name": _("Amortization"),
            "account_id": amortization.contra_account_id.id,
            "debit": debit,
            "credit": credit,
            "analytic_account_id": analytic_id,
        }

    def _get_aml_amount(self, contra=False):
        """Return the debit and credit of a journal item of the line.

        The side follows the direction of the amortization type.

        :param contra: swap both sides for the contra item
        :return: tuple ``(debit, credit)``
        :rtype: tuple
        """
        self.ensure_one()
        amortization = self.amortization_id
        direction = amortization.type_id.direction
        debit = credit = 0.0
        if direction == "dr":
            credit = self.amount
        else:
            debit = self.amount

        if contra:
            debit, credit = credit, debit

        return debit, credit

    def cron_create_account_move(self):
        """Post the due lines of amortizations in progress.

        Every draft line dated today or earlier is posted, so runs that
        were missed are caught up.
        """
        date_now = fields.Date.today()
        schedule_ids = self.search(
            [
                ("amortization_id.state", "=", "open"),
                ("date", "<=", date_now),
                ("state", "=", "draft"),
            ]
        )
        if schedule_ids:
            for schedule in schedule_ids:
                schedule.action_create_account_move()
