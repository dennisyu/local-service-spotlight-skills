# Renew the existing AWS session

![Dennis Yu teaching on the Affiliate World Dubai main stage](../../../docs/agent-setup/img/dennis-yu-affiliate-world-dubai.jpg)

Use this when an authorized AWS profile reports expired credentials, or the user
has completed console sign-in but the intended CLI/SDK still needs renewal.
Keep the existing authentication owner, account, principal, profile and scope.
Run any required pre-credential/proof gate before a service read.

1. Try the task's normal harmless identity read through its existing provider:
   `aws sts get-caller-identity --profile <existing-profile>` or the guarded SDK
   equivalent. Check the expected account/principal. A working result needs no
   login. AccessDenied, a wrong identity and expiration are different failures;
   a permission denial is not fixed by repeatedly signing in.
2. Prefer automatic refresh by the profile's existing provider. Preserve its
   supported cache; do not read cache files, print credential output, copy browser
   cookies, replace credentials manually or choose a different identity.
3. For an existing console-backed login profile, AWS CLI 2.32.0+ supports
   `aws login --profile <existing-profile>`. It can select an already-active
   console session and renew CLI access without another browser sign-in. Use the
   intended signed-in browser/profile through supported tools. Do not confuse
   this with `aws sso login`, which is for an already-configured IAM Identity
   Center profile. Do not create a new profile, install a tool or attach an IAM
   policy merely to force either method to work.
4. The login provider refreshes temporary credentials while its refresh token is
   valid; the overall service session is bounded, up to 12 hours. Re-running login
   for every operation defeats that reuse. Compatible SDKs can use the same login
   profile; older SDKs need the documented `credential_process` bridge. Keep any
   approved bridge's credential output between the provider and consumer, outside
   model context/logs. A console read alone does not verify SDK readiness.
5. After renewal, make one harmless read in the actual consuming CLI/SDK and
   record non-secret identity, time and result. Resume the preserved operation
   through its own guards. Keep any earlier failed/unknown command closed; do not
   replay it because authentication is restored.

If AWS actually presents fresh MFA/passkey or required user consent, leave that
step to the user and identify the real current prompt once. An expired callback
does not mean a subsequently completed console sign-in failed: check current
session reuse first. No new credentials, IAM/trust grant, longer session setting,
MFA change, replacement broker or background renewal job is supplied by this guide.

Official references, checked December 13, 2026:

- [AWS CLI console sign-in and session/provider sharing](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.html)
- [AWS CLI login command](https://docs.aws.amazon.com/cli/latest/reference/login/)
- [AWS SDK login credentials provider](https://docs.aws.amazon.com/sdkref/latest/guide/feature-login-credentials.html)
