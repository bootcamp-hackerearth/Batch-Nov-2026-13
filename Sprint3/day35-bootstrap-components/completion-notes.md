# W7D5 – Bootstrap 5 Components & Icons

## S3-T28 – Foundation / Learning
- Created Bootstrap 5 components and icons study notes.
- Studied responsive navbar and toggler.
- Learned cards, alerts, tables and modals.
- Studied Bootstrap Icons and JavaScript validation.
- Connected the concepts to MFG-CP-01.

## S3-T29 – Guided Hands-on
- Created a responsive Bootstrap navbar.
- Added four statistic cards.
- Added a dismissible success alert.
- Created a responsive student records table.
- Implemented an Add Student modal form.
- Implemented student addition using JavaScript.
- Implemented student deletion.
- Added Bootstrap Icons to buttons.
- Tested mobile navbar and responsive cards.
- Verified student addition and deletion.

## S3-T30 – MFG-CP-01 Project

### R-01 – BOM Cycle Validation
- Added JavaScript validation to reject a parent
  item used as its own child.
- Self-cycle validation test passed.

### R-02 – BOM Effectivity
- Added required Effective From validation.
- Added date-range validation.
- Invalid date-range test passed.
- Updated MRP engine effectivity comparison to use
  the parent's planned receipt week.
- Full effectivity scenario still requires verification.

### R-03 – Planned Order Quantity
- Added JavaScript validation for negative and
  fractional planned receipts.
- Detected the original fractional quantity of 67.1
  for item RM003.
- Updated backend lot-sizing calculations to produce
  whole-number planned receipts and respect MOQ.
- Completed an MRP run with 70 planned orders.

### R-04 – Scrap Percentage
- Added validation for scrap percentages between
  0 and 25.
- Invalid scrap percentage test passed.
- Added child quantity including scrap preview.
- Positive calculation example still requires verification.

## Files Updated
- Sprint3/day35-bootstrap-components/notes.md
- Sprint3/day35-bootstrap-components/components-demo.html
- sprint2_project/app/templates/bom.html
- sprint2_project/app/templates/mrp_run.html
- sprint2_project/app/services/mrp_engine.py

## Pending Verification
- Test negative planned receipt handling separately.
- Verify a valid scrap calculation example.
- Verify BOM effectivity using an actual MRP scenario.
- Test indirect BOM cycle rejection.

## Outcome
Bootstrap components and icons were implemented
in the guided exercise.

JavaScript validations and backend quantity
corrections were integrated into MFG-CP-01.