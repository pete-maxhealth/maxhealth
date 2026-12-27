"""Clip (18 Dec 2026): Paste a whole supermarket order page into Import (real ASDA order, address, order number, slot and card digits removed). Maria demo persona, male narrator. Out out_order_paste/c_order_paste.mp4"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import os
from clip_lib import run_clip
LINES = [
 "Shopped online? Fill your cupboards from the order page itself. Open Shopping, My Cupboards, and tap Import.",
 "Select the whole order page on the supermarket website, copy it, and paste it in. Headings, offers and prices are all in there, and the app ignores them.",
 "Tap Read it. Every food is listed with the quantity you bought. Six Peperami Firesticks, four double creams, five tins of tomatoes.",
 "Each line is checked against your own library. A food you have never had can be added as new, and its nutrition stays blank until you fill it from a barcode, a label or the AI. Nothing is guessed.",
 "Tap add, and your cupboards are filled and counted, ready to log from and to run down as you eat. One tap undoes the whole import. A real order, with the personal details removed. Not medical advice.",
]
TXT = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'order_asda_text.txt')).read()
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-shop', 0.8); h.tap("button:has-text('My cupboards')", 0.8)
    if h.page.locator("button:has-text('Turn cupboards')").count(): h.tap("button:has-text('Turn cupboards')", 1.0)
    h.tap('#view-shop button:has-text("Import")', 1.5)
def s1(h):
    h.page.evaluate("(t)=>{document.getElementById('mhOrdText').value=t;0}", TXT); h.wait(0.5)
    h.page.evaluate("var e=document.getElementById('mhOrdText');e.scrollTop=0;e.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(1.5)
    h.page.evaluate("var e=document.getElementById('mhOrdText');e.scrollTo({top:e.scrollHeight,behavior:'smooth'})"); h.wait(4.0)
def s2(h):
    h.tap("button:has-text('Read it')", 2.0)
    h.page.evaluate("window.scrollTo({top:0})"); h.wait(1.5)
    for y in (500, 1100, 1700): h.page.evaluate("window.scrollTo({top:%d,behavior:'smooth'})" % y); h.wait(2.2)
def s3(h):
    h.page.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); h.wait(2.0)
    h.page.evaluate("window.scrollTo({top:900,behavior:'smooth'})"); h.wait(3.0)
def s4(h):
    h.page.evaluate("var b=[...document.querySelectorAll('button')].find(b=>/^Add \\d+ items/.test(b.innerText.trim()));b&&b.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(1.5)
    h.tap("button:has-text('items to my cupboards')", 2.5)
    h.page.evaluate("window.scrollTo({top:0})"); h.wait(0.8); h.tap('#view-shop button:has-text("←")', 1.0); h.tap("button:has-text('My cupboards')", 3.0)
    h.page.evaluate("window.scrollTo({top:600,behavior:'smooth'})"); h.wait(2.5)
run_clip('order_paste', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=maria', trim_lead=True)
