"""The queue tools on scratch rows, offline: what a lane does to a row, and what must survive it.

    ... -m review.selftest

Works in a temporary review/work with a database of its own scratch rows; reads no node (the checks' runs and the
dossier are stubbed) and writes nothing in the registry.
"""

import json
import sqlite3
import sys
import tempfile
from pathlib import Path

from . import refute as F
from . import rows as R
from . import sheet as T
from . import submit as S

ADDRESS = "0x" + "5e1f7e57" * 5
WHO = "reader-selftest"
CHECKS = [{"id": "src", "ref": "https://github.com/example/selftest/tree/" + "0" * 40, "says": "a scratch check"}]
REMOVAL = {"verdict": "not-affected", "disproof": {"text": "A scratch disproof, long enough for the draft's shape rules.", "checks": ["src"]},
           "questions": [], "checks": CHECKS}


def scratch() -> None:
    """A temporary work folder and database for every tool, so nothing here touches a reader's clone."""
    work = Path(tempfile.mkdtemp(prefix="review-selftest-"))
    R.WORK = S.WORK = work
    c = sqlite3.connect(work / "state.db")
    c.executescript(R.SCHEMA)
    c.close()
    S.dossier = F.dossier = lambda key: {"key": key, "scan": {}, **ROWS.get(key, {})}
    S.run_checks = F.run_checks = lambda draft, d: ([], [{"id": x["id"], "says": x.get("says"), "status": "ok", "found": "-"} for x in draft.get("checks") or []])
    S.validate = lambda *a: []
    S.verify.nf.verification = lambda a: (True, "Scratch")  # offline: what a source site says of an address


ROWS: dict = {}


def row(issue: str) -> str:
    """A scratch row of this reader, taken, with its folder."""
    key = f"{issue}|{ADDRESS}"
    r = {"key": key, "src": "triage", "issue": issue, "address": ADDRESS, "wave": 1, "ord": 10 ** 9 + len(ROWS), "old_sev": "LOW", "copies": 1}
    R.rows()[key] = r
    ROWS[key] = {"row": r, "facts": {"name": "Scratch", "verified": True, "proxy_of": None, "code_hash": "0x" + "00" * 32, "value_usd": 0,
                                    "upgradeable": "no", "admin": None}, "implementation": None, "use": {}}
    R.db().execute("INSERT INTO rows (key, src, issue, address, wave, ord, state, who) VALUES (?, ?, ?, ?, 1, ?, 'taken', ?)",
                   (key, "triage", issue, ADDRESS, r["ord"], WHO))
    S.out_dir(key).mkdir(parents=True)
    return key


def run(main, *argv: str) -> None:
    old, sys.argv = sys.argv, ["selftest", *argv]
    try:
        main()
    finally:
        sys.argv = old


def submit(key: str, draft: dict) -> None:
    """An author submits under a name of its own, not its reader's (README's loop)."""
    (S.out_dir(key) / "draft.json").write_text(json.dumps(draft))
    run(S.main, key, "--who", "a-selftest")


def answer(key: str, verdict: str) -> dict:
    ref = {"parts": [{"part": "disproof", "holds": verdict == "agree", "why": "read the scratch disproof and its check"}],
           "attempts": {k: {"result": "does-not-apply", "note": "a scratch row: nothing of this kind"} for k in F.REMOVAL},
           "verdict": verdict, "objections": [] if verdict == "agree" else ["disproof: a scratch objection"], "checks": []}
    (S.out_dir(key) / "refute.json").write_text(json.dumps(ref))
    run(F.main, key, "--who", "r-selftest")
    return ref


def settle(key: str, outcome: str, note: str = "") -> None:
    run(T.main, "settle", key, "--as", outcome, "--who", WHO, "--note", note)


def state(key: str) -> tuple:
    return R.db().execute("SELECT state, outcome FROM rows WHERE key = ?", (key,)).fetchone()


def settled_before_second_refuter():
    """A removal settled on its first refuter's agreement stays settled when its second refuter agrees (README, held/);
    a second refuter who disagrees sends it back to the reader."""
    for verdict, expected in (("agree", ("settled", "removed")), ("disagree", ("refuted", "removed"))):
        key = row(f"selftest-second-{verdict}")
        submit(key, REMOVAL)
        answer(key, "agree")
        settle(key, "removed")
        first = R.WORK / "refute1" / S.out_dir(key).name
        first.mkdir(parents=True)
        (S.out_dir(key) / "refute.json").rename(first / "refute.json")
        answer(key, verdict)
        assert state(key) == expected, f"second refuter {verdict}s after the settle: row is {state(key)}, expected {expected}"


def reopened_keeps_refutation():
    """Submitting a reopened row keeps its refuter's answer as refute-before-edit.json; after a redo it is stale and goes."""
    key = row("selftest-reopen")
    submit(key, REMOVAL)
    ref = answer(key, "agree")
    settle(key, "removed")
    T.reopen(key, WHO, "a scratch reopen")
    submit(key, dict(REMOVAL, disproof=dict(REMOVAL["disproof"], text=REMOVAL["disproof"]["text"] + " Corrected.")))
    kept = S.out_dir(key) / "refute-before-edit.json"
    assert kept.exists() and json.loads(kept.read_text()) == ref, "submit on a reopened row lost refute.json"
    settle(key, "removed", "the scratch correction resolves nothing the refuter raised")
    assert state(key) == ("settled", "removed"), state(key)
    key = row("selftest-redo")
    submit(key, REMOVAL)
    answer(key, "disagree")
    settle(key, "redo", "a scratch redo")
    submit(key, REMOVAL)
    assert not any((S.out_dir(key) / f).exists() for f in ("refute.json", "refute-before-edit.json")), "a redo's old refutation survived submit"


def finding_draft(issue: str, pattern: str, **extra) -> dict:
    text = lambda t: {"text": t, "checks": ["src"]}
    return {"verdict": "finding", "pattern": pattern, "issue": issue, "severity": "INFORMATIONAL",
            "impact": "liveness", "evidence_level": "source", "title": "A scratch signer must rotate before moving to code",
            "justification": text("A scratch justification."), "action": text("Rotate the scratch signer first."),
            "whose": {"value": "users", "checks": ["src"]}, "what": [text("A scratch sentence.")],
            "evidence": [text("[A scratch bullet](https://example.org/selftest).")], "mechanism": "A scratch mechanism, forty characters or more.",
            "ruled_out": [], "questions": [], "checks": CHECKS, **extra}


def submit_keeps_related():
    """A link made with review.file --link (the draft's `related`) is in the finding submit writes."""
    key = row("rotate-signer-before-migrating")
    submit(key, finding_draft("rotate-signer-before-migrating", "PQ-17", related=["selftest-other-card"]))
    finding = (S.out_dir(key) / "finding.md").read_text()
    assert "\nrelated: [selftest-other-card]\n" in finding, "submit did not write the draft's related on one line, where review.file edits it"


def submit_reads_verification_live():
    """`contract.code` follows what the source sites say now of the code that runs when the dossier's cached flag says
    false: an older dossier with no implementation block, a stale flag in an implementation block, a 7702 delegation
    (no proxy_of; the delegate in the implementation block), and an address whose own source was verified after the
    dossier was cached (#730). A cached true stands when no site answers (an outage), so a verified contract is never
    written as bytecode (#956)."""
    impl = "0x" + "1a2b3c4d" * 5
    old = S.verify.nf.verification
    try:
        for issue, shape in (("signer-upgrade-only", "no-block"), ("fixed-signer", "stale-block"), ("7702-own-key-only", "7702"),
                             ("signed-shortcut-lost", "own")):
            key = row(issue)
            facts = ROWS[key]["facts"]
            facts.update(verified=False, proxy_of=None if shape in ("own", "7702") else impl)
            if shape in ("stale-block", "7702"):
                ROWS[key]["implementation"] = {"address": impl, "facts": {"verified": False, "code_hash": "0x" + "00" * 32}}
            if shape == "7702":
                facts["delegation"] = impl
            target = ADDRESS if shape == "own" else impl
            S.verify.nf.verification = lambda a, t=target: (a == t, None)
            submit(key, finding_draft(issue, "PQ-17"))
            finding = (S.out_dir(key) / "finding.md").read_text()
            assert "\n  code: verified\n" in finding, f"{shape}: submit wrote a cached `verified: false` for code a source site verifies"
            assert f"{target}#code" in finding, f"{shape}: code_url does not point at the code that runs"
        key = row("wallets-fixed-signers")
        ROWS[key]["facts"].update(verified=True, proxy_of=None)
        S.verify.nf.verification = lambda a: (False, "")  # every source site down
        submit(key, finding_draft("wallets-fixed-signers", "PQ-17"))
        assert "\n  code: verified\n" in (S.out_dir(key) / "finding.md").read_text(), "an outage turned a cached verified contract into bytecode"
    finally:
        S.verify.nf.verification = old


def clean_leaves_no_pointer():
    """`rows.clean` (what `review.rows save` writes) leaves no private file name and no half-cut path, whatever the clone
    the note was written in (qu0b on #952: `review2/` forms kept their file name, or left "Held. md)")."""
    for note in ("Held for a private lead in review2/work/disclosures/x-lead.md.", "see review2/work/disclosures/abc-lead.md for it",
                 "Held for a private lead (review2/work/disclosures/y-lead.md).", "Held for the owner: see review/work/disclosures/a-lead.md (maintainer's clone)."):
        out = R.clean(note)
        assert "disclosures" not in out and "-lead.md" not in out and " md" not in out and "private" not in out, f"{note!r} -> {out!r}"


def submit_needs_the_row_held():
    """A row nobody holds is not authored: authored with no holder, it could never be claimed or settled (#818)."""
    key = row("signed-4337-gas-limits")
    R.db().execute("UPDATE rows SET state = 'todo', who = NULL WHERE key = ?", (key,))
    try:
        submit(key, finding_draft("signed-4337-gas-limits", "PQ-18"))
    except SystemExit as e:
        assert "take it first" in str(e), e
    else:
        raise AssertionError("submit authored a row nobody holds")
    assert state(key) == ("todo", None), state(key)


def covered_by_a_filed_card():
    """A row settles as covered by a card already filed for its address, by another lane or study, named by its id (#818)."""
    key = row("custody-wallets-fixed-signers")
    reg = Path(tempfile.mkdtemp(prefix="review-selftest-registry-"))
    (reg / "findings").mkdir()
    (reg / "findings" / "scratch-card.md").write_text(f"---\ncontract:\n  address: '{ADDRESS}'\n---\n")
    old, T.REGISTRY = T.REGISTRY, reg
    try:
        run(T.main, "settle", key, "--as", "covered", "--who", WHO, "--by", "scratch-card", "--note", "the filed card carries this fault")
    finally:
        T.REGISTRY = old
    assert state(key) == ("settled", "covered"), state(key)


def file_keeps_a_card_it_never_filed():
    """`review.file` never replaces a card the row did not file: a confirmed one, or one read at a later block (#900 over
    contract-42310a08's confirmed card); a candidate at the same or an earlier block, or the row's own card, may be filed."""
    from . import file as Fi
    card = Path(tempfile.mkdtemp(prefix="review-selftest-findings-")) / "scratch-card.md"
    key, c = "fixed-signer|" + ADDRESS, R.db()
    for status, block, expect in (("confirmed", 26438999, True), ("candidate", 26590000, True), ("candidate", 26438999, False)):
        card.write_text(f"---\nid: scratch-card\nstatus: {status}\nblock: {block}\n---\n")
        assert bool(Fi.overwrites(card, key, c, 26438999)) is expect, f"{status} at {block}: expected {'refused' if expect else 'allowed'}"
    card.write_text("---\nid: scratch-card\nstatus: confirmed\nblock: 26590000\n---\n")
    c.execute("INSERT INTO ledger VALUES (?, ?, ?, ?, ?, ?)", (key, "2026-12-10T00:00:00Z", WHO, "file", "kept", f"findings/{card.name}"))
    assert Fi.overwrites(card, key, c, 26438999) is None, "the row's own card, filed before, may be filed again"


def file_keeps_a_card_it_just_wrote():
    """A covered row whose old card has the name of the card that covers it, filed in the same run by a moved row of the
    same address, leaves that card in place (#1461: the run wrote ecdsavalidator-d9ab5096-signed-shortcut-lost.md, then
    the covered row deleted it)."""
    from . import file as Fi
    reg, who, c = Path(tempfile.mkdtemp(prefix="review-selftest-registry-")), "reader-selftest-file", R.db()
    (reg / "findings").mkdir()
    card = f"---\nid: {{}}\nstatus: candidate\nblock: 1\ncontract:\n  address: '{ADDRESS}'\n---\n"
    for fid in ("scratch-moved-from", "scratch-shared"):
        (reg / "findings" / f"{fid}.md").write_text(card.format(fid))
    for issue, outcome, old, reason in (("selftest-moved", "moved", "scratch-moved-from", None), ("selftest-covered", "covered", "scratch-shared", "by scratch-shared. scratch")):
        key = f"{issue}|{ADDRESS}"
        R.rows()[key] = {"key": key, "src": "finding", "issue": issue, "address": ADDRESS, "old_path": f"findings/{old}.md"}
        c.execute("INSERT INTO rows (key, src, issue, address, wave, ord, state, who, settled_at, outcome, reason) VALUES (?, 'finding', ?, ?, 1, 0, 'settled', ?, ?, ?, ?)",
                  (key, issue, ADDRESS, who, issue, outcome, reason))
        R.log(c, key, who, "settle", outcome)
        S.out_dir(key).mkdir(parents=True, exist_ok=True)
        (S.out_dir(key) / "draft.json").write_text("{}")
        (S.out_dir(key) / "verify.json").write_text('{"model": "scratch"}')
    stubs = {(Fi, "REGISTRY"): reg, (Fi, "WORK"): R.WORK, (Fi, "ready"): lambda *a: None, (R, "save"): lambda who: "saved",
             (S, "shape"): lambda draft: ([], {}), (S, "render"): lambda *a: ("scratch-shared", card.format("scratch-shared"), {"id": "scratch-shared", "block": 1}),
             (S, "card"): lambda head, text: text, (Fi.verify_card, "stamped"): lambda text, *a: text}
    saved = {k: getattr(*k) for k in stubs}
    try:
        for (m, name), v in stubs.items():
            setattr(m, name, v)
        run(Fi.main, "--who", who)
    finally:
        for (m, name), v in saved.items():
            setattr(m, name, v)
    assert (reg / "findings" / "scratch-shared.md").exists(), "the covered row deleted the card the moved row wrote in the same run"
    assert not (reg / "findings" / "scratch-moved-from.md").exists(), "the moved row's old card stayed"


def removal_by_recipe():
    """A removal recipe's row (stamped.json names one of review.sheet.REMOVERS) is settled removed on its disproof and a
    note, with no refuter, and review.file files it without one; a card recipe's stamp, or no note, settles nothing."""
    from . import file as Fi
    for recipe, note, expected in (("locked", "removed by the scratch recipe", ("settled", "removed")), ("locked", "", ("authored", None)),
                                   ("signer", "a card recipe's stamp", ("authored", None))):
        key = row(f"selftest-recipe-{recipe}-{bool(note)}")
        submit(key, REMOVAL)
        (S.out_dir(key) / "stamped.json").write_text(json.dumps({"recipe": recipe}))
        try:
            settle(key, "removed", note)
        except SystemExit:
            pass
        assert state(key) == expected, f"{recipe} stamp, note {note!r}: row is {state(key)}, expected {expected}"
    old, Fi.WORK = Fi.WORK, R.WORK
    try:
        assert Fi.ready(f"selftest-recipe-locked-True|{ADDRESS}", "removed", None, None) is None, "a recipe removal waits for refuters it never gets"
    finally:
        Fi.WORK = old


def copy_question():
    """A copy (review.rows copies) has no refuter: once its author's draft exists it settles as a question with a note,
    as it settles trusted or removed; with no draft or no note it settles nothing, and a row that is no copy still waits
    for its refuter."""
    for name, copy, draft, note, expected in (("copy", True, True, "Not settled here; released unsettled.", ("settled", "question")),
                                              ("copy-no-note", True, True, "", ("authored", None)),
                                              ("copy-no-draft", True, False, "a scratch note", ("taken", None)),
                                              ("not-a-copy", False, True, "a scratch note", ("authored", None))):
        key = row(f"selftest-question-{name}")
        if copy:
            R.rows()[key]["copy_of"] = "scratch-parent"
        if draft:
            submit(key, REMOVAL)
        try:
            settle(key, "question", note)
        except SystemExit:
            pass
        assert state(key) == expected, f"{name}: row is {state(key)}, expected {expected}"


def main():
    scratch()
    failed = []
    for test in (settled_before_second_refuter, reopened_keeps_refutation, submit_keeps_related, submit_reads_verification_live,
                 clean_leaves_no_pointer, submit_needs_the_row_held, covered_by_a_filed_card, file_keeps_a_card_it_never_filed,
                 file_keeps_a_card_it_just_wrote, removal_by_recipe, copy_question):
        try:
            test()
            print(f"ok    {test.__name__}")
        except (AssertionError, SystemExit) as e:
            failed.append(test.__name__)
            print(f"FAIL  {test.__name__}: {e}")
    if failed:
        sys.exit(f"review selftest: {len(failed)} failed")
    print("review selftest passed")


if __name__ == "__main__":
    main()
