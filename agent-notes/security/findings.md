# LearnVerse security findings (Agent 3 – Backend Security)

One line per finding. Status: open / done YYYY-MM-DD. Never duplicate an ID; update the line instead.
This list is not proof the app is secure — it is what has been reviewed so far.

- S-001 | High | open | Session tokens never expire: AppUser.token stays valid until logout or next login (AuthService.requireUser), so a stolen/leaked token works forever. Fix: add nullable token_expires_at, expire after idle/absolute limit, treat NULL as "issued before upgrade" with a grace period.
- S-002 | High | open | No brute-force protection or rate limiting on POST /api/auth/login and /api/auth/register (unlimited password guessing, mass account creation). Fix: per-IP + per-username limiter in the backend (X-Real-IP from frontend nginx) and/or limit_req in frontend/nginx.conf.
- S-003 | Medium | open | Password hashing is salted SHA-256 x50,000 (AuthService.hash): fast on GPUs compared with BCrypt/Argon2. Fix: spring-security-crypto BCrypt/Argon2, upgrade each user's hash on next successful login (passwordHash column is length 100 – BCrypt fits; keep salt column, nullable not needed since it is filled for old users).
- S-004 | Medium | open | No security headers in frontend/nginx.conf: missing Content-Security-Policy, X-Content-Type-Options nosniff, Referrer-Policy, frame-ancestors / X-Frame-Options (clickjacking, MIME sniffing). HSTS is the outer server Nginx's job.
- S-005 | Medium | open | Session tokens stored in plain text in app_users.token: anyone who reads the DB (backup, SQL access) can log in as every user with a live session. Fix: store SHA-256 of the token, look up by hash (do together with S-001).
- S-006 | Medium | open | Dependencies: Spring Boot 3.3.5 (Nov 2024) and its bundled Tomcat/Spring Framework are past open-source support; advisories have been published for these lines since. Fix: move to a supported Boot 3.x release and re-run tests; verify exact CVEs on OSV/GitHub advisories (not yet checked from this workspace – no network).
- S-007 | Low | open | Weak password policy: minimum length 4 (Dtos.AuthRequest). Suggest min 8 for new registrations only (do not lock out existing users at login).
- S-008 | Low | open | Username enumeration by timing: login skips hashing when the username does not exist, so responses for unknown users are faster. Fix: hash against a dummy value when user is missing.
- S-009 | Low | open | Frontend container (nginx:1.27-alpine) runs nginx master as root and image tag is not pinned to a patch/digest; backend runtime already uses non-root user 1001. Consider nginx-unprivileged or pinned digest.
- S-010 | Low | open | MySQL healthcheck in deploy/docker-compose.yml passes the root password on the command line (-p${DB_ROOT_PASSWORD}), visible via docker inspect / process list on the server. Consider MYSQL_PWD env or a healthcheck without root.
- S-011 | Low | open | application-dev.properties enables the H2 web console (dev profile only; make sure the dev profile is never used on the server).
