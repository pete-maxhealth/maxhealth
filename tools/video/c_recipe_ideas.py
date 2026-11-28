"""Clip (batch C, 28 Nov 2026): Recipe ideas: ask for any recipe, surprise me, or a recipe from what is in your cupboards. Carol demo persona (sample data only). The AI answer is the app's own on-device demo answer.
Output /home/claude/voice/clip/out_recipe_ideas/c_recipe_ideas.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Stuck for dinner? In Library, tap Try Something New. Ask for any recipe in your own words, or pick a surprise.",
 "Surprise Savoury gives you one made from foods you already have, and one new idea with the web as inspiration. Or ask it to suggest a recipe from what is in your cupboards.",
 "The recipe arrives with ingredients, amounts and a method, matched to your own library where it can, and checked against your targets.",
 "Like it? Save it to your library, and change anything first. A photo of a handwritten recipe or a whiteboard can become a recipe too, and you can ask for a recipe by voice. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-library', 1.0); h.tap('button:has-text("Try something new")', 1.5)
def s1(h):
    h.tap('#recipeDiscoverModal button:has-text("Surprise savoury")', 1.2); h.wait(5.0)
def s2(h):
    h.wait(3.0); h.tap('button:has-text("Create Recipe from this") >> nth=-1', 3.0)
def s3(h):
    h.page.evaluate("var m=document.querySelector('#recipeBuilderModal > div');m&&m.scrollTo({top:500,behavior:'smooth'})"); h.wait(5.0)
run_clip('recipe_ideas', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=carol')
