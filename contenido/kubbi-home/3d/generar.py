"""Genera versiones 3D cristalizadas del logo de Kubbi Home con gpt-image (OpenAI), usando el logo oficial como referencia."""
import base64, json, subprocess, sys
PROMPT = """Ultra high-definition 3D render of this exact logo, keeping its design, layout and text "KUBBI" and "HOME" spelled exactly.
Turn it into a futuristic premium crystal emblem: the hexagon is a thick beveled frame of polished liquid gold with bright specular highlights;
the isometric cube inside is made of transparent frosted glass with cyan-turquoise refraction, inner glow and caustics; the white K is extruded,
glossy pearl-white with depth; the small blue dot is a glowing cyan light core. The round badge is a translucent glass disc with gold rim,
floating, with soft reflections. Background: deep navy to black gradient with subtle holographic light particles and soft bokeh, transparent glassy atmosphere.
Text "KUBBI" in extruded pearl-white metallic letters, "HOME" in gold. Cinematic studio lighting, octane render, 8k detail, sharp, centered, no extra text, no watermark."""
def gen(nombre, variante=""):
    r = subprocess.run(["curl","-s","https://api.openai.com/v1/images/edits","-H","Authorization: Bearer x",
        "-F","model=gpt-image-2","-F","image=@../logo-hexagono.jpg","-F","size=1024x1024","-F","quality=high",
        "--form-string","prompt="+PROMPT+variante], capture_output=True, text=True, timeout=600)
    d = json.loads(r.stdout)
    if "data" not in d: print(nombre, d); return
    open(nombre,"wb").write(base64.b64decode(d["data"][0]["b64_json"])); print("ok", nombre)
gen(sys.argv[1], sys.argv[2] if len(sys.argv)>2 else "")
