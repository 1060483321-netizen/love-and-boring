项目根目录：
C:\Users\Administrator\Desktop\恋与没意思\恋与没意思项目

运行方式：
1. 打开 G:\renpy\renpy-8.5.2-sdk\renpy.exe
2. 在启动器里把 Projects Directory 指向：
   C:\Users\Administrator\Desktop\恋与没意思
3. 选择“恋与没意思项目”运行

当前已接入：
- 存档目录固定 config.save_directory
- 章节变量 current_chapter
- 好感度：止水 / 小葵 / 种芒
- 主角属性：智力 / 魅力 / 健康
- after_load 兼容入口

后续更新建议：
- 新章节只新增 label，不轻易删除旧 label
- 新变量统一用 default
- 大版本更新时提升 save_version，并在 after_load 中做迁移
