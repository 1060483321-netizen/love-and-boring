image bg gate = im.Scale("images/bg_gate.png", 1600, 900)
image bg campus = im.Scale("images/bg_campus.png", 1600, 900)
image bg dorm = im.Scale("images/bg_dorm.png", 1600, 900)
image bg classroom = im.Scale("images/bg_classroom.png", 1600, 900)
image bg canteen = im.Scale("images/bg_canteen.png", 1600, 900)
image cg canteen rescue = im.Scale("images/cg_canteen_bc.png", 1600, 900)

image zs normal = Transform("images/zhishui.png", zoom=0.58)
image xk normal = Transform("images/xiaokui.png", zoom=0.58)
image zm normal = Transform("images/zhongmang.png", zoom=0.26)
image bc normal = Transform("images/biecou.png", zoom=0.27)
image fz normal = Transform("images/feizao.png", zoom=0.50)
image ywm normal = Transform("images/yangwenming.png", zoom=0.56)
image ctpf normal = Transform("images/ctpf.png", zoom=0.28)

transform char_right:
    xalign 0.50
    yalign 1.0

transform char_left:
    xalign 0.50
    yalign 1.0

transform char_center:
    xalign 0.50
    yalign 1.0

transform cg_center:
    xalign 0.50
    yalign 0.50
