# Document your edge case here
- To get marks for this section you will need to explain to your tutor:
1) The edge case you identified
   **Edge Case Identified**: Handling invalid and out-of-bounds mark values. The spec mentions creating a student with an optional mark, but it doesn't specify how to handle cases where the mark provided is not an integer, or is outside the valid range of 0 to 100.
2) How you have accounted for this in your implementation
   **Implementation**: In `backend/app.py`, I implemented a `parse_mark` helper function that validates the mark. If a user provides a mark that is not a valid integer (e.g. a string) or if the integer is `< 0` or `> 100`, the function returns `None`. When creating or updating a student, if the mark is invalid, the backend immediately returns a `404` status with an error response `{"error": "Invalid mark"}` or `{"error": "Invalid student data"}` instead of trying to process bad data or crashing the database.