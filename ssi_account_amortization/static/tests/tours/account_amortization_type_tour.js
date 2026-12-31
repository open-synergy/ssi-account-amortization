odoo.define("ssi_account_amortization.account_amortization_type_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // When the navbar is too narrow, Odoo moves the last sections into the
    // "+" dropdown (o_extra_menu_items), where nested dropdowns are always
    // shown once it is open. The step matches either the section in the bar
    // or, when it is folded away, the overflow toggle.
    var openMenuSectionStep = function (content, xmlid) {
        var section = '.o_menu_sections [data-menu-xmlid="' + xmlid + '"]';
        var toggle = ".o_menu_sections .o_extra_menu_items > a.dropdown-toggle";
        return {
            content: content,
            trigger: section + ", " + toggle,
            run: function () {
                this.$anchor[0].click();
            },
        };
    };

    var openList = function () {
        return [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the Financial Accounting app",
                trigger:
                    '.o_app[data-menu-xmlid="ssi_financial_accounting.menu_root_financial_accounting"]',
            },
            openMenuSectionStep(
                "Open the Configuration menu",
                "ssi_financial_accounting.menu_financial_accounting_configuration"
            ),
            {
                content: "Open the Amortization Types menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_account_amortization.account_amortization_type_menu"]',
            },
            {
                content: "Amortization Types list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Amortization Types)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only.
                },
            },
        ];
    };

    // IK: docs/account_amortization_type/01-create.md
    tour.register(
        "ssi_account_amortization_account_amortization_type_create",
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
                content: "Fill in Name",
                trigger: ".o_field_widget[name='name']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR AMT Create",
            },
            {
                content: "Fill in Code",
                trigger: ".o_field_widget[name='code']",
                run: "text TOURAMT",
            },
            {
                content: "Select the Direction",
                trigger: "select.o_field_widget[name='direction']",
                run: "text Credit",
            },
            {
                content: "Type the journal_id",
                trigger: ".o_field_many2one[name='journal_id'] input",
                run: "text Prepaid Expense Amortization",
            },
            {
                content: "Pick the journal_id",
                trigger:
                    ".ui-autocomplete .ui-menu-item a:contains(Prepaid Expense Amortization)",
                in_modal: false,
            },
            {
                content: "Type the account_id",
                trigger: ".o_field_many2one[name='account_id'] input",
                run: "text XAMR01",
            },
            {
                content: "Pick the account_id",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(XAMR01)",
                in_modal: false,
            },
            {
                content: "Type the contra_account_id",
                trigger: ".o_field_many2one[name='contra_account_id'] input",
                run: "text XAMR03",
            },
            {
                content: "Pick the contra_account_id",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(XAMR03)",
                in_modal: false,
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
        ])
    );
});
