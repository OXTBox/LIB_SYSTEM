# 0035 xtalk_py: LiveCode constants the Python engine may not know (28 Nov 2026)

**Status:** open (not checked)

**What we saw:** measuring reserved words (x1-19), LiveCode 9.6.3 refuses 49 words as a `repeat` variable: its
constant set. 19 are not in the parser's `CONSTANTS`: arrow busy clock cross done down end endoffile hand help ibeam
infinity left none plus right scrollbarfactor up watch (cursor names, `infinity`, `endoffile`, `scrollbarfactor`...).

**Next:** measure what each reads as in LiveCode (`put arrow`, `put infinity`, `put scrollbarfactor`...), compare with
the Python engine (interp + fast mode), add the missing ones as constants with a test_measured case.

**Log**
- 28 Nov 2026 late: found during x1-19 (Opus). Table: xtalk_py/data/lc_dictionary/reserved_words.tsv.
