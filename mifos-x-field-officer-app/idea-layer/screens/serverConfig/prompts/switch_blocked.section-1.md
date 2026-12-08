# serverConfig — switch_blocked state — section 1/3

> Composition fragment. Compose into the parent (switch_blocked.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
1. **top_app_bar** (#top_app_bar) — title: "Server"
2. **section_header** (#demo_section_header) — text: "Try a demo", supporting: "Try the app with sample data. Shared with everyone — never enter real client information.", on_click: { action: toggle_demo_section }
3. **text** (#demo_last_updated) — text: "Updated %1$s"
4. **list_item** (#demo_instance_row) — content: "name, host · tenant, a 'Demo' badge, and the roles you can try as chips"
5. **assist_chip** (#try_as_role_chip) — label: "Try as %1$s", on_click: { action: try_as_role, target: signin }
6. **text_button** (#use_server_button) — label: "Use", visible_when: conditional (row is not the server in use) — hide unless this state's demo data shows it, on_click: { action: use_server, target: switch_confirm }
7. **section_header** (#own_section_header) — 1 items: "Banco Arin (staging)"
8. **list_item** (#own_server_row) — content: "name, host · tenant; Use (when not in use) and an overflow menu", trailing: ["use_server_button", "own_server_menu"] (render EXACTLY these 2, in this order — do not rename, reword, add or drop any), on_click: { action: use_own_server, target: switch_confirm }
9. **overflow_menu** (#own_server_menu) — items: [Edit, Delete, Delete] (render EXACTLY these, in this order — do not rename, add, or drop any)
10. **outlined_button** (#add_server_button) — label: "Add server", icon: "add", on_click: { action: open_add_form, target: add_form }
11. **outlined_text_field** (#name_field) — label: "Name"
12. **outlined_text_field** (#address_field) — label: "Server address", placeholder: "https://fineract.example.org"
