/** @odoo-module **/

import { registry } from "@web/core/registry";

import { Component, useState, onWillStart } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";
export class PeopleList extends Component {
    setup() {
        // Service để gọi ORM (database)
        this.orm = useService("orm");

        // State để lưu danh sách people
        this.state = useState({
            people: [],
        });

        // Khi component chuẩn bị hiển thị
        onWillStart(async () => {
            const records = await this.orm.searchRead(
                "people",
                [],
                ["name", "age", "gender", "day_of_birth", "phone_number", "email"]
            );

            this.state.people = records;
        });
    }
}

// Gắn template
PeopleList.template = "my_module.PeopleList";
registry.category("actions").add("people_list_action", PeopleList);