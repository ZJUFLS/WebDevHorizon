Instructors need to keep rewriting FAQ text from the FAQ editor. Change the rewrite so the request returns the rewritten text directly in the response, rather than completing through a separate flow that delivered the result via asynchronous status updates.

Rewriting is a preview, not a save, and it stays behind course permissions.

Only course staff may rewrite: a tutor, editor, instructor or administrator of the course gets the rewritten text, while a student or any signed-in user without a staff role in that course is refused with 403 and no rewrite is attempted.

A rewrite never touches stored FAQ data. The stored question, answer and state stay as they were, the course's FAQ list reads back exactly the same entries after a rewrite, and repeated rewrites of the same text do not create or modify FAQs.

Every rewrite either returns the rewritten text with a 2xx response or fails with an error response; it never answers 2xx with blank rewritten text. Blank FAQ text is rejected with 400 without contacting the AI provider. If the provider fails or produces no text, the response is a server error and the stored FAQs are left unchanged.
