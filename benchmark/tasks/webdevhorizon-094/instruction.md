Accounts should display the last 4 characters of the bank's own account identifier so users can tell apart two accounts a bank reports under the same name. Show this mask next to the account type in the accounts list, and append it to the account name in the account pickers.

Derive the mask from whatever identifier the provider exposes, stripping non-alphanumeric separators such as spaces and hyphens before taking the trailing 4 characters. On Enable Banking, prefer `account_id.iban`; if that is absent, fall back to `account_id.other.identification` or the `identification` of the first usable entry in `all_account_ids`. On Pluggy, use the account or card `number`, for both `BANK` and `CREDIT` accounts.

Never display the full identifier when fewer than 4 usable characters remain after stripping separators; in that case there is no mask at all. If the cleaned identifier has exactly 4 characters, use those 4 characters. For providers that expose no identifier at all, such as SimpleFIN, show no mask rather than a partial one.

The mask is provider-owned, so refresh it on every sync, and accounts created before this change should get their mask filled in on their next sync. Users must not be able to edit the mask, and refreshing the mask must leave any manual account rename unchanged.
