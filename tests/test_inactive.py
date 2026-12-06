from types import SimpleNamespace

from holehe.core import get_functions, import_submodules, is_inactive

MODULES = import_submodules("holehe.modules")


def names(**kw):
    args = SimpleNamespace(only_modules=None, exclude_modules=None, nopasswordrecovery=False,
                           include_inactive=False)
    for k, v in kw.items():
        setattr(args, k, v)
    return {f.__name__ for f in get_functions(MODULES, args)}


def test_inactive_shops_are_skipped_by_default():
    active = names()
    assert "intratuin" not in active          # magento_nl package
    assert "vevor" not in active              # listed shop
    assert "zoover" in active and "tribalwars" in active and "kamer" in active


def test_include_inactive_runs_everything():
    assert names(include_inactive=True) >= {"intratuin", "vevor", "deloox", "zoover"}


def test_naming_an_inactive_module_in_only_runs_it():
    assert names(only_modules=["intratuin.nl,vevor"]) == {"intratuin", "vevor"}


def test_is_inactive_paths():
    assert is_inactive("holehe.modules.shopping.magento_nl.xenos")
    assert is_inactive("holehe.modules.shopping.ekoplaza")
    assert not is_inactive("holehe.modules.medias.zoover")
