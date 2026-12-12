# Notifications service contract

- `POST /notifications`: customer_id, event, reference.
- `GET /notifications`: returns accepted events.
- Called by qodo-test-payments after a successful payment.
