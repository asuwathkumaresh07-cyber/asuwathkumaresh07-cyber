"""Render self-hosted profile animations from GitHub data. Requires gh and Pillow."""
import argparse
import collections
import datetime as dt
import json
import math
import os
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets"
USER = "asuwathkumaresh07-cyber"
BG = "#0b0813"
WHITE = "#fff6df"
MUTED = "#bba4cd"
MINT = "#d7ff3f"
PURPLE = "#9d78ff"


def api(endpoint, payload=None):
    command = ["gh", "api", endpoint]
    if payload is not None:
        command += ["--input", "-"]
    result = subprocess.run(command, input=json.dumps(payload) if payload else None,
                            text=True, capture_output=True, check=True, encoding="utf-8")
    value = json.loads(result.stdout)
    if isinstance(value, dict) and value.get("errors"):
        raise RuntimeError(value["errors"])
    return value


def collect():
    # Explicitly request public repositories; never include private repository names.
    repos = []
    for page in range(1, 20):
        batch = api(f"users/{USER}/repos?type=owner&per_page=100&page={page}")
        repos.extend(r for r in batch if not r["fork"] and not r["archived"])
        if len(batch) < 100:
            break
    languages = collections.Counter()
    for repo in repos:
        languages.update(api(f"repos/{USER}/{repo['name']}/languages"))
    query = """query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks { contributionDays { date contributionCount weekday } }
          }
        }
      }
    }"""
    data = api("graphql", {"query": query, "variables": {"login": USER}})
    calendar = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return {"updated": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
            "repositories": len(repos), "stars": sum(r["stargazers_count"] for r in repos),
            "languages": dict(languages.most_common()), "calendar": calendar}


def font(size, bold=False, mono=False):
    windows = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
    names = ([windows / "consola.ttf"] if mono else
             [windows / ("arialbd.ttf" if bold else "arial.ttf")])
    names += [Path("/usr/share/fonts/truetype/dejavu") /
              ("DejaVuSansMono.ttf" if mono else "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")]
    for path in names:
        if path.exists():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default(size=size)


def base(height):
    image = Image.new("RGB", (1200, height), BG)
    draw = ImageDraw.Draw(image)
    for x in range(0, 1200, 40):
        draw.line((x, 0, x, height), fill="#20162e")
    for y in range(0, height, 40):
        draw.line((0, y, 1200, y), fill="#20162e")
    draw.rounded_rectangle((1, 1, 1198, height - 2), radius=24, outline="#263249", width=2)
    return image


def save_loop(frames, name):
    # One palette across the animation prevents color flicker between frames.
    palette = frames[0].quantize(colors=128)
    converted = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]
    converted[0].save(OUT / f"{name}.gif", save_all=True, append_images=converted[1:],
                      duration=100, loop=0, optimize=False, disposal=2)
    frames[len(frames) * 3 // 4 if name == "whatever07" else 0].save(OUT / f"{name}.png")


def hero():
    frames = []
    for frame in range(60):
        phase = frame / 60 * math.tau
        image = base(390)
        d = ImageDraw.Draw(image)
        d.rounded_rectangle((48, 32, 242, 62), radius=14, fill="#112d2b", outline="#2c6458")
        d.ellipse((63, 43, 71, 51), fill=MINT)
        d.text((82, 37), "IDEAS INTO SOFTWARE", font=font(14, mono=True), fill=MINT)
        d.text((46, 86), "Whatever07", font=font(82, bold=True), fill=WHITE)
        d.text((50, 187), "ASUWATH KUMARESH", font=font(27, bold=True), fill=PURPLE)
        d.text((50, 235), "Software developer / Cybersecurity / AI", font=font(22), fill=MUTED)
        line = "BUILD. SECURE. REPEAT."
        visible = min(len(line), frame // 2 + 1)
        d.text((50, 291), "> " + line[:visible] + ("_" if frame % 10 < 6 else ""),
               font=font(23, mono=True), fill=MINT)
        d.line((50, 353, 715, 353), fill="#29364c", width=2)
        d.text((50, 362), "FLUTTER     PYTHON     SECURITY     APPLIED AI", font=font(12, mono=True), fill=MUTED)
        # Rotating wireframe orbital sculpture; decorative motion, not live telemetry.
        cx, cy = 974, 190
        for ring in range(3):
            points = []
            for i in range(121):
                t = i / 120 * math.tau
                x, y, z = 145 * math.cos(t), 145 * math.sin(t), 0
                a = phase + ring * 1.05
                y, z = y * math.cos(a), y * math.sin(a)
                b = ring * .7 + .45
                x, z = x * math.cos(b) + z * math.sin(b), -x * math.sin(b) + z * math.cos(b)
                perspective = 500 / (500 + z)
                points.append((cx + x * perspective, cy + y * perspective))
            d.line(points, fill=[MINT, PURPLE, "#3e7194"][ring], width=2)
            px, py = points[(frame * 2 + ring * 30) % 120]
            d.ellipse((px - 5, py - 5, px + 5, py + 5), fill=WHITE)
        d.rounded_rectangle((922, 157, 1026, 218), radius=16, fill=BG, outline="#39455e", width=2)
        d.text((937, 170), "W07", font=font(30, bold=True), fill=WHITE)
        frames.append(image)
    save_loop(frames, "whatever07")


def activity(data):
    frames = []
    calendar = data["calendar"]
    days = [day for week in calendar["weeks"] for day in week["contributionDays"]]
    recent = sum(day["contributionCount"] for day in days[-30:])
    active = sum(day["contributionCount"] > 0 for day in days)
    colors = ["#21172d", "#49305e", "#745095", "#aa7ac8", MINT]
    maximum = max((day["contributionCount"] for day in days), default=1) or 1
    language_items = list(data["languages"].items())
    total_bytes = sum(data["languages"].values()) or 1
    swatches = [PURPLE, MINT, "#65b2ff", "#f6bf70", "#ed8daa"]
    for frame in range(40):
        image = base(535)
        d = ImageDraw.Draw(image)
        d.text((40, 24), "THE RECEIPTS / BECAUSE VIBES ARE NOT A METRIC", font=font(15, mono=True), fill=MINT)
        d.text((40, 54), "Less talk. More commits.", font=font(34, bold=True), fill=WHITE)
        d.text((820, 31), data["updated"], font=font(14, mono=True), fill=MUTED)
        stats = [(calendar["totalContributions"], "CONTRIBUTIONS / PAST YEAR"),
                 (recent, "CONTRIBUTIONS / LAST 30 DAYS"),
                 (active, "ACTIVE DAYS / PAST YEAR"),
                 (data["repositories"], "PUBLIC ORIGINAL REPOSITORIES")]
        for i, (value, label) in enumerate(stats):
            x = 40 + i * 285
            d.text((x, 112), f"{value:,}", font=font(38, bold=True), fill=WHITE)
            d.text((x, 159), label, font=font(11, mono=True), fill=MUTED)
        for wi, week in enumerate(calendar["weeks"]):
            for day in week["contributionDays"]:
                count = day["contributionCount"]
                level = 0 if not count else min(4, 1 + math.ceil(count / maximum * 3))
                x, y = 50 + wi * 21, 220 + day["weekday"] * 20
                d.rounded_rectangle((x, y, x + 14, y + 14), radius=3, fill=colors[level])
        # A scanning outline loops over the true calendar without changing any counts.
        scan = int(frame / 40 * len(calendar["weeks"]))
        x = 46 + scan * 21
        d.rounded_rectangle((x, 215, x + 22, 359), radius=5, outline=PURPLE, width=2)
        d.text((50, 191), "LAST 12 MONTHS", font=font(12, mono=True), fill=MUTED)
        d.text((50, 378), "LANGUAGES ACROSS PUBLIC ORIGINAL REPOSITORIES", font=font(12, mono=True), fill=MUTED)
        entries = language_items[:4]
        remainder = total_bytes - sum(size for _, size in entries)
        if remainder:
            entries.append(("Other", remainder))
        cursor = 50
        for i, (name, size) in enumerate(entries):
            width = round(size / total_bytes * 1100)
            if width:
                d.rectangle((cursor, 412, cursor + width - 1, 425), fill=swatches[i])
            cursor += width
            lx = 50 + i * 225
            d.ellipse((lx, 451, lx + 8, 459), fill=swatches[i])
            d.text((lx + 16, 443), f"{name} {size / total_bytes:.1%}", font=font(16), fill=WHITE)
        d.text((50, 495), "Language share = GitHub language bytes, not skill ratings. Snapshot timestamp shown above.",
               font=font(13), fill=MUTED)
        frames.append(image)
    save_loop(frames, "activity")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cached", action="store_true", help="Render with the last saved snapshot")
    parser.add_argument("--hero", action="store_true", help="Also rebuild the decorative identity GIF")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    snapshot = OUT / "activity.json"
    data = json.loads(snapshot.read_text(encoding="utf-8")) if args.cached else collect()
    activity(data)
    if args.hero:
        hero()
    if not args.cached:
        snapshot.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Rendered activity: {data['calendar']['totalContributions']} contributions; {data['repositories']} repositories")


if __name__ == "__main__":
    main()
