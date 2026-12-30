"""Narration voices for the demo clips (24 Nov 2026, Pete's choice).

Persona (the person talking to the app) = Gemini voice Achird. Narrator = one of Kore, Sulafat, Vindemiatrix,
picked per clip from the clip name, so a clip never changes voice mid-way and a rebuild never changes it either.
Gemini audio is made on Pete's phone (this sandbox cannot reach Google): tools/video/gemini_narration_make.py
writes <key>.wav files into a folder; put that folder at CACHE (or set MH_NARR_CACHE). Any line with no cached
file falls back to Piper (Alba / Alan), so a clip always builds.

    synth(clip, role, text, path)   role 'alba' = narrator, 'alan' = persona (the old Piper names are kept)
"""
import subprocess, hashlib, os, shutil, wave

CACHE = os.environ.get('MH_NARR_CACHE', '/home/claude/voice/gemini')
NARRATORS = ['Kore', 'Sulafat', 'Vindemiatrix']
PERSONA = 'Achird'
PERSONA_GAIN = 0.68          # NOT applied here: the clip mixers already mix the persona at this level (Pete, 5 Nov: 65-70%)
DEVICE_VOICE = 'Schedar'     # 22 Dec 2026 (Pete): the app's own spoken replies (Cook Mode reading a step, 'Scaled to 4 servings.') get a plain Gemini voice, not heard anywhere else, when the Piper Alba config is missing
STYLE = {
    'device': 'Say the following in a plain, flat, neutral British English voice, like a phone\'s built-in text-to-speech reading out text, at a steady pace and with no emotion: ',
    'narrator': 'Say the following in a warm, friendly, natural British English accent, as a woman from southern England would speak it, at an unhurried pace: ',
    'persona': 'Say the following in a natural British English accent, as a man from southern England would speak it, clearly and conversationally: ',
}


# Clips where the person talking to the app is a woman (Doris, "Logging by voice"): she gets the clip's female voice and the narrator is the man (Pete, 26 Nov 2026).
SWAP = {'gpx_import', 'digest', 'settings_tour', 'tags', 'premium_teaser', 'your_data', 'qr_or_code', 'simple_doris', 'full_doris', 'swap_ingredient', 'photo_words', 'voice_logging', 'workouts', 'sleep', 'statistics', 'nutrient_cover', 'plan_my_week', 'flagship', 'on_your_pc', 'guided_start', 'day_alex', 'day_john', 'ketosis_carbs', 'coach_summary', 'insights_tour', 'fill_gaps', 'overview', 'build_statistic', 'ingredient_routes', 'keto_tiramisu', 'shopping_trip'}   # 26 Nov 2026 (Pete): the male voice narrates these; any woman speaking to the app gets the clip's female voice


# 30 Nov 2026 (Pete picked Charon and Iapetus): six voices, about the same number of clips each (50 clips: Achird 8, Charon 8, Iapetus 8, Kore 8, Sulafat 9, Vindemiatrix 9).
# Achird keeps the eight clips already approved and in the full tour. Sixteen clips move to the two new male voices; seven of those were
# female-narrated, so they join SWAP (the clip's own female voice then speaks to the app and the man narrates).
MALE_NARRATOR = {'gpx_import': 'Charon', 'digest': 'Iapetus', 'settings_tour': 'Iapetus', 'tags': 'Charon', 'premium_teaser': 'Charon', 'your_data': 'Iapetus', 'qr_or_code': 'Charon', 'simple_doris': 'Iapetus', 'full_doris': 'Charon', 'shopping_trip': 'Charon', 'build_statistic': 'Iapetus', 'ingredient_routes': 'Charon', 'keto_tiramisu': 'Iapetus', 'coach_summary': 'Charon', 'day_alex': 'Iapetus', 'day_john': 'Charon', 'fill_gaps': 'Iapetus', 'insights_tour': 'Charon', 'ketosis_carbs': 'Iapetus',
                 'on_your_pc': 'Charon', 'photo_words': 'Iapetus', 'swap_ingredient': 'Charon', 'code_transfer': 'Iapetus', 'compare_periods': 'Charon',
                 'shopping_list': 'Iapetus', 'stock_move': 'Charon', 'use_up': 'Iapetus', 'move': 'Charon', 'steps_plan': 'Iapetus'}
SWAP |= {'code_transfer', 'compare_periods', 'shopping_list', 'stock_move', 'use_up', 'move', 'steps_plan'}


# 5 Dec 2026 (Pete: new videos use a male narrator; every voice about the same number of clips): the eight sales-pitch chain clips alternate Charon and Iapetus (4 each).
CHAINS = {'chain1_idea_to_plate': 'Charon', 'chain2_receipt_to_nutrition': 'Iapetus', 'chain3_photo_to_trends': 'Charon', 'chain4_voice_to_insight': 'Iapetus',
          'chain5_watch_to_today': 'Charon', 'chain6_cook_once_eat_twice': 'Iapetus', 'chain7_week_to_conversation': 'Charon', 'chain8_safe_in_your_pocket': 'Iapetus'}
MALE_NARRATOR.update(CHAINS); SWAP |= set(CHAINS)

# 7 Dec 2026: the What next? / My snacks clip (new, so a male narrator; Charon and Iapetus alternate).
MALE_NARRATOR['snacks'] = 'Charon'; SWAP.add('snacks')

# 9 Dec 2026: the Ask Max clip (new, so a male narrator).
MALE_NARRATOR['ask_max'] = 'Iapetus'; SWAP.add('ask_max')
MALE_NARRATOR['social_mode'] = 'Iapetus'; SWAP.add('social_mode')


# 27 Dec 2026: tell Max your recipe (new, so a male narrator; a woman tells Max).
MALE_NARRATOR['max_recipe'] = 'Charon'; SWAP.add('max_recipe')

# 30 Dec 2026: cocktails and practice mode (new, so male narrators).
MALE_NARRATOR['cocktails'] = 'Charon'; SWAP.add('cocktails')
MALE_NARRATOR['practice_mode'] = 'Iapetus'; SWAP.add('practice_mode')

def swapped(clip):
    return clip in SWAP


def style_for(clip, role):
    if role == 'device': return STYLE['device']
    if clip == DUO_CLIP and role in DUO_VOICE: return STYLE['persona' if role == 'free' else 'narrator']
    """Which STYLE line a role uses in this clip: 'persona' = the man's, 'narrator' = the woman's."""
    return STYLE['persona' if ((role == 'alan') != swapped(clip)) else 'narrator']


# 26 Nov 2026 (Pete): every voice should narrate about the same number of videos. The hash gave Kore 7, Sulafat 5, Vindemiatrix 3, so two Kore clips move to Vindemiatrix (7 male / 5 / 5 / 5).
OVERRIDE = {'dup_check': 'Vindemiatrix', 'recipe_steps': 'Vindemiatrix',
            # 28 Nov 2026: batch C-F balance (male 5, Sulafat 5, Kore 4, Vindemiatrix 3 of the new 17)
            'data_tour': 'Sulafat', 'reports_share': 'Sulafat', 'verify_foods': 'Sulafat', 'health_setup': 'Sulafat', 'settings_topics': 'Sulafat', 'daily_habits': 'Kore'}


def narrator_for(clip):
    if clip in OVERRIDE: return OVERRIDE[clip]
    return NARRATORS[int(hashlib.sha1(clip.encode()).hexdigest(), 16) % len(NARRATORS)]


# 6 Dec 2026 (Pete: different voices for Free and Premium, handing over to each other in the flagship film; voices left to Max):
# the two-phone film 'flagship_duo' has two speakers, role 'free' = Charon (man) and role 'prem' = Kore (woman).
DUO_CLIP = 'flagship_duo'
DUO_VOICE = {'free': 'Charon', 'prem': 'Kore'}


def voice_for(clip, role):
    if role == 'device': return DEVICE_VOICE
    if clip == DUO_CLIP and role in DUO_VOICE: return DUO_VOICE[role]
    if swapped(clip): return narrator_for(clip) if role == 'alan' else MALE_NARRATOR.get(clip, PERSONA)
    return PERSONA if role == 'alan' else narrator_for(clip)


def key(voice, text, role='alba', clip=None):
    style = style_for(clip, role) if clip else STYLE['persona' if role == 'alan' else 'narrator']
    return hashlib.sha1(f'{voice}|{style}|{text}'.encode()).hexdigest()[:16]


def cached(clip, role, text):
    p = os.path.join(CACHE, key(voice_for(clip, role), text, role, clip) + '.wav')
    return p if os.path.isfile(p) else None


_piper = {}


def _piper_voice(role):
    from piper import PiperVoice
    name = 'alan' if role == 'alan' else 'alba'
    if name not in _piper:
        _piper[name] = PiperVoice.load(f'/home/claude/voice/en_GB-{name}-medium.onnx')
    return _piper[name]


def _scale(src, dst, gain):
    with wave.open(src) as r:
        params = r.getparams(); frames = r.readframes(r.getnframes())
    import array
    a = array.array('h'); a.frombytes(frames)
    a = array.array('h', (max(-32768, min(32767, int(s * gain))) for s in a))
    with wave.open(dst, 'wb') as w:
        w.setparams(params); w.writeframes(a.tobytes())


def synth(clip, role, text, path):
    """Write the WAV for this line to `path`; return which engine made it ('gemini' or 'piper')."""
    if role == 'device':     # Gemini 'device' voice if it has been made; the same small-speaker filter as the Piper route, so it sounds like the phone reading text out
        c = cached(clip, 'device', text)
        if c:
            shutil.copyfile(c, path); tmp = path + '.dev.wav'
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', path, '-af', 'highpass=f=250,lowpass=f=3400,aecho=0.8:0.85:9:0.35,acompressor=threshold=0.05:ratio=8', tmp], check=True)
            os.replace(tmp, path); return 'gemini-device'
    if role == 'device' and os.environ.get('MH_DRAFT_SILENT'):   # 22 Dec 2026: draft runs without the Piper config file: silent line of the right length
        k = max(1.5, len(text.split()) / 2.6)
        with wave.open(path, 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050); w.writeframes(b'\x00\x00' * int(22050 * k))
        return 'silent-draft'
    if role == 'device':     # the app's own spoken reply: the plain, flat device voice, made here (no Gemini), as users hear it on their phone
        with wave.open(path, 'wb') as w:
            _piper_voice('alba').synthesize_wav(text, w)   # 2 Dec 2026 (Pete): the computerised read-aloud is Alba, not Alan
        # 2 Dec 2026 (Pete): the read-aloud must not sound like the narrator or the persona: keep Alba's own pitch (a raised pitch sounded like a child) and give it a small-phone-speaker band and a slight metallic ring
        tmp = path + '.dev.wav'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', path, '-af', 'highpass=f=250,lowpass=f=3400,aecho=0.8:0.85:9:0.35,acompressor=threshold=0.05:ratio=8', tmp], check=True)
        os.replace(tmp, path)
        return 'piper-device'
    c = cached(clip, role, text)
    if c:
        shutil.copyfile(c, path)      # the persona's 68% level is applied by the clip's own mixer, not here
        return 'gemini'
    if os.environ.get('MH_DRAFT_SILENT'):   # 22 Dec 2026: draft runs with no Piper voice file: a silent line the length the words would take (about 2.6 words a second). Never for a final clip.
        n = max(1.5, len(text.split()) / 2.6)
        with wave.open(path, 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b'\x00\x00' * int(24000 * n))
        return 'silent-draft'
    with wave.open(path, 'wb') as w:
        _piper_voice({'free': 'alan', 'prem': 'alba'}.get(role) or (('alba' if role == 'alan' else 'alan') if swapped(clip) else role)).synthesize_wav(text, w)
    return 'piper'

# 8 Dec 2026: the weather tile clip (new, male narrator; Iapetus, so Charon and Iapetus stay balanced).
MALE_NARRATOR['weather'] = 'Iapetus'; SWAP.add('weather')

MALE_NARRATOR['drinks'] = 'Charon'; SWAP.add('drinks')
MALE_NARRATOR['order_paste'] = 'Iapetus'; SWAP.add('order_paste')
MALE_NARRATOR['hook_kitchen_loop'] = 'Charon'; SWAP.add('hook_kitchen_loop')   # 14 Dec 2026: the hook video, a male narrator (Pete's rule for new videos)

# 17 Dec 2026: the Premium Max films, male narrators (Pete's rule for new videos), one each so Charon and Iapetus stay balanced.
MALE_NARRATOR['talk_it_through'] = 'Iapetus'; SWAP.add('talk_it_through')
MALE_NARRATOR['max_talks'] = 'Charon'; SWAP.add('max_talks')
MALE_NARRATOR['treatment_days'] = 'Charon'; SWAP.add('treatment_days')   # 18 Dec 2026: GBM/treatment clip, male narrator
MALE_NARRATOR['chemo_symptoms'] = 'Iapetus'; SWAP.add('chemo_symptoms')

# 18 Dec 2026: My AIs clip, male narrator (Charon, 24 clips each with Iapetus before this one).
MALE_NARRATOR['my_ais'] = 'Charon'; SWAP.add('my_ais')

# 22 Dec 2026 (Pete: new videos get the male narrator, Charon and Iapetus alternating): the cupboard pair and the two voice-and-reports clips.
# hands_busy has a man speaking the commands (Achird), so its narrator stays one of the three women (picked from the clip name).
for _c, _v in (('cupboard_surprise', 'Charon'), ('cupboard_variation', 'Iapetus'), ('everyday_voice', 'Charon'), ('voice_nutrient_cover', 'Iapetus')):
    MALE_NARRATOR[_c] = _v; SWAP.add(_c)

# 29 Dec 2026: lab results from a screenshot (new, so a male narrator).
MALE_NARRATOR['lab_screenshot'] = 'Iapetus'; SWAP.add('lab_screenshot')
