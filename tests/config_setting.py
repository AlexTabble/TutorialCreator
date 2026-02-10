import tutorialcreator as tc

meta = tc.select_tutorial()


meta.cfg.get_tutorial_header()

some_cfg = {
    'title' : 'some stupid header',
    'author' : 'some author',
    'univerity' : 'ufs'
}

meta.cfg.set_header(**some_cfg)

meta.cfg.get_tutorial_header()

