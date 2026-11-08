# CE-1 relay record, 2026-10-19

Produced in cloud session [session id] (the "Riemann contrarian session"), relayed by the user (downloaded
from that session and placed at ce1/incoming/2026-10-19/); bb did not see it produced. KT-CE1 v2 (PLAN.md Add.1-3).

- ce1_text.tgz  md5 536e45a8a1af6cf833a68bff9fcfa958 (260551 bytes): lead's relay_intake.py OK, 46 files match the header's
  MANIFEST.md5; tree at relay/2026-10-19/ce1_text/.
- ce1_relay.tgz md5 138deb2b13727d99d833a3f04fb20994 (9182296 bytes): 64 members, none unsafe; 61 entries match its own
  MANIFEST.md5, 0 missing / mismatched / unlisted; tree at relay/2026-10-19-full/ce1_relay/. Files common to both bundles are
  byte-identical.
- Header as received: incoming/2026-10-19/header.txt (claims C3 CERTIFIED for 20000 zeros, g_a < t <= g_b,
  a = 12363153437130, b = 12363153457130; to be checked by bb).
- User confirmations (2026-10-19, in the lead's session): both tarball md5s match the contrarian session's own transcript
  (Add.3 (iv)); the session's repository shows nothing pushed by it (Add.1 §B).
- Status: RECEIVED, intake-checked by the lead. NOT reviewed, NOT recorded as a result. Next: bb's intake (harness FREEZE_v1
  f365c7d0) and KT-CE1 item 5.

Note 1 (2026-10-19, lead; found by bb): relay_intake.py saved the decoded TEXT tarball as relay/2026-10-19/ce1_relay.tgz (md5
536e45a8). It is renamed relay/2026-10-19/ce1_text.tgz. The full relay tarball (138deb2b) is only at
incoming/2026-10-19/ce1_relay.tgz. The intake tool now names its copy by the input filename. Pre-note copy:
../out/RELAY_RECORD_pre_note1.md (a4dd8ab0).

Note 2 (2026-10-19, lead): follow-up relay ce1_followup_odlyzko.tgz, md5 caa927dda0c03953f6966783822ae299 (347213 bytes), placed
by the user at incoming/2026-10-19/ (downloaded from the cloud session). 10 members, none unsafe; all 8 MANIFEST entries match the
md5s in the contrarian's message, none unlisted; tree at relay/2026-10-19-odlyzko/ce1_followup_odlyzko/. window.py and
verify_window.py are byte-identical to the main bundle's. Claim (unreviewed): new window cal_odl (Gram 1999000-2001000,
t ≈ 1.13·10^6) CERTIFIED, and Odlyzko's zeros6 (via SageMath, sha256 8919f019…; table not included) agrees with 3998 zeros of
cal_odl and cal_low. Pre-note copy: ../out/RELAY_RECORD_pre_note2.md (c76a6575).

Note 3 (2026-10-19, lead; on bb's G1): user confirmations for the follow-up relay, given in the lead's session: the md5 of
ce1_followup_odlyzko.tgz in the contrarian session's own transcript is caa927dda0c03953f6966783822ae299 (Add.3 (iv)); and that
session's repository still shows nothing pushed by it since the previous check (Add.1 §B). Pre-note copy:
../out/RELAY_RECORD_pre_note3.md (54d1b3dc).
