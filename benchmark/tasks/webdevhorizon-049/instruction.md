Add an "Allow insecure requests" option to the OAuth authentication settings that administrators can toggle. It should be off by default, and while it's off, OAuth provider discovery over an insecure connection should fail with a server error unless an administrator turns it on.

When upgrading existing installations whose configured OAuth issuer URL uses plain HTTP, enable this option automatically so their OAuth login keeps working.

The scheme check is case-insensitive and happens before any request is sent: an issuer URL whose scheme is `http` in any letter case (such as `HTTP://`) is an insecure connection, and with the option off the server rejects it with an error and does not contact that host. With the option on, discovery of such an issuer proceeds as before. An issuer URL that uses `https` is a secure connection, so discovery proceeds whether or not the option is on.

The option only applies to a plain HTTP issuer. Whenever the saved configuration is read, an empty issuer URL, or an issuer URL that does not use the `http` scheme, is reported with "Allow insecure requests" off, even if the stored value says otherwise. A stored plain HTTP issuer keeps the saved value.

The automatic upgrade matches the issuer scheme case-insensitively. An existing installation whose saved issuer URL begins with `http://` in any letter case gets the option turned on; an installation whose issuer uses `https` is left unchanged.
