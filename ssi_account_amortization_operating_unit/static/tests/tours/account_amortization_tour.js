/* Copyright 2026 OpenSynergy Indonesia
 * Copyright 2026 PT. Simetri Sinergi Indonesia
 * License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl). */
odoo.define(
    "ssi_account_amortization_operating_unit.account_amortization_tour",
    function (require) {
        "use strict";

        var tour = require("web_tour.tour");

        // A narrow navbar folds the last sections into the "+" dropdown, so
        // the step matches either the section or the overflow toggle.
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

        // IK: docs/account_amortization/01-create.md
        // (E1 delta, Additional Fields)
        tour.register(
            "ssi_account_amortization_operating_unit_account_amortization_field_ou",
            {
                test: true,
                url: "/web",
            },
            [
                // Base Flow 1: open the Amortizations menu.
                tour.stepUtils.showAppsMenuItem(),
                {
                    content: "Open the Financial Accounting app",
                    trigger:
                        '.o_app[data-menu-xmlid="ssi_financial_accounting.menu_root_financial_accounting"]',
                },
                openMenuSectionStep(
                    "Open the Periodic Processing menu",
                    "ssi_financial_accounting.menu_periodic_processing"
                ),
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

                // Base Flow 2: click Create.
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

                // Base Flow 3 to 6: type, source, date and amount.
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
                    run: "text 03/17/2024",
                },
                {
                    content: "Fill in Amount",
                    trigger: "input.o_field_widget[name='amount']",
                    run: "text 3000",
                },

                // Additional Field: Operating Unit (not the default one).
                {
                    content: "Type the Operating Unit",
                    trigger: ".o_field_many2one[name='operating_unit_id'] input",
                    run: "text B2B",
                },
                {
                    content: "Pick the Operating Unit",
                    trigger: ".ui-autocomplete .ui-menu-item a:contains(B2B)",
                    in_modal: false,
                },

                // Base Flow 7: schedule tab.
                {
                    content: "Open the Schedule tab",
                    trigger: ".nav-link:contains(Schedule)",
                },
                {
                    content: "Fill in Start Amortization",
                    trigger: ".o_field_widget[name='date_start'] input",
                    run: "text 04/01/2024",
                },
                {
                    content: "Fill in Period Number",
                    trigger: "input.o_field_widget[name='period_number']",
                    run: "text 3",
                },

                // Base Flow 9: save.
                {
                    content: "Save the record",
                    trigger: ".o_form_button_save",
                },
                {
                    content: "Record is saved with the Operating Unit",
                    trigger:
                        ".o_form_view.o_form_readonly .o_field_widget[name='operating_unit_id']:contains(B2B)",
                    run: function () {
                        // Assertion only.
                    },
                },

                // Post-Condition: the new record shows up in the list.
                {
                    content: "Back to the Amortizations list",
                    trigger:
                        ".o_control_panel .breadcrumb-item a:contains(Amortizations)",
                },
                {
                    content: "New amortization is in the list",
                    trigger: ".o_list_view .o_data_row:contains(03/17/2024)",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        );
    }
);
