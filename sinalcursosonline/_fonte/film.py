import sys, subprocess
from playwright.sync_api import sync_playwright
mode = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch(args=['--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    pg.goto('file:///home/claude/reel/reel.html'); pg.wait_for_timeout(500)
    if mode == 'stills':
        for t in sys.argv[2:]:
            pg.evaluate(f'render({t})')
            pg.screenshot(path=f'/home/claude/reel/still_{t}.jpg', type='jpeg', quality=85)
    else:
        dur, fps = 15.5, 30
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(fps), '-c:v', 'mjpeg', '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
                               '/home/claude/reel/video_tmp.mp4'], stdin=subprocess.PIPE)
        for i in range(int(dur * fps)):
            pg.evaluate(f'render({i / fps})')
            ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); ff.wait()
        print('exit', ff.returncode)
    b.close()
