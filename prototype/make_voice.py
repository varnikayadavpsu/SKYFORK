"""SKYFORK v6: generate the narration and radio voices with Gemini text-to-speech.

Run it from the prototype folder, so it picks up your .env key and the virtual environment:
    cd prototype
    .venv\\Scripts\\activate          (macOS/Linux: source .venv/bin/activate)
    python make_voice.py

Step 1: it makes a short sample in 6 voices and asks which one you like (Enter = Puck).
Step 2: it makes every line, then zips everything into skyfork_voice_v6.zip. Upload that zip in the chat.
If it stops (rate limit, network), run it again: finished lines are skipped.
"""
import os, sys, time, wave, json, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
for env in (HERE / '.env', HERE / 'prototype' / '.env'):
    if env.exists():
        for line in env.read_text().splitlines():
            if '=' in line and not line.strip().startswith('#'):
                k, v = line.split('=', 1); os.environ.setdefault(k.strip(), v.strip().strip('"'))
KEY = os.environ.get('GEMINI_API_KEY') or os.environ.get('GOOGLE_API_KEY')
if not KEY:
    sys.exit('No GEMINI_API_KEY found. Put it in .env next to this script (GEMINI_API_KEY=...).')
from google import genai
from google.genai import types
client = genai.Client(api_key=KEY)

NARRATOR_STYLE = ("Read this as the narrator of a fast, confident tech launch film: energetic, crisp and precise, "
                  "like a keynote product video. Keep a quick pace, about 175 words per minute, with no long pauses. "
                  "Say only the text after the colon:")
LINES = [
 ('P1', "Weather. Broken equipment. Runway mistakes. This was American airspace in twenty twenty-six."),
 ('P2', "Weather alone causes about three quarters of the delays that ripple through the national airspace."),
 ('P3', "On the Sunday after Thanksgiving, storms and record crowds delayed more than seven thousand flights in a single day."),
 ('P4', "On November thirteenth, one failed telecom upgrade held every departure in the country for four hours and thirty-nine minutes."),
 ('P5', "And in March, at LaGuardia, a landing jet struck a fire truck crossing the runway. Both pilots were killed."),
 ('P6', "Who does this hit? Every one of the forty-four thousand flights the F A A handles each day. Their passengers. And the controllers in the middle: about eleven thousand of them, roughly fifteen hundred short of target, untangling it all with tools built decades ago."),
 ('P7', "And these crises never come one at a time. They stack up."),
 ('T1', "So we built a way to see the next crisis before it happens, and to prove the fix before anyone has to choose."),
 ('T2', "This is Skyfork. Agentic AI for air traffic control."),
 ('D1', "One shared picture: live aircraft and live weather, rebuilt in 3D. On the left, the radar controllers already know. On the right, a team of AI agents."),
 ('D2', "The weather agent turns radar into a storm you can see inside. Green is rain. Yellow is heavy. Red is a core no pilot flies through. Fifty-eight d B Z, tops at thirty-eight thousand feet, moving north-east at twenty-five knots. In fourteen minutes, it sits right on the final approach."),
 ('D3', "So arrivals hold, stacked a thousand feet apart. The traffic agent tracks every one: altitude, fuel, and exactly how long it can afford to wait."),
 ('D4', "On the ground, runway four left closes. Then a fire truck is cleared across the active runway, with a jet on short final. The LaGuardia pattern. The surface agent sees both paths converge, and flags it thirty-eight seconds out."),
 ('D5', "Then Skyfork does something today's tools don't. Its chaos agent invents the next crisis on purpose: a fuel emergency at the bottom of the stack, just as the storm arrives."),
 ('D6', "Three rescue agents answer, each with a different priority: least delay, fuel first, lowest workload."),
 ('D7', "And no plan is trusted on its word. Every one is flown in BlueSky, an open-source air traffic simulator with real aircraft performance. Plan A puts two aircraft two point one miles apart. Below the three-mile minimum. Rejected."),
 ('D8', "Every survivor flies again, across nine versions of the storm. Plan B holds in eight. Plan C holds in all nine, at the cost of two diversions. The controller sees the trade-off before choosing."),
 ('D9', "The advice arrives in plain language, with every number one tap away. The controller decides. Skyfork never transmits."),
 ('R0', "And this isn't just an animation. This is the working prototype: Gemini agents write real plans, BlueSky flies every one, and the numbers on screen are measured, not scripted."),
 ('TR', "The same engine trains the next generation. A trainee works the exact same crisis, live. Every clearance is flown in the simulator, scored against the verified best, and the next scenario targets their weakest skill."),
 ('X1', "Today's tools warn you when a conflict is already forming. Skyfork proves the fix before it's needed, and turns every crisis into practice."),
 ('X2', "Fewer delays when storms hit. Safer runways. Controllers trained faster, on the exact situations that break the system."),
 ('A1', "Under the hood: live traffic and weather feed a team of Gemini agents. BlueSky is the referee. Only plans that survive the physics ever reach a person."),
 ('C1', "Storms will keep coming. Equipment will keep aging. What we can change is how early we see the next crisis, and how well we've practiced for it."),
 ('C2', "Skyfork. See every future. Then fly the safe one."),
]
RADIO_STYLE = "Say this as {who} on an aviation radio frequency: clipped, calm, fast and professional. Say only the text after the colon:"
RADIO = [
 ('R1', 'Charon', 'an air traffic controller', "Nova four twelve, hold north-east of Libby as published, maintain seven thousand. Expect further clearance two one four zero."),
 ('R2', 'Fenrir', 'an airline pilot', "Seven thousand, holding, Nova four twelve."),
 ('R3', 'Charon', 'an urgent air traffic controller', "Rescue three five, hold short runway four right! Hold short!"),
 ('R4', 'Orus', 'a tense airline pilot declaring an emergency', "Mayday, mayday, mayday. Orion twelve oh four, minimum fuel, requesting priority."),
]
SAMPLE_VOICES = ['Puck', 'Charon', 'Kore', 'Fenrir', 'Sadaltager', 'Zephyr']
PREFERRED = ['gemini-3.1-flash-tts-preview', 'gemini-2.5-flash-preview-tts', 'gemini-2.5-pro-preview-tts']
MODELS = []
CUR = None


def pick_model():
    global MODELS
    names = []
    try:
        names = [m.name.split('/')[-1] for m in client.models.list()]
    except Exception as e:
        print('Could not list models:', e)
    MODELS = [p for p in PREFERRED if p in names] + [n for n in names if 'tts' in n and n not in PREFERRED] or list(PREFERRED)
    return MODELS[0]


def speak(model, voice, style, text, path):
    global CUR
    model = CUR or model
    if path.exists() and path.stat().st_size > 1000:
        return
    for attempt in range(6):
        try:
            r = client.models.generate_content(
                model=model, contents=f'{style}\n{text}',
                config=types.GenerateContentConfig(
                    response_modalities=['AUDIO'],
                    speech_config=types.SpeechConfig(voice_config=types.VoiceConfig(
                        prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voice)))))
            part = r.candidates[0].content.parts[0].inline_data
            rate = 24000
            for bit in (part.mime_type or '').split(';'):
                if bit.strip().startswith('rate='): rate = int(bit.split('=')[1])
            with wave.open(str(path), 'wb') as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(part.data)
            print('  ok', path.name); return
        except Exception as e:
            msg = str(e)
            if any(k in msg for k in ('404', 'NOT_FOUND', 'not supported', 'INVALID_ARGUMENT')) and model in MODELS and MODELS.index(model) + 1 < len(MODELS):
                model = MODELS[MODELS.index(model) + 1]; CUR = model; print('  switching to', model); continue
            wait = 20 * (attempt + 1)
            print(f'  {path.name}: {str(e)[:120]} - retrying in {wait}s'); time.sleep(wait)
    print('  FAILED', path.name, '- run the script again later to finish')


def main():
    global CUR
    model = pick_model(); CUR = model; print('TTS model:', model)
    out = HERE / 'skyfork_voice_v6'; (out / 'samples').mkdir(parents=True, exist_ok=True)
    print('\nStep 1: samples (listen to them in skyfork_voice_v6/samples)')
    for v in SAMPLE_VOICES:
        speak(model, v, NARRATOR_STYLE, LINES[8][1] + ' ' + LINES[1][1], out / 'samples' / f'sample_{v}.wav'); time.sleep(3)
    voice = input('\nWhich narrator voice? [Enter = Puck] ').strip() or 'Puck'
    print(f'\nStep 2: narration in {voice}')
    for i, text in LINES:
        speak(model, voice, NARRATOR_STYLE, text, out / f'{i}.wav'); time.sleep(3)
    print('\nRadio calls')
    for i, v, who, text in RADIO:
        speak(model, v, RADIO_STYLE.format(who=who), text, out / f'{i}.wav'); time.sleep(3)
    (out / 'info.json').write_text(json.dumps(dict(model=CUR, narrator=voice, lines=LINES, radio=RADIO), indent=1))
    shutil.make_archive(str(HERE / 'skyfork_voice_v6'), 'zip', out)
    print('\nDone. Upload skyfork_voice_v6.zip in the chat.')


if __name__ == '__main__':
    main()
