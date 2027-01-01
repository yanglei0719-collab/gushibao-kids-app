# 古诗宝贝（gushibao-kids-app）

面向 3–8 岁儿童的离线古诗、识字与成语故事学习应用。无需联网即可使用，内嵌中文真人语音，适合手机、平板与电视大屏。

## 功能模块

- 📖 古诗：34 首精选，拼音注音、逐句点读、背诵与「已学会 / 还没学」分组（长按标记，学习进度持久化）
- 🔤 看图识字：500 个常用字，9 类主题分组、拼音/汉字搜索、听音找字
- 🀄 成语故事：19 个成语 + 9 个课本/传统故事，文字、插画、分段朗读与寓意
- 🏛️ 国学：三字经、千字文、弟子规、二十四节气
- ⭐ 家长中心：学习统计与朗读设置

## 目录结构

- `gen_v5.py`：主生成脚本，产出单文件 HTML
- `build_embedded.py`：把语音合成结果内嵌为 base64 MP3
- `gen500.py`：500 常用字表与注音生成
- `tts_server.py`：局域网 edge-tts 语音代理（开发调试用，无需密钥）
- `gushibao.html`：最终离线单文件（含内嵌语音）
- `古诗宝贝-yl-20260928-v16.apk`：Android 最终版 APK（versionName 3.5）
- `app_src/`：Android 工程源码
- `3-5岁大屏益智成长平台-设计建议书-yl-20260925-v1.docx`：原始设计建议书

## 构建步骤

1. 安装 Python 3 及依赖 `pypinyin`、`edge-tts`；
2. 运行 `python gen_v5.py` 生成单文件 HTML；
3. 用 Android Studio / Gradle 打开 `app_src/`，执行 `build_apk.bat` 打包 APK。

## 数据与素材说明

古诗与成语故事文本取自公有领域传统文化内容；拼音由 pypinyin 生成；语音由 edge-tts 合成；界面与插画为本项目的 HTML/SVG 实现。仅供家庭与个人学习使用。
## 构建补充说明

- 为避免仓库重复存放 24 MB 内嵌语音资源，`app_src/app/src/main/assets/gushibao.html` 未单独提交；打包前请将根目录 `gushibao.html` 复制到该路径。
- `app_src/build_apk.bat` 中的 `JAVA_HOME`、`ANDROID_HOME`、`GRADLE` 为本机历史路径，迁移到其他电脑时请按实际 JDK / Android SDK / Gradle 位置修改。
