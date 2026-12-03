"""Shared helper for the grouped Settings clips: find a setting with the search, tap the result, and let it sit."""
def go(h, key, word, dwell=4.0):
    h.page.evaluate("window.scrollTo({top:0,behavior:'instant'})"); h.wait(0.4)
    h.tap('[onclick*="openSiteSearch"]', 1.0)
    h.page.keyboard.type(word, delay=180); h.wait(1.6)
    sel = '[onclick*="siteSearchOpenSettings(\'%s\'"]' % key
    if h.page.locator(sel).count() == 0: sel = '[onclick*="siteSearchOpenSettings"]'
    h.tap(sel + ' >> nth=0', 1.5)
    h.wait(dwell)
