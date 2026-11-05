label android_menu:

    menu:
        "Presentes":
            jump giftmenu

        "Afeto":
            jump affectionmenu

        "Changelog":
            jump changelog

        "Nota da Just":
            jump notas

        "Esqueça":
            return

label notas:
    "Como nos velhos tempos..."
    "A comunidade brasileira sempre me recebeu de braços abertos."
    "Agradeço muito todo o apoio de vocês <3."
    return

label changelog:
    "As notificações e o menu do Android voltaram."
    "Novo menu de acessibilidade."
    "Será que alguém realmente lê isso?"
    return

label affectionmenu:
    "O efeito de [persistent._mas_monika_nickname] é [store._mas_getAffection()] dots."
    return

label giftmenu:

    menu:
        "Escreva o presente":
            call screen give_custom_gift_screen

        "Escolher presente predefinido":
            call giftmenu_predefined from _call_giftmenu_predefined

        "Menu dinâmico de presentes (Todos os sprites possíveis)":
            jump giftmenu_dynamic

        "Retornar":
            return

    return

label giftmenu_dynamic:
    python:
        from store.mas_sprites_json import giftname_map
        import os

        sorted_giftnames = sorted([
            giftname for giftname in giftname_map.keys()
            if not giftname.startswith("__")
        ])
        items = [
            (giftname + ".gift", giftname + ".gift", False, False)
            for giftname in sorted_giftnames
        ]
        display_area = store.mas_ui.SCROLLABLE_MENU_TXT_TALL_AREA
        scroll_align = store.mas_ui.SCROLLABLE_MENU_XALIGN
        final_item = ("Return", False, False, False, 20)

    call screen mas_gen_scrollable_menu(items, display_area, scroll_align, final_item)
    $ result = _return

    if result and result not in ("Return", "Retornar"):
        python:
            gift_path = os.path.join(renpy.config.basedir, "characters", result)
            if not os.path.exists(gift_path):
                with open(gift_path, "w") as f:
                    f.write("")
        $ give_custom_gift(result)

    return

init python:
    def get_unregifted_gifts():
        from store.mas_sprites_json import giftname_map
        gifted = list(persistent._mas_filereacts_sprite_gifts.keys())
        return [
                g for g in giftname_map.keys()
                if not g.startswith("__") and g not in gifted
            ]

screen dynamic_gift_menu():
    tag menu

    vbox:
        spacing 10

        for gift in get_unregifted_gifts():
            textbutton gift.replace(".gift", ""):
                action Function(give_custom_gift, gift)

        textbutton "Retornar":
            action Return()

label giftmenu_predefined:

    menu:
        "Café":
            python:
                gift_input = "café.gift"
                give_custom_gift(gift_input)

        "2bcosplay":
            python:
                gift_input = "2bcosplay.gift"
                give_custom_gift(gift_input)

        "biquíniconcha":
            python:
                gift_input = "biquíniconcha.gift"
                give_custom_gift(gift_input)

        "blusagolaaltasemmangas":
            python:
                gift_input = "blusagolaaltasemmangas.gift"
                give_custom_gift(gift_input)

        "bralettevermelhobabados":
            python:
                gift_input = "bralettevermelhobabados.gift"
                give_custom_gift(gift_input)

        "brincosdeperolas":
            python:
                gift_input = "brincosdeperolas.gift"
                give_custom_gift(gift_input)

        "camisaazul":
            python:
                gift_input = "camisaazul.gift"
                give_custom_gift(gift_input)

        "camisacoloqueumsorriso":
            python:
                gift_input = "camisacoloqueumsorriso.gift"
                give_custom_gift(gift_input)

        "camisadescanseaqui":
            python:
                gift_input = "camisadescanseaqui.gift"
                give_custom_gift(gift_input)

        "camisajurassicpark":
            python:
                gift_input = "camisajurassicpark.gift"
                give_custom_gift(gift_input)

        "camisajurassicworld":
            python:
                gift_input = "camisajurassicworld.gift"
                give_custom_gift(gift_input)

        "camisapretaebranca":
            python:
                gift_input = "camisapretaebranca.gift"
                give_custom_gift(gift_input)

        "camisaregatabranca":
            python:
                gift_input = "camisaregatabranca.gift"
                give_custom_gift(gift_input)

        "camisarosa":
            python:
                gift_input = "camisarosa.gift"
                give_custom_gift(gift_input)

        "camisetaflorida":
            python:
                gift_input = "camisetaflorida.gift"
                give_custom_gift(gift_input)

        "colarâncora":
            python:
                gift_input = "colarâncora.gift"
                give_custom_gift(gift_input)

        "colaranimalcrossing":
            python:
                gift_input = "colaranimalcrossing.gift"
                give_custom_gift(gift_input)

        "colarcacto":
            python:
                gift_input = "colarcacto.gift"
                give_custom_gift(gift_input)

        "colarcaracol":
            python:
                gift_input = "colarcaracol.gift"
                give_custom_gift(gift_input)

        "colarestrelaroxa":
            python:
                gift_input = "colarestrelaroxa.gift"
                give_custom_gift(gift_input)

        "colargirassol":
            python:
                gift_input = "colargirassol.gift"
                give_custom_gift(gift_input)

        "colartriforce":
            python:
                gift_input = "colartriforce.gift"
                give_custom_gift(gift_input)

        "correntedeouro":
            python:
                gift_input = "correntedeouro.gift"
                give_custom_gift(gift_input)

        "fitaazul8b":
            python:
                gift_input = "fitaazul8b.gift"
                give_custom_gift(gift_input)

        "fitabranca8b":
            python:
                gift_input = "fitabranca8b.gift"
                give_custom_gift(gift_input)

        "fitaesmeralda8b":
            python:
                gift_input = "fitaesmeralda8b.gift"
                give_custom_gift(gift_input)

        "florrosa":
            python:
                gift_input = "florrosa.gift"
                give_custom_gift(gift_input)

        "gargantilhababadosvermelho":
            python:
                gift_input = "gargantilhababadosvermelho.gift"
                give_custom_gift(gift_input)

        "gargantilhabrilhanteprata":
            python:
                gift_input = "gargantilhabrilhanteprata.gift"
                give_custom_gift(gift_input)

        "gargantilhacorrenteprata":
            python:
                gift_input = "gargantilhacorrenteprata.gift"
                give_custom_gift(gift_input)

        "gargantilhadecoração":
            python:
                gift_input = "gargantilhadecoração.gift"
                give_custom_gift(gift_input)

        "gargantilhaesmeraldeverde":
            python:
                gift_input = "gargantilhaesmeraldeverde.gift"
                give_custom_gift(gift_input)

        "gargantilhaespiralpreto":
            python:
                gift_input = "gargantilhaespiralpreto.gift"
                give_custom_gift(gift_input)

        "gargantilhaestrelada":
            python:
                gift_input = "gargantilhaestrelada.gift"
                give_custom_gift(gift_input)

        "gargantilhaflorida":
            python:
                gift_input = "gargantilhaflorida.gift"
                give_custom_gift(gift_input)

        "gargantilhalaçovermelho":
            python:
                gift_input = "gargantilhalaçovermelho.gift"
                give_custom_gift(gift_input)

        "gargantilhalinhafita":
            python:
                gift_input = "gargantilhalinhafita.gift"
                give_custom_gift(gift_input)

        "gargantilhamargarida":
            python:
                gift_input = "gargantilhamargarida.gift"
                give_custom_gift(gift_input)

        "gargantilhasedabranca":
            python:
                gift_input = "gargantilhasedabranca.gift"
                give_custom_gift(gift_input)

        "gargantilhasimples":
            python:
                gift_input = "gargantilhasimples.gift"
                give_custom_gift(gift_input)

        "hatsunemikucosplay":
            python:
                gift_input = "hatsunemikucosplay.gift"
                give_custom_gift(gift_input)

        "jaquetadeinvernomarrom":
            python:
                gift_input = "jaquetadeinvernomarrom.gift"
                give_custom_gift(gift_input)

        "kimonorosa":
            python:
                gift_input = "kimonorosa.gift"
                give_custom_gift(gift_input)

        "laçoamarelotipos":
            python:
                gift_input = "laçoamarelotipos.gift"
                give_custom_gift(gift_input)

        "laçoazulceleste":
            python:
                gift_input = "laçoazulceleste.gift"
                give_custom_gift(gift_input)

        "laçoazulmarinho":
            python:
                gift_input = "laçoazulmarinho.gift"
                give_custom_gift(gift_input)

        "laçoazultipos":
            python:
                gift_input = "laçoazultipos.gift"
                give_custom_gift(gift_input)

        "laçobronze":
            python:
                gift_input = "laçobronze.gift"
                give_custom_gift(gift_input)

        "laçocafé":
            python:
                gift_input = "laçocafé.gift"
                give_custom_gift(gift_input)

        "laçocéuestrelado":
            python:
                gift_input = "laçocéuestrelado.gift"
                give_custom_gift(gift_input)

        "laçocéuestreladovermelho":
            python:
                gift_input = "laçocéuestreladovermelho.gift"
                give_custom_gift(gift_input)

        "laçocinzatipos":
            python:
                gift_input = "laçocinzatipos.gift"
                give_custom_gift(gift_input)

        "laçodourado":
            python:
                gift_input = "laçodourado.gift"
                give_custom_gift(gift_input)

        "laçoduploamarelo":
            python:
                gift_input = "laçoduploamarelo.gift"
                give_custom_gift(gift_input)

        "laçoduploazul":
            python:
                gift_input = "laçoduploazul.gift"
                give_custom_gift(gift_input)

        "laçoduplorosa":
            python:
                gift_input = "laçoduplorosa.gift"
                give_custom_gift(gift_input)

        "laçoduploverde":
            python:
                gift_input = "laçoduploverde.gift"
                give_custom_gift(gift_input)

        "laçoesmeraldatipos":
            python:
                gift_input = "laçoesmeraldatipos.gift"
                give_custom_gift(gift_input)

        "laçogradiente":
            python:
                gift_input = "laçogradiente.gift"
                give_custom_gift(gift_input)

        "laçogradientearcoíris":
            python:
                gift_input = "laçogradientearcoíris.gift"
                give_custom_gift(gift_input)

        "laçogradientelowpoly":
            python:
                gift_input = "laçogradientelowpoly.gift"
                give_custom_gift(gift_input)

        "laçolaranja":
            python:
                gift_input = "laçolaranja.gift"
                give_custom_gift(gift_input)

        "laçolilás":
            python:
                gift_input = "laçolilás.gift"
                give_custom_gift(gift_input)

        "laçolistradoazulebranco":
            python:
                gift_input = "laçolistradoazulebranco.gift"
                give_custom_gift(gift_input)

        "laçolistradorosaebranco":
            python:
                gift_input = "laçolistradorosaebranco.gift"
                give_custom_gift(gift_input)

        "laçomarrom":
            python:
                gift_input = "laçomarrom.gift"
                give_custom_gift(gift_input)

        "laçopadtipos":
            python:
                gift_input = "laçopadtipos.gift"
                give_custom_gift(gift_input)

        "laçopessegotipos":
            python:
                gift_input = "laçopessegotipos.gift"
                give_custom_gift(gift_input)

        "laçoplatinatipos":
            python:
                gift_input = "laçoplatinatipos.gift"
                give_custom_gift(gift_input)

        "laçoprateadotipos":
            python:
                gift_input = "laçoprateadotipos.gift"
                give_custom_gift(gift_input)

        "laçopreto":
            python:
                gift_input = "laçopreto.gift"
                give_custom_gift(gift_input)

        "laçopretoebranco":
            python:
                gift_input = "laçopretoebranco.gift"
                give_custom_gift(gift_input)

        "laçopretotipos":
            python:
                gift_input = "laçopretotipos.gift"
                give_custom_gift(gift_input)

        "laçorosachoque":
            python:
                gift_input = "laçorosachoque.gift"
                give_custom_gift(gift_input)

        "laçorosatipos":
            python:
                gift_input = "laçorosatipos.gift"
                give_custom_gift(gift_input)

        "laçoroxoclarotipos":
            python:
                gift_input = "laçoroxoclarotipos.gift"
                give_custom_gift(gift_input)

        "laçoroxoescurotipos":
            python:
                gift_input = "laçoroxoescurotipos.gift"
                give_custom_gift(gift_input)

        "laçoroxoreal":
            python:
                gift_input = "laçoroxoreal.gift"
                give_custom_gift(gift_input)

        "laçorubitipos":
            python:
                gift_input = "laçorubitipos.gift"
                give_custom_gift(gift_input)

        "laçosafiratipos":
            python:
                gift_input = "laçosafiratipos.gift"
                give_custom_gift(gift_input)

        "laçotemaorgulhobissexual":
            python:
                gift_input = "laçotemaorgulhobissexual.gift"
                give_custom_gift(gift_input)

        "laçotemaorgulhotransexual":
            python:
                gift_input = "laçotemaorgulhotransexual.gift"
                give_custom_gift(gift_input)

        "laçoverde-azuladotipos":
            python:
                gift_input = "laçoverde-azuladotipos.gift"
                give_custom_gift(gift_input)

        "laçoverdelimão":
            python:
                gift_input = "laçoverdelimão.gift"
                give_custom_gift(gift_input)

        "laçoverdetipos":
            python:
                gift_input = "laçoverdetipos.gift"
                give_custom_gift(gift_input)

        "laçovermelhobolinhasbrancas":
            python:
                gift_input = "laçovermelhobolinhasbrancas.gift"
                give_custom_gift(gift_input)

        "laçovermelhotipos":
            python:
                gift_input = "laçovermelhotipos.gift"
                give_custom_gift(gift_input)

        "laçovinhotipos":
            python:
                gift_input = "laçovinhotipos.gift"
                give_custom_gift(gift_input)

        "minilacoamarelo":
            python:
                gift_input = "minilacoamarelo.gift"
                give_custom_gift(gift_input)

        "minilacoazulclaro":
            python:
                gift_input = "minilacoazulclaro.gift"
                give_custom_gift(gift_input)

        "minilacoazulescuro":
            python:
                gift_input = "minilacoazulescuro.gift"
                give_custom_gift(gift_input)

        "minilacobranco":
            python:
                gift_input = "minilacobranco.gift"
                give_custom_gift(gift_input)

        "minilacocinza":
            python:
                gift_input = "minilacocinza.gift"
                give_custom_gift(gift_input)

        "minilacolaranja":
            python:
                gift_input = "minilacolaranja.gift"
                give_custom_gift(gift_input)

        "minilacopreto":
            python:
                gift_input = "minilacopreto.gift"
                give_custom_gift(gift_input)

        "minilacorosa":
            python:
                gift_input = "minilacorosa.gift"
                give_custom_gift(gift_input)

        "minilacorosaescuro":
            python:
                gift_input = "minilacorosaescuro.gift"
                give_custom_gift(gift_input)

        "minilacoroxo":
            python:
                gift_input = "minilacoroxo.gift"
                give_custom_gift(gift_input)

        "minilacoverdepalido":
            python:
                gift_input = "minilacoverdepalido.gift"
                give_custom_gift(gift_input)

        "minilacovermelho":
            python:
                gift_input = "minilacovermelho.gift"
                give_custom_gift(gift_input)

        "moletomverde":
            python:
                gift_input = "moletomverde.gift"
                give_custom_gift(gift_input)

        "piercingspretocomprata":
            python:
                gift_input = "piercingspretocomprata.gift"
                give_custom_gift(gift_input)

        "prendedorcereja":
            python:
                gift_input = "prendedorcereja.gift"
                give_custom_gift(gift_input)

        "prendedorcolcheia":
            python:
                gift_input = "prendedorcolcheia.gift"
                give_custom_gift(gift_input)

        "prendedorcoração":
            python:
                gift_input = "prendedorcoração.gift"
                give_custom_gift(gift_input)

        "prendedorabóbora":
            python:
                gift_input = "prendedorabóbora.gift"
                give_custom_gift(gift_input)

        "prendedorfantasma":
            python:
                gift_input = "prendedorfantasma.gift"
                give_custom_gift(gift_input)

        "prendedorluacrescente":
            python:
                gift_input = "prendedorluacrescente.gift"
                give_custom_gift(gift_input)

        "prendedormorcego":
            python:
                gift_input = "prendedormorcego.gift"
                give_custom_gift(gift_input)

        "pulovervinho":
            python:
                gift_input = "pulovervinho.gift"
                give_custom_gift(gift_input)

        "regatacrudascomdecote":
            python:
                gift_input = "regatacrudascomdecote.gift"
                give_custom_gift(gift_input)

        "lacoamdekamber":
            python:
                gift_input = "lacoamdekamber.gift"
                give_custom_gift(gift_input)

        "lacogameboyverde":
            python:
                gift_input = "lacogameboyverde.gift"
                give_custom_gift(gift_input)

        "lacoroxo8bits":
            python:
                gift_input = "lacoroxo8bits.gift"
                give_custom_gift(gift_input)

        "lacosupergameboyverde":
            python:
                gift_input = "lacosupergameboyverde.gift"
                give_custom_gift(gift_input)

        "lacovermelho8bits":
            python:
                gift_input = "lacovermelho8bits.gift"
                give_custom_gift(gift_input)

        "sakuyaizayoicosplay":
            python:
                gift_input = "sakuyaizayoicosplay.gift"
                give_custom_gift(gift_input)

        "suertedegolaaltabege":
            python:
                gift_input = "suertedegolaaltabege.gift"
                give_custom_gift(gift_input)

        "suéterombroaberto":
            python:
                gift_input = "suéterombroaberto.gift"
                give_custom_gift(gift_input)

        "sueterazul":
            python:
                gift_input = "sueterazul.gift"
                give_custom_gift(gift_input)

        "uniformedaacademiashuchiina":
            python:
                gift_input = "uniformedaacademiashuchiina.gift"
                give_custom_gift(gift_input)

        "vestidoazulescurobrilhante":
            python:
                gift_input = "vestidoazulescurobrilhante.gift"
                give_custom_gift(gift_input)

        "elásticoazuldecoelho":
            python:
                gift_input = "elásticoazuldecoelho.gift"
                give_custom_gift(gift_input)

        "vestidobrancoeazulmarinho":
            python:
                gift_input = "vestidobrancoeazulmarinho.gift"
                give_custom_gift(gift_input)

        "fitamorango":
            python:
                gift_input = "fitamorango.gift"
                give_custom_gift(gift_input)

        "vestidomorango":
            python:
                gift_input = "vestidomorango.gift"
                give_custom_gift(gift_input)

        "vestidoverde":
            python:
                gift_input = "vestidoverde.gift"
                give_custom_gift(gift_input)

        "Retornar":
            return

    return
default gift_input = ""

init python:
    def give_custom_gift(gift_name):
        """
            Función para dar un regalo personalizado a Monika.

            """
        if gift_name.endswith(".gift") or gift_name.endswith(".txt"):
            filepath = os.path.join(renpy.config.basedir, 'characters', gift_name)

            with open(filepath, "a") as f:
                pass

screen give_custom_gift_screen():
    tag menu

    add Solid("#000000c0") at gift_bg_fadein

    frame at gift_frame_appear:
        xalign 0.5
        yalign 0.25
        xsize 960
        ysize 320
        background Frame("gui/frame.png", 960, 64)
        padding (0, 0, 0, 0)

        has vbox
        spacing 24
        xalign 0.5
        yalign 0.5

        hbox:
            spacing 32
            xalign 0.5
            text "Escreva o nome do presente para Monika\n(incluye la extensión '.gift' o 'txt'):" xalign 0.5 size 24 color "#FFD9E8" outlines [(2, "#000", 0, 0)] at gift_text_appear
            textbutton "Dar presente":
                at gift_button_appear
                action [Function(give_custom_gift, gift_input), Return()]
                style "gift_button_modern"
            textbutton "Retornar":
                at gift_button_appear
                action Return()
                style "gift_button_modern"

        input value VariableInputValue("gift_input") length 999 xalign 0.5 xsize 420 color "#333" outlines [(1, "#FFD9E8", 0, 0)] at gift_input_appear


transform gift_bg_fadein:
    alpha 0.0
    linear 0.3 alpha 1.0

transform gift_frame_appear:
    alpha 0.0
    zoom 0.9
    linear 0.25 alpha 1.0 zoom 1.0

transform gift_text_appear:
    alpha 0.0
    yoffset 20
    linear 0.3 alpha 1.0 yoffset 0

transform gift_input_appear:
    alpha 0.0
    xoffset -30
    linear 0.3 alpha 1.0 xoffset 0

transform gift_button_appear:
    alpha 0.0
    yoffset 20
    linear 0.2 alpha 1.0 yoffset 0

style gift_button_modern is button:
    xsize 180
    ysize 48
    font "gui/font/RifficFree-Bold.ttf"
    size 20
    color "#fff"
    hover_color "#FFD9E8"
    outlines [(2, "#b59", 0, 0)]