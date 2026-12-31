We need per-client rate limiting on the API, authentication, and sensitive request surfaces. Requests to the v1, v2, and v2-beta API routes, the tRPC HTTP route, the AI route, and the file upload endpoints should be limited per client IP. Once a client goes over the limit, respond with 429 Too Many Requests and include `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`, and `Retry-After` headers.

The authentication flows need the same treatment: login, signup, forgot password, reset password, email verification, resending the verification email, and passkey authorization should be limited per IP and, where it applies, per email or token, rejecting further attempts with a 429 response carrying those rate limit headers. Signup must apply both an IP limit and an email limit, so attempts for the same email from different IPs share the email limit. Requesting a two-factor access email for a document and linking an organisation account should also be limited, returning a too-many-requests error with the rate limit and `Retry-After` headers when the limit is exceeded.

Limits must apply consistently across all application instances without relying on sticky sessions. If a rate-limit check is unavailable or fails, allow the request through rather than blocking it.

Expose a dangerous bypass environment variable that, when set to true, disables all rate limiting for the deployment.

Rate-limit records older than 24 hours must be deleted automatically by a cleanup job scheduled every 15 minutes.

A refused request must never be carried out. When throttling rejects a signup or an email-sending authentication request, no account is created and no email is sent; the refused attempt leaves exactly the effect of not having been made.

Client and identity budgets are independent. Once an email or token has used up its budget, other identities used from the same client address keep working normally; the same identity shares one budget across every client address it is used from; and any refusal reports the budget that was actually exhausted, including its remaining count.

The bypass switch turns off throttling and nothing else. While it is on, no request is rejected as too many requests, yet credentials, authentication requirements and input validation behave exactly as they do when throttling is active.

Someone who has been throttled while signing in should be told when they can try again instead of seeing a generic failure. When the sign-in endpoint answers 429, the sign-in form must use the `Retry-After` header: it shows a “Too many sign-in attempts” notification whose description reads “Please try again in N seconds.”, and the Sign In button stays disabled until those seconds have passed. If the response carries no usable `Retry-After`, the same notification says “Please try again later.” and the button is not locked. A 429 must never be reported as wrong credentials, an unverified account, or an unknown error, and it must not open the two-factor dialog.
