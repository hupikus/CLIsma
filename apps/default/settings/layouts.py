from integration.loghandler import Loghandler
from worldglobals import worldglobals
from type.colors import Colors

from fastconfig import Wmconfig, Compatconfig

# Temporary code, remapping a small number to increase the resolution around 1.0
def power_map(x, k = 1):
    d = x - 1.0
    return 1.0 + (1.0 if d >= 0 else -1.0) * (abs(d) ** k)

from singletons import Singletons
class Layouts:

    def __init__(self, settings, ui):
        self.sett = settings
        self.ui = ui
        self.path = "zero"

        self.wm = Singletons.Wm


    def loadState(self, path):
        ui = self.ui
        newline = (True, "newline", 1)
        if path == "zero":
            ui.clickableArt("performance", self.sett.submenu, 0, 0, ["", "/-/-\\", "/ o->", "\\-/-/", "  Performance  "], align = 1)
            ui.clickableArt("input", self.sett.submenu, 0, 0, ["  \\  ", "/-/-\\", "| ! |", "\\___/", "     Input     "], align = 1)
            ui.clickableArt("customization", self.sett.submenu, 0, 0, ["  /\\  ", " _||_ ", "| || |", "|-\\/-|", " Customization "], align = 1)
            ui.clickableArt("apps", self.sett.submenu, 0, 0, ["  _|_ ", " |\\|/|", " | V |", " |---|", " Applications "], align = 1)
            ui.clickableArt("security", self.sett.submenu, 0, 0, ["_____", "| - |", "| o |", "I---I", "   Security   "], align = 1)
            ui.clickableArt("compatibility", self.sett.submenu, 0, 0, ["  .  ", " /-\\ ", "/\\_/\\", "  |  ", " Compatibility"], align = 1)

            ui.list("list", ("input", "performance", "customization", "security", "apps", "compatibility"), 0, 0, self.sett.height, self.sett.width, 1, 2, fitAll = True, vertical = False)

            ui.remove("back", type = "tapArts")

        else:
            if self.path == "zero":
                ui.clickableArt("back", self.sett.up, 0, 0, ["Back"])

            if path == "performance":
                ui.textLine("title0", "Refresh Rate", 0, 0, attr = Colors.FXBold)

                #FPS slider
                ui.slider("FPS", self.FPSlider_update, 0, 0, 30, (worldglobals.framerate // 5) - 1)
                ui.textLine("FPSTitle", "Framerate", 0, 0)

                ui.textLine("FPSText", str(worldglobals.framerate), 0, 0)

                #process slider
                if worldglobals.processrate < 5:
                    rate = worldglobals.processrate - 1
                else:
                    rate = (worldglobals.processrate // 5) + 3
                ui.slider("TICK", self.TICKlider_update, 0, 0, 44, rate)
                ui.textLine("TICKTitle", "Tickrate", 0, 0)

                ui.textLine("TICKText", str(worldglobals.processrate), 0, 0)

                ui.textLine("title1", "Optimizations", 0, 0, attr = Colors.FXBold)
                ui.textLine("StrText", "Interlaced Desktop Refresh", 0, 0)
                ui.radioButton("StrRadio", self.strUpdate, 0, 0, False)


                elements = (
                "title0", newline, "FPSTitle", (True, "space", 2, 2), newline, "FPSText", (True, "glue", 1), "FPS", newline,
                "TICKTitle", (True, "space", 2, 2), newline, "TICKText", (True, "glue", 1), "TICK", newline, newline,
                "title1", newline,  (True, "glue", 3), "StrText", (True, "space", 1, 2), "StrRadio"
                )

                ui.list("list", elements, 3, 0, self.sett.height, self.sett.width, 1, 2, fitAll = True, vertical = False)

            elif path == "customization":
                ui.textLine("title0", "Mouse Cursor", 0, 0, attr = Colors.FXBold)

                # Set mouse trail length
                ui.slider("TRAIL", self.trailider_update, 0, 0, 18, Wmconfig.wm.trailength)
                ui.textLine("TRAitle", "Trail length", 0, 0)

                ui.textLine("TRAILext", str(Wmconfig.wm.trailength), 0, 0)

                # Cursor color
                cursorColor = ()
                if Colors.colorPosibility:
                    ui.textLine("CursorColorTitle", "Color", 0, 0)
                    txt = ("   ", "   ")
                    ui.clickableArt("color0", self.set_cursor_color, 0, 0, ("   No  ", " Color "), attr = Colors.colorPair(57))
                    for i in range(1, 8):
                        ui.clickableArt("color" + str(i), self.set_cursor_color, 0, 0, txt, attr = Colors.colorPair(8 * i + 7))
                    cursorColor = tuple("color" + str(i) for i in range(1, 8))

                elements = (
                "title0", newline, "TRAitle", newline, "TRAILext", (True, "glue", 1), "TRAIL", newline, newline,
                "CursorColorTitle", newline, "color0") + cursorColor

                ui.list("list", elements, 3, 0, self.sett.height, self.sett.width, 1, 2, fitAll = True, vertical = False)

            elif path == "input":

                # Set mouse trail length
                ui.slider("SPEED", self.mousepeed_update, 0, 0, 22, 11)
                ui.textLine("title", "Mouse sensivity", 0, 0)

                ui.textLine("Lext", "1.0", 0, 0)

                elements = (
                "title", newline, "Lext", (True, "glue", 1), "SPEED"
                )

                ui.list("list", elements, 3, 0, self.sett.height, self.sett.width, 1, 2, fitAll = True, vertical = False)

            elif path == "compatibility":
                ui.textLine("title0", "Framebuffer background mode", 0, 0, attr = Colors.FXBold)
                ui.art("desc", [
                    "This mode is suggested when using",
                    "a framebuffer program acting as a",
                    "dynamic background for bare tty.",
                    "May reduce flickering."
                    ], 0, 0, attr = Colors.FXPale)
                ui.textLine("flav1", "Enable FB background mode", 0, 0)
                ui.radioButton("radio1", self.fbmode, 0, 0, False)

                elements = ("title0", newline, "desc", (True, "newline", 4), (True, "glue", 2), "flav1", "radio1")

                ui.list("list", elements, 2, 0, self.sett.height, self.sett.width, 1, 2, fitAll = True, vertical = False)

        self.path = path


    def clearState(self):
        self.ui.removeRecursive("list")

    # UI events

    def FPSlider_update(self, name, val):
        FPSlider = (val + 1) * 5
        worldglobals.framerate = FPSlider
        worldglobals.framedelta = 1 / FPSlider
        FPSlider = str(FPSlider)
        self.ui.setText("FPSText", FPSlider, type = "txts")
        Loghandler.Log(f"FPS changed to {FPSlider}")

    def TICKlider_update(self, name, val):
        if val < 4:
            self.TickSlider = val + 1
        else:
            self.TickSlider = (val - 3) * 5
        worldglobals.processrate = self.TickSlider
        worldglobals.processdelta = 1 / self.TickSlider
        self.TickSlider = str(self.TickSlider)
        self.ui.setText("TICKText", self.TickSlider, type = "txts")
        Loghandler.Log(f"Tickrate changed to {self.TickSlider}")

    def trailider_update(self, name, val):
        Wmconfig.setTrailLength(val)
        val = str(val)
        self.ui.setText("TRAILext", val, type = "txts")
        Loghandler.Log(f"Trail length changed to {val}")

    def mousepeed_update(self, name, val):
        realval = round(float(1.0 + (val - 11) * 0.2), 1)
        if val < 11:
            realval = float(val / 13) + 0.04
        mapped_val = round(power_map(realval, 1.6), 2)
        self.ui.setText("Lext", str(mapped_val), type = "txts")
        Wmconfig.setMouseSensivity(mapped_val)

    def set_cursor_color(self, name, button, device_id):
        val = int(name[-1])
        wm = self.wm
        wm.pointers[device_id].color = Colors.colorPair(val)

    def strUpdate(self, name, val, button, device_id):
        Wmconfig.setDesktopRefresh(val)



    def fbmode(self, name, val, button, device_id):
        Compatconfig.BFMode(val)
