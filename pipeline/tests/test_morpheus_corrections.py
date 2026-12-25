"""Wrong case labels in the Morpheus table, put right from LSJ and Smyth
(drama_pipeline/morpheus_corrections.yaml)."""

import pytest

from drama_pipeline import stage4_morphology, stage6_search


def _scan(tmp_path, line, fold=None):
    path = tmp_path / "greek-analyses.txt"
    path.write_text(line + "\n", encoding="utf-8")
    key = line.split("\t")[0]
    found, folded = stage4_morphology.scan_analyses(path, {key}, fold)
    return found[key], folded


def test_oidipou_is_genitive_and_vocative_never_neuter(tmp_path):
    line = "*oi)di/pou\t{69162633 9 *oi)di/pous\tOedipus\tneut nom/voc/acc sg}"
    found, folded = _scan(tmp_path, line, {"oidipou"})
    assert [a["parse"] for a in found] == ["masc gen sg", "masc voc sg"]
    assert {a["lemma"] for a in found} == {"*oi)di/pous"}
    # An all-capitals token takes the same readings.
    assert [a["parse"] for a in folded["oidipou"]] == ["masc gen sg", "masc voc sg"]


def test_only_the_named_reading_changes(tmp_path):
    line = ("tufw=\t{104475735 9 tu/fw\traise a smoke\taor subj pass 1st sg (attic epic doric)}"
            "{104482080 9 tu_fw=,tufw/s\tTyphoëus\tmasc dat sg}")
    found, _ = _scan(tmp_path, line)
    assert [a["parse"] for a in found] == ["aor subj pass 1st sg (attic epic doric)", "masc gen sg"]


def test_an_empty_list_drops_the_reading(tmp_path):
    line = ("*dh/mhtr'\t{22292043 9 *dh/mhtra,*dhmh/thr\tDemeter\tfem nom/voc sg}"
            "{22292043 9 *dh/mhtrai,*dhmh/thr\tDemeter\tfem nom/voc pl}")
    found, _ = _scan(tmp_path, line)
    assert [a["parse"] for a in found] == ["fem acc sg"]


def test_an_uncorrected_word_is_untouched(tmp_path):
    found, _ = _scan(tmp_path, "*zeu/s\t{2 9 *zeu/s\tZeus\tmasc nom sg}")
    assert [a["parse"] for a in found] == ["masc nom sg"]


def test_a_correction_the_table_no_longer_needs_fails(tmp_path):
    with pytest.raises(ValueError, match="oi\\)di/pou"):
        _scan(tmp_path, "*oi)di/pou\t{69162633 9 *oi)di/pous\tOedipus\tmasc gen sg}")


def test_every_correction_is_a_label_search_knows():
    for key, readings in stage4_morphology.corrections().items():
        for old, new in readings.items():
            assert old not in new, key
            for parse in new:
                # Search skips a label it does not know without a word.
                assert stage6_search.parse_reading(parse).get("case"), (key, parse)
