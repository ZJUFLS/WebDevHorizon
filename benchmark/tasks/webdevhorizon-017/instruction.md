When an editor switches between edit, preview, and structure modes from the toolbar, their current query state needs to carry over. The URLs those toolbar actions generate should preserve the current request's GET parameters, replacing only the language parameter, so query state survives moving between editing, preview, and structure.

Toggling the structure board in the browser should keep the address bar in sync without appending duplicate or stale query strings.
