default save_version = 5
default current_chapter = 1

default affection_zhishui = 0
default affection_xiaokui = 0
default affection_zhongmang = 0
default affection_ctpf = 0
default affection_bc = 0
default met_sy = False
default sy_encounter_outcome = ""
default met_ywm = False
default met_fz = False

default route_locked = False
default chapter_2_unlocked = False

define me = Character("我", color="#ffbdd5")
define unk = Character("？？？", color="#f3f5f7")
define zs = Character("止水", color="#c9ddff")
define xk = Character("小葵", color="#ffe0a9")
define zm = Character("种芒", color="#d5f0cd")
define bc = Character("别凑", color="#d9e2ff")
define fz = Character("肥皂", color="#d4ffd7")
define ywm = Character("杨文明", color="#d7d7d7")
define ctpf = Character("茶汤泡饭", color="#ffd0df")
define n = Character(None)

init python:
    if "stat_hud" in config.overlay_screens:
        config.overlay_screens.remove("stat_hud")
    if "story_decor" in config.overlay_screens:
        config.overlay_screens.remove("story_decor")

label after_load:
    if save_version < 5:
        $ save_version = 5
        $ affection_bc = getattr(store, "affection_bc", 0)
    return
