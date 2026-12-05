"""Clip (5 Dec 2026): "Try it first" box inside a tile's "?" help. Doris demo persona (sample data only). Taps only, nothing typed.
Output /home/claude/voice/clip/out_try_it_first/c_try_it_first.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Not sure what a card does? Tap the little question mark on it and the explanation opens.",
 "At the bottom of it there is a Try it first box. Tap it, and you get up to three ways in.",
 "Try it in the demo opens a sample person on exactly that screen, with a yellow Exit demo bar to bring your own data back untouched.",
 "Watch it on video plays the short clip for that card, and Read how it works opens the guide.",
 "Many cards have one, like Statistics here, and there is a link to all the videos on the channel. Sample data shown. Not medical advice.",
]
MARK = """(id)=>{const p=document.getElementById('help-'+id); if(!p) return false; const t=p.previousElementSibling; if(!t) return false; t.setAttribute('data-clip','q'); t.scrollIntoView({behavior:'smooth',block:'center'}); return true;}"""
OPEN_BOX = """()=>{const root=document.getElementById('help-statsintro'); const b=root&&root.querySelector('.mh-tryit span'); if(b) b.setAttribute('data-clip','box'); const e=root&&root.querySelector('.mh-tryit'); if(e) e.scrollIntoView({behavior:'smooth',block:'center'}); return !!b;}"""
def s0(h):
    h.tap('#maintab-insights', 1.0); h.tap('#insightstab-stats', 1.0)
    h.page.evaluate(MARK, 'statsintro'); h.wait(2.0)
    h.tap('[data-clip=q]', 2.5)
def s1(h):
    h.page.evaluate(OPEN_BOX); h.wait(1.5); h.tap('[data-clip=box]', 3.0)
def s2(h):
    h.page.evaluate("var e=document.querySelector('#help-statsintro .mh-tryit a');e&&e.style.setProperty('outline','3px solid #0ea875');"); h.wait(2.5)
    h.page.evaluate("window.scrollBy({top:140,behavior:'smooth'})"); h.wait(3.0)
def s3(h):
    h.page.evaluate("var a=document.querySelectorAll('#help-statsintro .mh-tryit a');a.forEach(x=>x.style.removeProperty('outline'));a[1]&&a[1].style.setProperty('outline','3px solid #0ea875');a[2]&&a[2].style.setProperty('outline','3px solid #0ea875');"); h.wait(3.0)
    h.page.evaluate("window.scrollBy({top:-140,behavior:'smooth'})"); h.wait(3.0)
def s4(h):
    h.page.evaluate("var a=document.querySelectorAll('#help-statsintro .mh-tryit a');a.forEach(x=>x.style.removeProperty('outline'));a[a.length-1]&&a[a.length-1].style.setProperty('outline','3px solid #0ea875');"); h.wait(3.0)
    h.page.evaluate("document.getElementById('maintab-insights').scrollIntoView({behavior:'smooth'})"); h.wait(3.0)
run_clip('try_it_first', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=doris')
