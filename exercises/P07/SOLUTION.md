# P07 solution
Reference answer, computed by the generator. Try the exercise first. Your reasoning may differ in wording; the numbers should match.

| Component | Direct | If it fails, affected |
|---|---:|---:|
| hosted_model_service | 2 | 4 |
| logging_store | 2 | 3 |
| reference_documents | 1 | 3 |
| classifier_model | 2 | 2 |
| identity_login | 2 | 2 |
| order_database | 2 | 2 |
| email_gateway | 1 | 1 |
| payment_provider | 1 | 1 |
| translation_service | 1 | 1 |
| order_form | 0 | 0 |
| staff_dashboard | 0 | 0 |
| support_inbox | 0 | 0 |

hosted_model_service has the widest reach (4 components affected). The translation service and the classifier both rely on the hosted model service, so two separate-looking features share one supplier risk. Safeguards: a tested fallback queue handled by people, and supplier questions about change notices and data handling. The file cannot show dependencies nobody recorded.
