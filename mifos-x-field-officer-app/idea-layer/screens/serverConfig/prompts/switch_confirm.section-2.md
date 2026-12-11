# serverConfig — switch_confirm state — section 2/3

> Composition fragment. Compose into the parent (switch_confirm.md). DESIGN.md is the contract.

## Composition (top → bottom, continued)
12. **outlined_text_field** (#address_field) — label: "Server address", placeholder: "https://fineract.example.org"
13. **outlined_text_field** (#tenant_field) — label: "Tenant ID"
14. **text_button** (#advanced_toggle) — label: "Advanced", on_click: { action: toggle_advanced, target: add_form }
15. **outlined_text_field** (#port_field) — label: "Port", visible_when: conditional (advanced) — hide unless this state's demo data shows it
16. **outlined_text_field** (#api_path_field) — label: "API path", visible_when: conditional (advanced) — hide unless this state's demo data shows it
17. **warning_card** (#http_warning) — text: "This address doesn't use https, so the connection isn't encrypted. Use it only […truncated]", action: "I understand", visible_when: conditional (address starts with http://) — hide unless this state's demo data shows it
18. **outlined_button** (#test_connection_button) — label: "Test connection", on_click: { action: test_connection, target: test_passed }
19. **button** (#save_server_button) — label: "Save", on_click: { action: save_server, target: content }
20. **text_button** (#cancel_button) — label: "Cancel", on_click: { action: dismiss, target: content }
21. **alert_dialog** (#switch_dialog) — title: "Switch to %1$s?", text: "You'll be signed out, then you can sign in on %1$s."
22. **button** (#confirm_switch_button) — label: "Sign out and switch", on_click: { action: confirm_switch, target: signin }
23. **button** (#open_sync_drafts_button) — label: "Open Sync & Drafts", on_click: { action: open_sync_drafts, target: syncanddrafts }
