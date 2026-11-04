import asyncio
import os
import sys
from playwright.async_api import async_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "tiktok_state.json")
video_path = os.path.abspath(os.path.join(HERE, "output", "lote_21_30", "dia_21", "stoicom_dia_21.mp4"))

caption_text = (
    "Crees que escuchas bien porque nadie se ha quejado. "
    "Cuenta esta semana en cuántas conversaciones no cortaste a nadie. "
    "#escuchaactiva #interrumpir #comunicacion #liderazgo #estoicismo\n\n"
    "🏛 Día 21 de 90. Entrena tu comunicación gratis en stoicom.app"
)

async def publish():
    print(f"⚫ [TikTok Día 21] Publicando video: {video_path}...")
    async with async_playwright() as p:
        b = await p.chromium.launch(
            headless=True,
            args=["--disable-blink-features=AutomationControlled"]
        )
        ctx = await b.new_context(
            storage_state=state_path,
            viewport={'width': 1280, 'height': 900},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
        )
        page = await ctx.new_page()
        page.on("dialog", lambda d: d.accept())
        
        print("1. Cargando https://www.tiktok.com/tiktokstudio/upload...")
        await page.goto("https://www.tiktok.com/tiktokstudio/upload", timeout=45000)
        await page.wait_for_timeout(4000)
        
        fi = None
        for _ in range(15):
            candidate = page.locator("input[type='file']").first
            if await candidate.count():
                fi = candidate
                break
            for f in page.frames:
                candidate = f.locator("input[type='file']").first
                if await candidate.count():
                    fi = candidate
                    break
            if fi:
                break
            await page.wait_for_timeout(1000)
            
        if not fi:
            print("❌ No se encontró file input.")
            await b.close()
            sys.exit(1)
            
        print("2. Subiendo video...")
        await fi.set_input_files(video_path)
        
        print("3. Esperando que el botón Post se habilite...")
        post_btn = None
        for s in range(30):
            await page.wait_for_timeout(2000)
            candidates = page.locator("button:has-text('Post'), button:has-text('Publicar')").filter(has_not_text="schedule")
            count = await candidates.count()
            if count:
                last_btn = candidates.last
                if await last_btn.is_enabled():
                    print(f"   Botón Post habilitado tras {(s+1)*2}s!")
                    post_btn = last_btn
                    break
            if (s+1) % 5 == 0:
                print(f"   Subiendo / procesando video... ({(s+1)*2}s)")
                
        if not post_btn:
            print("⚠️ Botón Post no se habilitó en 60s, buscando de nuevo...")
            post_btn = page.locator("button:has-text('Post'), button:has-text('Publicar')").filter(has_not_text="schedule").last
            
        # 4. Caption
        print("4. Ingresando caption...")
        editor = page.locator(".public-DraftEditor-content, div[contenteditable='true']").first
        if await editor.count():
            await editor.click(force=True)
            await page.wait_for_timeout(500)
            await page.keyboard.press("Control+A")
            await page.keyboard.press("Backspace")
            await page.wait_for_timeout(500)
            await page.keyboard.insert_text(caption_text)
            await page.wait_for_timeout(1500)
            print("   Caption ingresado.")
        else:
            print("⚠️ Editor no encontrado directamente.")
            
        # Scroll al fondo
        await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        await page.wait_for_timeout(1500)
        
        # 5. Clic en Post
        print("5. Haciendo clic en Post...")
        post_btn = page.locator("button:has-text('Post'), button:has-text('Publicar')").filter(has_not_text="schedule").last
        await post_btn.scroll_into_view_if_needed()
        await post_btn.click(force=True)
        await page.wait_for_timeout(3000)
        
        # Modales
        turn_on = page.locator("button:has-text('Turn on'), button:has-text('Activar')").first
        if await turn_on.count() and await turn_on.is_visible():
            print("   Detectado modal 'Turn on'. Clic...")
            await turn_on.click(force=True)
            await page.wait_for_timeout(3000)
            
        post_now = page.locator("button:has-text('Post now'), button:has-text('Publicar ahora')").first
        if await post_now.count() and await post_now.is_visible():
            print("   Detectado modal 'Post now'. Clic...")
            await post_now.click(force=True)
            await page.wait_for_timeout(3000)
            
        # 6. Confirmación
        print("6. Esperando confirmación de subida...")
        confirmed = False
        for i in range(25):
            await page.wait_for_timeout(2000)
            body = (await page.locator("body").inner_text()).lower()
            if any(k in body for k in ["your video has been uploaded", "manage your video", "manage your posts", "tu video se ha subido", "view profile"]):
                print(f"🎉 ¡CONFIRMACIÓN RECIBIDA tras {(i+1)*2}s!")
                confirmed = True
                break
            if "tiktokstudio/content" in page.url:
                print(f"🎉 Redirigido a content list tras {(i+1)*2}s!")
                confirmed = True
                break
                
        await page.screenshot(path="automation/tiktok_dia_21_success.png")
        await ctx.storage_state(path=state_path)
        await b.close()
        
        if confirmed:
            print("✅ DÍA 21 PUBLICADO CON ÉXITO EN TIKTOK.")
        else:
            print("⚠️ Revisa captura en automation/tiktok_dia_21_success.png")

if __name__ == "__main__":
    asyncio.run(publish())
