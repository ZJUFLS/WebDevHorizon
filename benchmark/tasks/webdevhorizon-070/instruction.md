Instructors should be able to create and refine competencies through a conversation with the course companion. As they chat, the companion proposes competencies and refines them based on the conversation, and the proposed competencies are previewed in the chat before anything is saved. Once the instructor is satisfied, they can save the previewed competencies to the course.

The preview-and-save flow must hold up when a refined proposal replaces an earlier one. Earlier proposals may stay visible in the chat, but they no longer offer a save action; only the most recent proposal can be saved. Saving it stores the refined version exactly once and never an earlier version.

It must also hold up when the chat is closed and opened again for the same course. The conversation comes back together with its previewed competencies, and the most recent proposal that has not been saved yet can still be saved from the reopened chat, with the same result as saving it before closing.

If a proposed competency has the same title as a competency that already exists in the course (ignoring letter case and leading or trailing spaces), the proposal is a change to that competency. Saving it updates the existing competency's description and taxonomy, and it must not create a second competency with that title.

Finally, if the server rejects the save (for example because the current user is not allowed to edit this course's competencies), the chat shows an error message, nothing is stored, and the proposal can still be saved. Once the problem is resolved, saving it again stores it exactly once.
