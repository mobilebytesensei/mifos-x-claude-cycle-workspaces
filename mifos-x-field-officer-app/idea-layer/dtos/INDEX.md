# DTO registry — mifos-x-field-officer-app

> Auto-maintained by `/idea-data-dtos` (one row per DTO, alphabetical).

| name | version | origin | consumer_count | tier |
|------|:-------:|--------|:--------------:|------|
| AppUser | 1.0 | screens/profile/api.yaml#get_user | 2 | response |
| BatchRequest | 1.0 | screens/offlineSync/api.yaml#batch_reads | 2 | request |
| BatchResponse | 1.0 | screens/offlineSync/api.yaml#batch_reads | 2 | response |
| ChangePasswordRequest | 1.0 | screens/profile/api.yaml#change_password | 1 | request |
| Document | 1.0 | screens/documents/api.yaml#list_documents | 1 | response |
| DocumentUpload | 1.0 | screens/documents/api.yaml#upload_document | 1 | request |
| OwnServer | 1.0 | screens/serverConfig/api.yaml#saveOwnServer | 1 | entity |
| PostAuthenticationRequest | 1.0 | screens/signin/api.yaml | 2 | request |
| PostAuthenticationResponse | 1.0 | screens/signin/api.yaml | 2 | response |
| RemoteServerInstanceDto | 1.0 | screens/serverConfig/api.yaml#listDemoInstances | 1 | response |
| Role | 1.0 | dtos/PostAuthenticationResponse.yaml#roles | 1 | nested |
| ServerProbeResult | 1.0 | screens/serverConfig/api.yaml#testConnection | 1 | response |
| UserData | 1.1.0 | screens/appLock/ui.yaml#persistence.required_extension | 1 | preferences |
| StaffRef | 1.0.0 | dtos/AppUser.yaml#staff | 2 | nested |
| RemoteDemoAccountDto | 1.0.0 | dtos/RemoteServerInstanceDto.yaml#demoAccounts | 1 | nested |
| Page | 1.0.0 | screens/{clientList,groupList,centerList}/api.yaml (Page<T>) | 3 | envelope |
| Client | 1.0.0 | screens/clientList/api.yaml#list_clients | 1 | response |
| Group | 1.0.0 | screens/groupList/api.yaml | 1 | response |
| Center | 1.0.0 | screens/centerList/api.yaml | 1 | response |
| CodeValue | 1.0.0 | Client/Group/Center#status, Client#legalForm | 3 | nested |
| IdName | 1.0.0 | Client#gender/clientType/clientClassification | 1 | nested |
| Timeline | 1.0.0 | Client/Group/Center#timeline | 3 | nested |

All files migrated 2026-12-08 to the canonical schema `core/schemas/dtos/dto.schema.json` (15/15 VALID via
`idea-sibling-schema-validate.ts dto`); narrative notes kept as YAML comments in each file.
