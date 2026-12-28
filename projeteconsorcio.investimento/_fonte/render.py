import re, sys, os, asyncio
from playwright.async_api import async_playwright
B = "/home/claude/projete"
BLOBS = {
    "/_blob/3507ae23e68672f65e068a6eef55d507": f"file://{B}/logo/projete-logo-oficial.png",
    "/_blob/a020b828ce0d60c5889e6ee26e7cff2b": "file:///mnt/user-data/uploads/08e4d626-image.jpg",
    "/_blob/e8e2e2717e490a502a6ca5d5b144c14f": f"file://{B}/anonovo/projete-anonovo-foto.jpg",
}
FACE = f"""<style>
@font-face{{font-family:'Montserrat';src:url('file://{B}/fonts/Montserrat[wght].ttf');font-weight:100 900}}
@font-face{{font-family:'Playfair Display';src:url('file://{B}/fonts/PlayfairDisplay[wght].ttf');font-weight:400 900}}
body{{margin:0}}
</style>"""
os.makedirs(f"{B}/export", exist_ok=True)


def page(src):
    s = open(src).read()
    body = s.split("<x-dc>")[1].split("</x-dc>")[0]
    body = re.sub(r"<helmet>.*?</helmet>", "", body, flags=re.S)
    for k, v in BLOBS.items():
        body = body.replace(k, v)
    return f"<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'>{FACE}</head><body>{body}</body></html>"


async def main(names):
    async with async_playwright() as p:
        br = await p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = await br.new_page(viewport={"width": 1080, "height": 1350})
        for n in names:
            tmp = f"{B}/export/_tmp.html"
            open(tmp, "w").write(page(f"{B}/out/project/{n}.dc.html"))
            await pg.goto(f"file://{tmp}")
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"{B}/export/{n}.jpg", type="jpeg", quality=92, clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
            print(n)
        await br.close()

asyncio.run(main(sys.argv[1:]))
