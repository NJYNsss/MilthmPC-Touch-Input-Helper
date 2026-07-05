# my English is poor so if you check any syntax error from my words please don't be angry orz
import tkinter as tk
import json
import pathlib
from pathlib import Path
import os

# reading settings
wd = tk.Tk()
# st = {"window_w": 1920, "window_h": 1080, "window_name": "我是雨丝"}
st = {"window_w": wd.winfo_screenwidth(), "window_h": wd.winfo_screenmmheight() - 10, "window_name": "我是雨丝"}
stp = "./mptih_st.json" # settings file's path
stc = True
if not os.path.exists(stp):
    with open(stp, "w", encoding = "utf-8") as stf:
        json.dump(st, stf, ensure_ascii = False, indent = 4)
        stc = False
if stc:
	with open(stp, "r", encoding = "utf-8") as stf:
		stj = json.loads(stf.read())
		# change settings according the file
		if "window_w" in stj:
			st["window_w"] = stj["window_w"]
		if "window_h" in stj:
			st["window_h"] = stj["window_h"]
		if "window_name" in stj:
			st["window_name"] = stj["window_name"]

# create window to get user's touch input
wd.geometry(str(st["window_w"]) + 'x' + str(st["window_h"])
             + '+' + str((wd.winfo_screenwidth() - st["window_w"]) // 2)
             + '+' + str((wd.winfo_screenheight() - st["window_h"]) // 2))
wd.title(st["window_name"])
# wd.attributes("-alpha", 0.01)
# wd.config(background = "#00000000")
wd.config(background = "black")
wd.wm_attributes("-transparentcolor", "black")
exitbutton = tk.Button(wd, text = "退出", command = wd.quit(), bg = "white", fg = "black", cursor = "hand2")
exitbutton.pack(anchor = "w")
pass # someone said this is a kind of cheating behavior so ...
wd.mainloop()