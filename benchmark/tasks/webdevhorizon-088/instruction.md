Let people create a document immediately before, after or inside the current document. In the document menu, offer the permitted actions as “Before”, “After” and “Nested” under “New document”.

Offer “Before” and “After” for collections in manual index order. At the top level, these actions require permission to create documents in the collection. For a nested document they require permission to create children under its parent. “Nested” requires permission to create a child under the current document and works with any collection sort order. When no creation action is available, hide the submenu and preserve unrelated menu actions such as Star.

`/doc/new` accepts a non-negative integer `index` in the query string. A missing or invalid index, including a negative or nonnumeric value, falls back to zero or the ordinary omitted-index behavior.

`POST /api/documents.create` accepts an optional non-negative integer `index` and returns HTTP 400 for negative or fractional values. A published document is inserted at the requested sibling position within its collection or parent. An index beyond the final sibling appends the document. A draft stays out of the collection’s document tree even when a position is supplied.
