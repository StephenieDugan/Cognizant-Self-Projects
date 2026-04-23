# Finance - Credit Card Bill Payment Test Scenarios and Test Cases

## 1. Objective
Validate the credit card bill payment feature for core business scenarios:
- On-time payment
- Minimum amount due
- Late fee application
- Payment failure

This test suite includes positive, negative, and boundary test coverage.

## 2. Scope
The test cases cover:
- Payment date validation against due date
- Payment amount rules (full amount, minimum due, over/under payment)
- Late fee calculation and posting
- Failure handling for card/bank payment errors
- User notifications and payment status updates

## 3. Assumptions
- Statement cycle is monthly.
- Due date is system-configured and stored in account timezone.
- Minimum amount due is calculated and shown in the billing summary.
- Late fee is charged when payment is not received by end-of-day on due date (unless grace rules are configured).
- Supported payment methods include bank transfer and debit card.
- Currency is INR unless otherwise specified.

## 4. Test Data Set
- Account ID: CC1001 (active credit card account)
- Billing cycle: 01-Mar-2026 to 31-Mar-2026
- Statement generated: 01-Apr-2026
- Total amount due: INR 12,500.00
- Minimum amount due: INR 1,250.00
- Due date: 15-Apr-2026 (23:59:59 local time)
- Configured late fee: INR 500.00
- Grace days: 0 (for baseline tests unless otherwise specified)

## 5. Scenario Matrix
| Scenario | Positive | Negative | Boundary |
|---|---|---|---|
| On-time payment | Yes | Yes | Yes |
| Minimum amount due | Yes | Yes | Yes |
| Late fee application | Yes | Yes | Yes |
| Payment failure | Yes (handled failure flow) | Yes | Yes |

## 6. Detailed Test Cases

### A. On-time Payment

| TC ID | Type | Title | Preconditions | Steps | Expected Result |
|---|---|---|---|---|---|
| CCBP-OT-001 | Positive | Pay full amount before due date | Active account; outstanding INR 12,500; due date 15-Apr-2026 | 1. Open bill payment page. 2. Enter amount INR 12,500 on 10-Apr-2026. 3. Confirm payment via valid method. | Payment succeeds; status = Paid; outstanding becomes INR 0; receipt generated; success notification sent. |
| CCBP-OT-002 | Positive | Pay full amount on due date | Same as above | 1. Submit INR 12,500 on 15-Apr-2026 at 10:00. | Payment accepted as on-time; no late fee; status = Paid. |
| CCBP-OT-003 | Boundary | Pay full amount exactly at due cut-off | Same as above | 1. Submit INR 12,500 at 15-Apr-2026 23:59:59. | Payment accepted as on-time based on configured cutoff; no late fee posted. |
| CCBP-OT-004 | Boundary | Payment submitted 1 second after due cut-off | Same as above | 1. Submit INR 12,500 at 16-Apr-2026 00:00:00. | Payment treated as late; late fee rule eligible; status not classified as on-time. |
| CCBP-OT-005 | Negative | Attempt payment with invalid payment method token | Same as above | 1. Enter amount INR 12,500. 2. Use expired/invalid token. 3. Submit. | Transaction fails; status = Failed; no deduction from outstanding; actionable error shown. |
| CCBP-OT-006 | Negative | Attempt on-time payment with zero amount | Same as above | 1. Enter INR 0. 2. Submit. | Validation error: amount must be greater than zero; no transaction created. |
| CCBP-OT-007 | Negative | Attempt on-time payment with negative amount | Same as above | 1. Enter INR -100. 2. Submit. | Validation error for invalid amount; no transaction created. |
| CCBP-OT-008 | Boundary | Overpayment by smallest currency unit | Same as above | 1. Enter INR 12,500.01. 2. Submit. | System behavior matches policy: either reject overpayment with clear message, or accept and credit excess INR 0.01; behavior logged and consistent. |

### B. Minimum Amount Due

| TC ID | Type | Title | Preconditions | Steps | Expected Result |
|---|---|---|---|---|---|
| CCBP-MD-001 | Positive | Pay exact minimum amount due before due date | Outstanding INR 12,500; minimum due INR 1,250 | 1. Enter INR 1,250 on 12-Apr-2026. 2. Submit with valid method. | Payment succeeds; no late fee; account remains active; remaining balance updated to INR 11,250 plus ongoing interest per policy. |
| CCBP-MD-002 | Positive | Pay more than minimum but less than full before due date | Same as above | 1. Enter INR 5,000 on 14-Apr-2026. 2. Submit. | Payment succeeds; no late fee; remaining balance updated accurately. |
| CCBP-MD-003 | Boundary | Pay amount exactly 1 paisa less than minimum due | Same as above | 1. Enter INR 1,249.99 before due date. 2. Submit. | Payment may process, but minimum due condition not satisfied; delinquency logic should trigger after due date per rules. |
| CCBP-MD-004 | Boundary | Pay amount exactly 1 paisa above minimum due | Same as above | 1. Enter INR 1,250.01 before due date. 2. Submit. | Minimum due condition satisfied; no minimum-due delinquency marker. |
| CCBP-MD-005 | Negative | Submit non-numeric amount | Same as above | 1. Enter alphabetic/special chars in amount field. 2. Submit. | Client/server validation blocks request; user sees format error. |
| CCBP-MD-006 | Negative | Submit amount with too many decimals | Same as above | 1. Enter INR 1250.999. 2. Submit. | Validation rejects invalid precision (more than 2 decimal places). |
| CCBP-MD-007 | Boundary | Multiple partial payments totaling exact minimum before due date | Same as above | 1. Pay INR 500 on 10-Apr. 2. Pay INR 750 on 15-Apr before cutoff. | Combined paid amount counts toward minimum due; minimum due met; no late fee. |
| CCBP-MD-008 | Negative | Multiple partial payments total just below minimum | Same as above | 1. Pay INR 500. 2. Pay INR 749.99 before due date. | Minimum due not met (short by INR 0.01); delinquency/late logic triggered per policy after due date. |

### C. Late Fee Application

| TC ID | Type | Title | Preconditions | Steps | Expected Result |
|---|---|---|---|---|---|
| CCBP-LF-001 | Positive | No payment made by due date, late fee applied | Outstanding INR 12,500; no successful payments by 15-Apr-2026 cutoff | 1. Run EOD/billing job after due date. | Late fee INR 500 posted once; new outstanding = INR 13,000 (excluding interest/tax components). |
| CCBP-LF-002 | Positive | Payment after due date includes fee in outstanding | Same as above with late fee posted | 1. On 16-Apr, view outstanding. 2. Make payment INR 13,000. | Amount reflects principal + late fee; payment clears total if fully paid; status updated correctly. |
| CCBP-LF-003 | Boundary | Payment timestamp exactly at due cut-off should not trigger late fee | No prior payments | 1. Submit minimum/full payment at 15-Apr 23:59:59. 2. Execute late-fee batch. | No late fee applied for that cycle. |
| CCBP-LF-004 | Boundary | Payment timestamp just after cut-off should trigger late fee | No prior payments | 1. Submit payment at 16-Apr 00:00:00. 2. Execute late-fee batch. | Late fee applied as per configuration. |
| CCBP-LF-005 | Negative | Late fee should not be duplicated in same cycle | Account already has late fee for cycle | 1. Re-run late fee batch job. | No duplicate late-fee line item for same cycle and condition. |
| CCBP-LF-006 | Negative | Waived late fee should not persist in payable total | Late fee posted then waived by authorized action | 1. Apply fee waiver. 2. Refresh outstanding and attempt payment. | Outstanding excludes waived fee; audit log records waiver. |
| CCBP-LF-007 | Boundary | Grace period configuration boundary | Configure grace days = 3 | 1. Pay on due date + 3 days at 23:59:59. 2. Run late fee logic. | No fee within grace boundary. |
| CCBP-LF-008 | Boundary | Grace period exceeded by 1 second | Configure grace days = 3 | 1. Pay on due date + 4 days at 00:00:00. 2. Run late fee logic. | Late fee applied once boundary exceeded. |

### D. Payment Failure

| TC ID | Type | Title | Preconditions | Steps | Expected Result |
|---|---|---|---|---|---|
| CCBP-PF-001 | Positive | Handle bank timeout failure gracefully | Outstanding exists; payment gateway available | 1. Initiate payment. 2. Simulate bank timeout response. | Status = Failed or Pending-Reversal per design; user informed; no double debit; retry option shown. |
| CCBP-PF-002 | Positive | Retry successful after first failure | One failed attempt exists | 1. Retry with same valid amount/method. | Second attempt succeeds; status history preserved; balance updated once. |
| CCBP-PF-003 | Negative | Card declined by issuer | Valid account, issuer returns decline code | 1. Attempt payment with declined card scenario. | Payment fails; decline reason displayed (generic-safe); no balance change. |
| CCBP-PF-004 | Negative | Duplicate submission from double-click | Valid amount and method | 1. Double-click Pay/Confirm rapidly. | Idempotency prevents duplicate transactions; at most one successful debit. |
| CCBP-PF-005 | Negative | Gateway returns unknown error code | Valid payment request | 1. Simulate unmapped gateway error code. | System maps to fallback error message; transaction marked failed/pending review; error logged with code. |
| CCBP-PF-006 | Boundary | Network drop after authorization before response | Valid payment flow | 1. Simulate disconnect post-authorization. 2. Trigger reconciliation job. | Final state reconciled correctly (success or reversal); no orphan/duplicate charge. |
| CCBP-PF-007 | Boundary | Maximum allowed retry count reached | Retry limit configured (example: 3) | 1. Trigger 3 consecutive failures. 2. Attempt 4th retry. | 4th attempt blocked per policy; user instructed to use alternate method or contact support. |
| CCBP-PF-008 | Boundary | Minimum allowed retry interval not met | Retry cooldown configured (example: 60 sec) | 1. Fail first attempt. 2. Retry within cooldown window. | Retry blocked with clear wait-time message. |

## 7. Non-Functional Checks (Recommended)
- Verify payment processing latency is within SLA.
- Verify audit logs capture request ID, response code, user ID, and timestamp.
- Verify notifications (SMS/email/app) are sent once and with correct template.
- Verify sensitive data masking in logs and UI.

## 8. Exit Criteria
- All Priority-1 and Priority-2 test cases pass.
- No open critical/high defects related to amount calculation, late fee logic, or payment status consistency.
- Reconciliation confirms no duplicate or missing financial postings.
