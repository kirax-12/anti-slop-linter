from anti_slop import lint
def test_flags_english():
    assert lint("Let's delve into this game-changer.")
def test_flags_indonesian():
    assert lint("Di era digital ini, semoga bermanfaat.")
def test_clean_text_passes():
    assert lint("The render took 40 seconds on a Ryzen 3.")==[]
