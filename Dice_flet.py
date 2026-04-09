import flet as ft
import random, asyncio

def main(page: ft.Page):
    page.title = "Diceуслуги"
    page.padding = 0
    page.window.frameless = False # рамки
    page.window.width = 1920
    page.window.height = 1080
    page.window.resizable = False

    input = None
    dice = ft.Image(src=f"{input}.png")

    def hover_bt(e, name): #переделай для основной и вспомогательных кнопок
        if e.data:
            name.offset = ft.Offset(0, 0.02)
            name.scale = 0.745
        else:
            name.offset = ft.Offset(0, 0)
            name.scale = 0.75

        name.update()

    def hover_min_bt(e, name):
        if e.data:
            name.offset = ft.Offset(0, 0.02)
            name.scale = 0.445
        else:
            name.offset = ft.Offset(0, 0)
            name.scale = 0.45

        name.update()

    def click_min_bt(e, name, img):
        fr_name = name.data["name"]

        if name.data["status"] == 0:
            name.content = ft.Image(src=f"{fr_name}_1.png")
            name.data["status"] = 1
            img.visible = True
        else:
            name.content = ft.Image(src=f"{fr_name}.png")
            name.data["status"] = 0
            img.visible = False

        name.update()
        img.update()

    async def click_bt(e):
        button.on_click = None

        global input
        input = random.randint(1, 6)
        dice.src = f"{input}.png"
        start_img.visible = False

        image.content = ft.Image(src=f"{input}.png")
        image.opacity = 0
        image.offset = ft.Offset(0, 0.1)

        button.opacity = 0.75

        button.update()
        image.update()
        page.update()

        await asyncio.sleep(0.1)

        image.opacity = 1
        image.offset = ft.Offset(0, 0)

        button.opacity = 1
        button.on_click = click_bt

        image.update()
        page.update()
        dice.update()
        image.update()
        button.update()

    background = ft.Image(
        src="bg.png",
        width=1920,
        height=1080,
        fit="cover", #contain cover fill
        expand=True
    )

    image = ft.Container(
        content=dice,
        left=-285,
        top=-220,
        scale=0.75,
        opacity=0,
        offset=ft.Offset(0, 0.1),
        #animate_opacity=300, # длит. появления
        animate_offset=ft.Animation(200, curve="easeOut"), # длит. анимки
    )

    min_bt_5_image = ft.Container(
        content=ft.Image(src="min_bt_5_image.png"),
        left=-345,
        top=-270,
        scale=0.70,
        #opacity=0,
        visible=False,
        offset=ft.Offset(0, 0.05),
        #animate_opacity=300, # длит. появления
        animate_offset=ft.Animation(100, curve="easeOut"),
    )

    start_img = ft.Container(
        content=ft.Image(src="0.png"),
        left=-35,
        top=640,
        scale=0.77,
        visible=True,
    )

    button = ft.Container(
        content=ft.Image(src="bt.png"),
        left=830,
        top=585,
        scale=0.75,
        on_hover=lambda e: hover_bt(e, button),
        on_click=click_bt,
        animate_offset=ft.Animation(300, curve="easeOut"),
    )

    min_bt_5 = ft.Container(
        content=ft.Image(src="min_bt_5.png"),
        data={"status": 0, "name": "min_bt_5"},
        left=602,
        top=28.9,
        scale=0.45,
        on_hover=lambda e: hover_min_bt(e, min_bt_5),
        on_click=lambda e: click_min_bt(e, min_bt_5, min_bt_5_image),
        animate_offset=ft.Animation(300, curve="easeOut"),
    )

    stack = ft.Stack(
        controls = [
            background,
            image,
            start_img,
            button,
            min_bt_5_image,
            min_bt_5,
        ],
        width=1920,
        height=1080,
    )

    page.add(stack)


ft.app(target=main, assets_dir="assets") #view=ft.AppView.WEB_BROWSER