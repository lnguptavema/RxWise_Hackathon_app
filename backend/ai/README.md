# AI module

This module contains the Gemini-based prescription extraction service.

## Notes
- The service accepts raw OCR text as input.
- It returns structured JSON with medicine_name, dosage, frequency, duration, and notes.
- Retry logic and graceful fallback are implemented for robustness.
