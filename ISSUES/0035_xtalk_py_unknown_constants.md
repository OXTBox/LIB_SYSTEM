# 0035 xtalk_py: LiveCode constants the Python engine may not know (28 Nov 2026)

**Status**: fixed 22 Dec (xtalk_py python-tickets)

**What we saw:** measuring reserved words (x1-19), LiveCode 9.6.3 refuses 49 words as a `repeat` variable: its
constant set. 19 are not in the parser's `CONSTANTS`: arrow busy clock cross done down end endoffile hand help ibeam
infinity left none plus right scrollbarfactor up watch (cursor names, `infinity`, `endoffile`, `scrollbarfactor`...).

**Next:** measure what each reads as in LiveCode (`put arrow`, `put infinity`, `put scrollbarfactor`...), compare with
the Python engine (interp + fast mode), add the missing ones as constants with a test_measured case.

**Log**
- 28 Nov 2026 late: found during x1-19 (Opus). Table: xtalk_py/data/lc_dictionary/reserved_words.tsv.
- 22 Dec 2026 (tg-07): All 19 measured. 14 are values (hand 28, none 0, infinity inf ...), 5 read as their own word (done down left right up). The texts inf / infinity / nan are numbers. In 946 scripts only cursor settings changed. tests/test_measured.py.
