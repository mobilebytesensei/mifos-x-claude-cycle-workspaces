<!--
generated_by: /idea-feature-export (hand-authored 2026-12-19)
generated_at: 2026-12-19
feature_id: newloan
source: screens/newloan/api.yaml
-->

# Loan application -- API Contract

> Fineract field-officer gateway. Base `1.0/field/v1/`; basic auth; `Fineract-Platform-TenantId` header
> required on every call. Ground truth captured 2026-12-19 (scratchpad loan-template.json / product.json /
> datatables.json / checks.json).

| id | method | path | response | description |
|---|---|---|---|---|
| get_loan_products | GET | `1.0/field/v1/loanproducts` | `List<LoanProductOption>` | Loan products the officer can offer (id, name, currency, bounds). |
| get_loan_product | GET | `1.0/field/v1/loanproducts/{productId}` | `LoanProduct` | One product's config -- principal min/max/default, repayments, rate, interest/amortization defaults. |
| get_loan_template | GET | `1.0/field/v1/loans/template?clientId={c}&productId={p}&templateType=individual` | `LoanTemplate` | The (client, product) application template: term fields with min/max/default + every option list (repayment frequency, interest type, amortization, interest-calculation period, loan purpose), charges, currency. |
| get_loan_datatables | GET | `1.0/field/v1/datatables?apptable=m_loan` | `List<DataTable>` | The m_loan datatables, each with `columnHeaderData` (columnName, columnDisplayType, columnCode). |
| get_entity_datatable_checks | GET | `1.0/field/v1/entityDatatableChecks?offset=0&limit=-1` | `GetEntityDatatableChecksResponse` | Which m_loan datatables each product requires (product-scoped). A product shows only the datatables NOT scoped to another product. |
| calculate_loan_schedule | POST | `1.0/field/v1/loans?command=calculateLoanSchedule` | `LoanRepaymentSchedule` | Preview the repayment schedule for the entered terms (server-computed). Unavailable offline -- Review proceeds without it. |
| create_loan | POST | `1.0/field/v1/loans` | `GenericResponse` | Submit the application (terms + datatable entries). Queued when offline (`offlineWhenUnsent`) and sent on reconnect; the server computes the real schedule on creation. |

## Request bodies

- **calculate_loan_schedule / create_loan** share the loan payload: `clientId`, `productId`, `loanType: "individual"`,
  `principal`, `loanTermFrequency` + `loanTermFrequencyType`, `numberOfRepayments`, `repaymentEvery` +
  `repaymentFrequencyType`, `interestRatePerPeriod`, `amortizationType`, `interestType`,
  `interestCalculationPeriodType`, `transactionProcessingStrategyCode`, `loanPurposeId`, `expectedDisbursementDate`,
  `submittedOnDate`, `dateFormat`, `locale`, plus the datatable entries (`datatables[]`: `registeredTableName`,
  `data{}`) collected from the per-product datatable steps.

## Offline

All GET reads are Store5-cached (NETWORK_WITH_CACHE, Room SoT). `create_loan` is an offline-resilient write
(DraftSubmitHandler / MutationGateway, `offlineWhenUnsent`): offline it is persisted to the outbox and sent on
reconnect. `calculate_loan_schedule` is the only strictly-online call; the wizard proceeds past it offline.
