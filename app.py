from nicegui import ui
import os
playercount = 0
sugar_cookie = False
chocolate_chip_cookie = False
oatmeal_cookie = False
peanut_butter_cookie = False
gingerbread_man = False
macaroon_cookies = False
coconut_cookies = False
macadamia_nut_cookies = False
white_chocolate_cookies = False
milk_chocolate_cookies = False
double_chip_cookies = False
white_chocolate_macadamia_nut_cookies = False
dark_chocolate_coated_cookies = False
white_chocolate_coated_cookies = False
eclipse_cookie = False
zebra_cookie = False
stroopwafels = False
empire_biscuit = False
madeleine_cookie = False
palmier_cookie = False
palets_cookie = False
sables_cookie = False
ladyfinger_cookie = False
tuilies = False
checker_cookies = False
butter_cookie = False
gingersnap_cookie = False
cinnamon_cookie = False
vanity_cookie = False
cigar_cookie = False
pinwheel_cookie = False
fudge_square = False
shortbread_cookie = False
caramel_cookie = False
diabetes = False
Darsh = False
def get_score(cookietype):
        global playercount,chocolate
        if cookietype =="cookie":
                playercount = playercount+1
        elif cookietype =="chocolate chip cookie":
                playercount = playercount+2 
        elif cookietype == "sugar cookie":
                playercount = playercount+3
        elif cookietype == "oatmeal cookie":
                playercount = playercount + 4
        elif cookietype == "peanut butter cookie":
                playercount = playercount+5
        elif cookietype =="gingerbread man":
               playercount = playercount +6
        elif cookietype =="macaroon cookies":
               playercount = playercount +7
        elif cookietype =="coconut cookies":
               playercount = playercount +8
        elif cookietype =="macadamia nut cookies":
               playercount = playercount +10
        elif cookietype =="white chocolate cookies":
               playercount = playercount +11
        elif cookietype =="milk chocolate cookies":
               playercount = playercount +12
        elif cookietype =="double chip cookies":
               playercount = playercount +13
        elif cookietype =="white chocolate macadamia nut cookie":
               playercount = playercount +14
        elif cookietype =="dark chocolate coated cookies":
               playercount = playercount +15
        elif cookietype =="white chocolate coated cookies":
               playercount = playercount +16
        elif cookietype =="eclipse cookie":
               playercount = playercount +17
        elif cookietype =="zebra cookie":
               playercount = playercount +18
        elif cookietype =="stroopwafels":
               playercount = playercount +19
        elif cookietype =="empire biscuit":
               playercount = playercount +20
        elif cookietype =="madeleine":
               playercount = playercount +21
        elif cookietype =="palmier":
               playercount = playercount +22
        elif cookietype =="palets":
               playercount = playercount +23
        elif cookietype =="sables":
               playercount = playercount +24
        elif cookietype =="ladyfinger":
               playercount = playercount +25
        elif cookietype =="tuilies":
               playercount = playercount +26
        elif cookietype =="checker":
               playercount = playercount +27
        elif cookietype =="butter":
               playercount = playercount +28
        elif cookietype =="gingersnap":
               playercount = playercount +29
        elif cookietype =="cinnamon":
               playercount = playercount +30
        elif cookietype =="vanity":
               playercount = playercount +31
        elif cookietype =="cigar":
               playercount = playercount +32
        elif cookietype =="pinwheel":
               playercount = playercount +33
        elif cookietype =="fudge square":
               playercount = playercount +34
        elif cookietype =="shortbread cookie":
               playercount = playercount +35
        elif cookietype =="caramel":
               playercount = playercount +36
        elif cookietype =="diabetes":
               playercount = playercount +37
        elif cookietype =="darsh":
               playercount = playercount +38
        ui.notify(playercount)
        make_button()
def make_button():
        global playercount,cookie,chocolate,chocolate_chip_cookie,sugar_cookie,sugar,oatmeal_cookie,oatmeal,peanutbutter,peanut_butter_cookie,gingerbread_man,macaroon_cookies,coconut_cookies,macadamia_nut_cookies,white_chocolate_cookies,milk_chocolate_cookies,double_chip_cookies,white_chocolate_macadamia_nut_cookies,dark_chocolate_coated_cookies,white_chocolate_coated_cookies,eclipse_cookie,zebra_cookie,stroopwafels,empire_biscuit,madeleine_cookie,palmier_cookie,palets_cookie,sables_cookie,ladyfinger_cookie,tuilies,checker_cookies,butter_cookie,gingersnap_cookie,cinnamon_cookie,vanity_cookie,cigar_cookie,pinwheel_cookie,fudge_square,shortbread_cookie,caramel_cookie,diabetes,Darsh  
        if playercount == 0:
                cookie = ui.image('Cookie.jpg').classes('w-32 cursor-pointer')
                cookie.on('click', lambda: get_score("cookie"))
        if playercount >= 10 and chocolate_chip_cookie == False:
                chocolate = ui.image('chocolatechipcookie.jpeg').classes('w-32 cursor-pointer')
                chocolate.on('click', lambda:get_score("chocolate chip cookie"))
                chocolate_chip_cookie = True
        if playercount >= 30 and sugar_cookie == False:
                sugar = ui.image('sugarcookie.jpg').classes('w-32 cursor-pointer')
                sugar.on('click', lambda:get_score("sugar cookie"))
                sugar_cookie = True
        if playercount >= 60 and oatmeal_cookie == False:
                oatmeal = ui.image('oatmealcookie.png').classes('w-32 cursor-pointer')
                oatmeal.on('click', lambda:get_score("oatmeal cookie"))
                oatmeal_cookie = True
        if playercount >= 120 and peanut_butter_cookie == False:
                peanutbutter = ui.image('peanutbutter.jpg').classes('w-32 cursor-pointer')
                peanutbutter.on('click', lambda:get_score("peanut butter cookie"))
                peanut_butter_cookie = True
        if playercount >= 200  and gingerbread_man== False:
                gingerbread= ui.image('gingerbreadman.jpeg').classes('w-32 cursor-pointer')
                gingerbread.on('click',lambda:get_score("gingerbread man"))
                gingerbread_man= True
        if playercount >= 300  and macaroon_cookies == False:
                macaroon= ui.image('macaroon.jpeg').classes('w-32 cursor-pointer')
                macaroon.on('click',lambda:get_score("macaroon cookies"))
                macaroon_cookies=  True
        if playercount >= 450  and coconut_cookies == False:
                coconut = ui.image('coconutcookie.jpeg').classes('w-32 cursor-pointer')
                coconut.on('click',lambda:get_score("coconut cookies"))
                coconut_cookies= True
        if playercount >= 570  and macadamia_nut_cookies == False:
                macadamianut= ui.image('macadamianut.jpeg').classes('w-32 cursor-pointer')
                macadamianut.on('click',lambda:get_score("macadamia nut cookies"))
                macadamia_nut_cookies = True
        if playercount >= 700  and white_chocolate_cookies == False:
                whitechocolat= ui.image('whitechocolate.jpeg').classes('w-32 cursor-pointer')
                whitechocolat.on('click',lambda:get_score("white chocolate cookies"))
                white_chocolate_cookies= True
        if playercount >=953  and milk_chocolate_cookies== False:
                milkchocolat= ui.image('milkchocolate.jpeg').classes('w-32 cursor-pointer')
                milkchocolat.on('click',lambda:get_score("milk chocolate cookies"))
                milk_chocolate_cookies= True
        if playercount >= 1204  and double_chip_cookies== False:
                doublechip= ui.image('doublechip.jpeg').classes('w-32 cursor-pointer')
                doublechip.on('click',lambda:get_score("double chip cookies"))
                double_chip_cookies= True
        if playercount >= 1500  and white_chocolate_macadamia_nut_cookies == False:
                whitechocolatemacadamianut= ui.image('whitechocomacadamia.jpeg').classes('w-32 cursor-pointer')
                whitechocolatemacadamianut.on('click',lambda:get_score("white chocolate macadamia nut cookie"))
                white_chocolate_macadamia_nut_cookies= True
        if playercount >= 1700  and dark_chocolate_coated_cookies== False:
                darkccoated= ui.image('dark coated.jpeg').classes('w-32 cursor-pointer')
                darkccoated.on('click',lambda:get_score("dark chocolate coated cookies"))
                dark_chocolate_coated_cookies = True
        if playercount >= 2000  and white_chocolate_coated_cookies== False:
                whiteccoated= ui.image('white chocolate coated.jpeg').classes('w-32 cursor-pointer')
                whiteccoated.on('click',lambda:get_score("white chocolate coated cookies"))
                white_chocolate_coated_cookies= True
        if playercount >= 2600  and eclipse_cookie == False:
                eclipse = ui.image('eclipse.jpeg').classes('w-32 cursor-pointer')
                eclipse.on('click',lambda:get_score("eclipse cookie"))
                eclipse_cookie = True
        if playercount >= 3400  and zebra_cookie== False:
                zebra = ui.image('zebra.png').classes('w-32 cursor-pointer')
                zebra.on('click',lambda:get_score("zebra cookie"))
                zebra_cookie= True
        if playercount >= 3600  and stroopwafels == False:
                Stroopwafels= ui.image('stroopwafel.jpeg').classes('w-32 cursor-pointer')
                Stroopwafels.on('click',lambda:get_score("stroopwafels"))
                stroopwafels= True
        if playercount >= 4300  and empire_biscuit == False:
                empirebiscuits= ui.image('empire.jpeg').classes('w-32 cursor-pointer')
                empirebiscuits.on('click',lambda:get_score("empire biscuit"))
                empire_biscuit= True
        if playercount >= 5050  and madeleine_cookie == False:
                Madeleines= ui.image('madeleine.jpeg').classes('w-32 cursor-pointer')
                Madeleines.on('click',lambda:get_score("madeleine"))
                madeleine_cookie= True
        if playercount >= 6003  and palmier_cookie == False:
                Palmiers= ui.image('palmier.jpeg').classes('w-32 cursor-pointer')
                Palmiers.on('click',lambda:get_score("palmier"))
                palmier_cookie=True
        if playercount >= 7580  and palets_cookie== False:
                Palets= ui.image('palet.jpeg').classes('w-32 cursor-pointer')
                Palets.on('click',lambda:get_score("palets"))
                palets_cookie= True
        if playercount >= 9000  and sables_cookie== False:
                Sables= ui.image('sables.jpeg').classes('w-32 cursor-pointer')
                Sables.on('click',lambda:get_score("sables"))
                sables_cookie= True
        if playercount >= 10000  and ladyfinger_cookie == False:
                Ladyfingers= ui.image('ladyfinger.jpeg').classes('w-32 cursor-pointer')
                Ladyfingers.on('click',lambda:get_score("ladyfinger"))
                ladyfinger_cookie= True
        if playercount >= 15000 and tuilies== False:
                Tuiles= ui.image('tuile.jpeg').classes('w-32 cursor-pointer')
                Tuiles.on('click',lambda:get_score("tuilies"))
                tuilies= True
        if playercount >= 24000 and checker_cookies== False:
                checkers= ui.image('checker.jpeg').classes('w-32 cursor-pointer')
                checkers.on('click',lambda:get_score("checker"))
                checker_cookies= True
        if playercount >= 40000  and butter_cookie== False:
                Butter= ui.image('butter.jpeg').classes('w-32 cursor-pointer')
                Butter.on('click',lambda:get_score("butter"))
                butter_cookie= True
        if playercount >= 70000 and gingersnap_cookie == False:
                Gingersnaps= ui.image('gingersnap.jpeg').classes('w-32 cursor-pointer')
                Gingersnaps.on('click',lambda:get_score("gingersnap"))
                gingersnap_cookie= True
        if playercount >= 95000  and cinnamon_cookie == False:
                Cinnamon= ui.image('cinnamon.jpeg').classes('w-32 cursor-pointer')
                Cinnamon.on('click',lambda:get_score("cinnamon"))
                cinnamon_cookie= True
        if playercount >= 100000  and vanity_cookie == False:
                Vanity= ui.image('vanity.jpeg').classes('w-32 cursor-pointer')
                Vanity.on('click',lambda:get_score("vanity"))
                vanity_cookie= True
        if playercount >= 104700  and cigar_cookie == False:
                Cigars= ui.image('cigar.jpeg').classes('w-32 cursor-pointer')
                Cigars.on('click',lambda:get_score("cigar"))
                cigar_cookie= True
        if playercount >= 144003 and pinwheel_cookie == False:
                Pinwheel= ui.image('pinwheel.jpeg').classes('w-32 cursor-pointer')
                Pinwheel.on('click',lambda:get_score("pinwheel"))
                pinwheel_cookie= True
        if playercount >= 222334  and fudge_square == False:
                Fudge= ui.image('fudge.jpeg').classes('w-32 cursor-pointer')
                Fudge.on('click',lambda:get_score("fudge square"))
                fudge_square= True
        if playercount >= 444006 and shortbread_cookie== False:
                Shortbread= ui.image('shortbread.jpeg').classes('w-32 cursor-pointer')
                Shortbread.on('click',lambda:get_score("shortbread cookie"))
                shortbread_cookie = True 
        if playercount >= 999983 and caramel_cookie == False:
                Caramel= ui.image('caramel.jpeg').classes('w-32 cursor-pointer')
                Caramel.on('click',lambda:get_score("caramel"))
                caramel_cookie = True
        if playercount >= 100000000000000000000000000000000000  and diabetes == False:
                Diabetes= ui.image('diabetes.jpg').classes('w-32 cursor-pointer')
                Diabetes.on('click',lambda:get_score("diabetes"))
                diabetes = True
        if playercount >= 10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000  and darsh == False:
                Darsh = ui.image('darsh.png').classes('w-32 cursor-pointer')
                Darsh.on('click',lambda:get_score("darsh"))
                Darsh  = True
make_button()
ui.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))


