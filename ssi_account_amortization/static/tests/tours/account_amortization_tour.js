odoo.define("ssi_account_amortization.account_amortization_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    var openList = function () {
        return [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the Financial Accounting app",
                trigger:
                    '.o_app[data-menu-xmlid="ssi_financial_accounting.menu_root_financial_accounting"]',
            },
            {
                content: "Open the Periodic Processing menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_financial_accounting.menu_periodic_processing"]',
            },
            {
                content: "Open the Amortizations menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_account_amortization.amortization_menu"]',
            },
            {
                content: "Amortizations list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Amortizations)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only.
                },
            },
        ];
    };

    // IK: docs/account_amortization/01-create.md
    tour.register(
        "ssi_account_amortization_account_amortization_create",
        {
            test: true,
            url: "/web",
        },
        [].concat(openList(), [
            {
                content: "Click Create",
                trigger: ".o_list_button_add",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Form is in edit mode",
                trigger: ".o_form_view.o_form_editable",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Type the type_id",
                trigger: ".o_field_many2one[name='type_id'] input",
                run: "text Prepaid Insurance Amortization",
            },
            {
                content: "Pick the type_id",
                trigger:
                    ".ui-autocomplete .ui-menu-item a:contains(Prepaid Insurance Amortization)",
                in_modal: false,
            },
            {
                content: "Select the Source",
                trigger: "select.o_field_widget[name='source']",
                run: "text Manual",
            },
            {
                content: "Fill in Date Transaction",
                trigger: ".o_field_widget[name='date'] input",
                run: "text 01/15/2024",
            },
            {
                content: "Fill in Amount",
                trigger: "input.o_field_widget[name='amount']",
                run: "text 3000",
            },
            {
                content: "Open the Schedule tab",
                trigger: ".nav-link:contains(Schedule)",
            },
            {
                content: "Fill in Start Amortization",
                trigger: ".o_field_widget[name='date_start'] input",
                run: "text 02/01/2024",
            },
            {
                content: "Fill in Period Number",
                trigger: "input.o_field_widget[name='period_number']",
                run: "text 3",
            },
            {
                content: "Open the Accounting tab",
                trigger: ".nav-link:contains(Accounting)",
            },
            {
                content: "Journal is filled from the type",
                trigger: ".o_field_many2one[name='journal_id']",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Amortization Account is filled",
                trigger: ".o_field_many2one[name='account_id']",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
            },
            {
                content: "Record is saved",
                trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Open the Schedule tab again",
                trigger: ".nav-link:contains(Schedule)",
            },
            {
                content: "Click Compute Schedule",
                trigger: "button[name='action_compute_amortization_schedule']",
            },
            {
                content: "Schedule lines are created",
                trigger: ".o_field_x2many[name='schedule_ids'] .o_data_row",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Status is Draft",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='draft'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/account_amortization/04-confirm.md
    tour.register(
        "ssi_account_amortization_account_amortization_confirm",
        {
            test: true,
            url: "/web",
        },
        [].concat(openList(), [
            {
                content: "Open the record",
                trigger: ".o_data_row:contains(TOURAM/CONFIRM) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Record is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Click the Confirm button",
                trigger: ".o_statusbar_buttons button[name='action_confirm']",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is Waiting for Approval",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='confirm'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/account_amortization/05-approve.md
    tour.register(
        "ssi_account_amortization_account_amortization_approve",
        {
            test: true,
            url: "/web",
        },
        [].concat(openList(), [
            {
                content: "Open the record",
                trigger: ".o_data_row:contains(TOURAM/APPROVE) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Record is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Click the Approve button",
                trigger: ".o_statusbar_buttons button[name='action_approve_approval']",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is In Progress",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='open'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/account_amortization/09-finish.md
    tour.register(
        "ssi_account_amortization_account_amortization_finish",
        {
            test: true,
            url: "/web",
        },
        [].concat(openList(), [
            {
                content: "Open the record",
                trigger: ".o_data_row:contains(TOURAM/FINISH) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Record is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Status is In Progress",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='open'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Open the Schedule tab",
                trigger: ".nav-link:contains(Schedule)",
            },
            {
                content: "Post the remaining schedule line",
                trigger:
                    ".o_field_x2many[name='schedule_ids'] .o_data_row button[name='action_create_account_move']",
            },
            {
                content: "Status is Done",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='done'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/account_amortization/10-cancel.md
    tour.register(
        "ssi_account_amortization_account_amortization_cancel",
        {
            test: true,
            url: "/web",
        },
        [].concat(openList(), [
            {
                content: "Open the record",
                trigger: ".o_data_row:contains(TOURAM/CANCEL) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Record is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Click the Cancel button",
                trigger: ".o_statusbar_buttons button:enabled:contains('Cancel')",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Select the cancellation reason",
                trigger:
                    ".o_field_widget[name='cancel_reason_id'] .o_radio_item label:contains(TOUR AM Cancel Reason)",
            },
            {
                content: "Confirm the wizard",
                trigger: ".modal-footer button[name='action_confirm']",
            },
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is Cancelled",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='cancel'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );
});
