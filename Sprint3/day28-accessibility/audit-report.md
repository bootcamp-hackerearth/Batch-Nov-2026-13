# W6D3 – Accessibility Audit Report

## Project: MFG-CP-01 (MRP System)

### 1. Keyboard Navigation Testing

- Tested navigation using Tab and Shift + Tab.
- Confirmed navigation links can be accessed using the keyboard.
- Confirmed the Planning Horizon input is keyboard accessible.
- Confirmed the Run MRP button can be activated using Enter.
- Added visible yellow focus indicators.

**Result:** Passed.

### 2. HTML5 Form Validation

- Tested planning horizon value 0.
- Tested planning horizon value 27.
- Tested valid planning horizon value 12.
- Browser validation correctly rejected values outside the permitted range.

**Result:** Passed.

### 3. Lighthouse Accessibility Audit

- Page tested: MRP Run.
- Device: Mobile.
- Accessibility score: 100/100.

**Result:** Passed.

### 4. Improvements Implemented

- Added proper input labels.
- Added `aria-describedby` for input help text.
- Added `aria-live` for status announcements.
- Added keyboard focus indicators.
- Added accessible table headers.
- Improved responsive navigation.

### 5. Conclusion

The MRP Run page was improved with HTML accessibility features and HTML5 validation. Keyboard navigation and form submission were tested successfully.