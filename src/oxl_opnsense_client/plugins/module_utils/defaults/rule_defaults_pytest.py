def test_categories_is_exposed():
    from plugins.module_utils.defaults.rule import \
        RULE_MOD_ARGS

    assert 'categories' in RULE_MOD_ARGS
    assert RULE_MOD_ARGS['categories']['type'] == 'list'
