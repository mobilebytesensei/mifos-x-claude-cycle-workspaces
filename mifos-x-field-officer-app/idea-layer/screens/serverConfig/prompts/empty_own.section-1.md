# serverConfig — empty_own state — section 1/3

> Composition fragment. Compose into the parent (empty_own.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
1. **top_app_bar** (#top_app_bar) — title: "Server"
2. **card** (#in_use_card) — content: "server name, host · tenant, an 'In use' chip; when signed in, 'Signed in as '"
3. **section_header** (#demo_section_header) — text: "Try a demo", supporting: "Try the app with sample data. Shared with everyone — never enter real client information.", on_click: { action: toggle_demo_section }
4. **text** (#demo_last_updated) — text: "Updated %1$s"
5. **list_item** (#demo_instance_row) — content: "name, host · tenant, a 'Demo' badge, and the roles you can try as chips"
6. **assist_chip** (#try_as_role_chip) — label: "Try as %1$s", on_click: { action: try_as_role, target: signin }
7. **text_button** (#use_server_button) — label: "Use", visible_when: conditional (row is not the server in use) — hide unless this state's demo data shows it, on_click: { action: use_server, target: switch_confirm }
8. **section_header** (#own_section_header) — text: "Your servers"
9. **list_item** (#own_server_row) — content: "name, host · tenant; Use (when not in use) and an overflow menu", trailing: ["use_server_button", "own_server_menu"] (render EXACTLY these 2, in this order — do not rename, reword, add or drop any), on_click: { action: use_own_server, target: switch_confirm }
10. **overflow_menu** (#own_server_menu) — items: [Edit, Delete, Delete] (render EXACTLY these, in this order — do not rename, add, or drop any)
11. **image** (#own_empty_illustration)
12. **text_block** (#own_empty_text) — title: "No servers of your own yet", text: "Add your institution's Mifos X server to use it on this device."
