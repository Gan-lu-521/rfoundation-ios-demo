# iPhone 上运行 AR Foundation Demo — 操作清单

生成时间：2026-12-09
项目路径：`E:\作业\虚拟\arfoundation-samples-5.1\arfoundation-samples-5.1`

核心思路：**Windows 项目 → GitHub 云端 Mac 编译出未签名 IPA → Windows 上用 Sideloadly + 免费 Apple ID 签名 → 数据线装进 iPhone**。全程不需要 Mac，不需要付费开发者账号，不需要改你本机的 Unity 版本。

---

## 一、已经帮你做完的部分（不用管）

| 项目 | 状态 |
|---|---|
| 云构建工作流 `.github/workflows/ios-build.yml` | 已写好并核对官方文档；云端临时换成国际版 `2022.3.62f3`，本地仍是 `2022.3.62f3c1`，一个字没动 |
| 场景精简脚本 `Scripts/filter_ios_scenes.py` | 已写好并实测；把 43 个场景过滤成 4 个基础场景（MenuLoader / Menu / Check Support / SimpleAR），避开需要付费账号的高级场景 |
| 换行规则 `.gitattributes` | 已配置 `.sh` / `.py` / `.yml` 强制 LF，避免 Mac 构建机报错 |
| Git 仓库 | 已 `git init` 并完成 2 次本地提交，工作区干净（共 1235 个文件） |
| 许可证文件 | 已确认存在于 `C:\ProgramData\Unity\Unity_lic.ulf`（只读检查，未改动） |

你只需要做下面 4 步。

---

## 二、第 1 步：把项目推到 GitHub

1. 注册 / 登录 GitHub：<https://github.com>
2. 点右上角 `+` → **New repository**
   - Repository name 随便填，例如 `arfoundation-ios-demo`
   - **不要勾选** "Add a README file"、"Add .gitignore"、"Add a license" —— 必须建一个**完全空的仓库**，否则推送会被拒绝
   - 可见性选 **Private**（私有）或 Public 都行；私有免费额度够用
3. 在项目目录打开命令行（Git Bash 或 PowerShell），依次执行：

```bash
cd /e/作业/虚拟/arfoundation-samples-5.1/arfoundation-samples-5.1
git remote add origin https://github.com/你的账号/仓库名.git
git push -u origin main
```

如果 `git push` 提示输入用户名密码：用户名填 GitHub 账号，密码要填 **Personal Access Token**（不是登录密码）。生成方式：GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token，勾选 `repo` 权限，复制生成的 token 当密码用。

---

## 三、第 2 步：配置 3 个 Secret

GitHub 仓库页面 → **Settings** → 左侧 **Secrets and variables** → **Actions** → **New repository secret**，逐个添加：

| Secret 名称 | 值 | 怎么拿 |
|---|---|---|
| `UNITY_LICENSE` | 许可证文件的**全部文本** | 用记事本打开 `C:\ProgramData\Unity\Unity_lic.ulf`（文件在 C 盘，只读打开，**不要下载或移动它**），`Ctrl+A` 全选、`Ctrl+C` 复制，粘贴到 Value 框。是一段 XML 文本，不要改格式 |
| `UNITY_EMAIL` | Unity 账号邮箱 | 你激活 Unity 时用的邮箱 |
| `UNITY_PASSWORD` | Unity 账号密码 | 上面那个账号的密码 |

复制完 `.ulf` 之后，**在 Unity Hub 右上角头像处退出登录（Sign out）**——个人许可证是席位制的，本机不退登会占用席位，导致云端激活失败。

### ⚠️ 一个必须知道的坑：中国版账号 vs 国际版账号

你本机的编辑器是 `2022.3.62f3c1`（中国版，unity.cn 账号体系），而云端装的是国际版 `2022.3.62f3`（unity.com 账号体系）。这两套账号早期不互通，现在虽有绑定关系，但仍有人遇到"中国版许可证登录国际版提示未激活"。

**如果云端构建在许可证这一步失败**，解决办法是：
1. 注册或使用一个 **unity.com** 账号（国际版）
2. 用国际版 Unity Hub 登录它 → Preferences → Licenses → Add → **Get a free personal license**，生成一份新的 `.ulf`
3. 把新 `.ulf` 的内容替换到 `UNITY_LICENSE` 这个 Secret 里，重新跑构建

大多数情况下 GameCI 能用现有许可证直接激活成功（许可证本身不绑定编辑器版本和平台），这一步只是备用方案。

---

## 四、第 3 步：触发云构建，下载 IPA

1. GitHub 仓库页面 → **Actions** 标签
2. 左侧选 **Build iOS demo (unsigned IPA)** → 右侧 **Run workflow** → 分支选 `main` → 点绿色 **Run workflow**
3. 等待 15–30 分钟（第一次要装 Unity 编辑器，会更久）。页面会实时显示日志
4. 跑完后，在本次运行页面最下方 **Artifacts** 处下载 **`ARFoundationDemo-unsigned`**（是个 zip）
5. 解压得到 **`ARFoundationDemo-unsigned.ipa`** —— 这就是未签名的安装包

---

## 五、第 4 步：Windows 上侧载到 iPhone

### 准备 Sideloadly

- 官网下载：<https://sideloadly.io/> → 下载 **Windows 64-bit**（约 137 MB）
- 我已把安装包下载到 **`E:\Unity\AR\SideloadlySetup64.exe`**（v0.80.0，约 137 MB），直接双击即可安装；本次任务所有下载统一放 `E:\Unity\AR`，不要放 C 盘
- 安装前注意：如果你装过**微软商店版**的 iTunes 或 iCloud，要先卸载，再去苹果官网装网页版 iTunes（Sideloadly 要求）
- 说明：Sideloadly 安装时默认会写 `C:\Users\lenovo\AppData\Local\Programs`，这是软件自身的默认安装行为，我无法替你改；如果你要严格遵守"不写 C 盘"，可以在安装时选择自定义路径到 D 盘，但部分配置仍可能落在 C 盘用户目录，这是该软件的固有行为

### 签名安装

1. iPhone 用数据线连接电脑，手机上弹窗点 **信任此电脑**
2. 打开 Sideloadly，把 `ARFoundationDemo-unsigned.ipa` 拖进窗口
3. 在 **Apple ID** 栏填你的免费 Apple ID 邮箱
   - 密码建议用 **App 专用密码**（在 <https://appleid.apple.com> → 登录与安全 → App 专用密码 生成），比直接填账户密码稳
4. 保持默认 **Apple ID sideload** 模式，点 **Start**
5. 等进度条走完，iPhone 上会出现新 App

### 首次启动要在手机上信任证书

iPhone → **设置 → 通用 → VPN 与设备管理** → 点你的 Apple ID 对应的描述文件 → **信任**。不做这步 App 会打不开。

---

## 六、装好之后：7 天续签

免费 Apple ID 签的包 **7 天后会过期打不开**。两个办法：

- **自动续签**：Sideloadly 设置里开启 auto-refresh（自动刷新），电脑保持开机、手机同 WiFi 或插线，它会在到期前自动重签
- **手动续签**：7 天后把手机插上电脑，把 IPA 再拖进 Sideloadly 点一次 Start

注意：一台设备最多同时装 **3 个**自签 App（Sideloadly 自己也算一个），超了要先删旧的。

---

## 七、出问题怎么排查

| 现象 | 原因 / 解决 |
|---|---|
| Actions 里许可证激活失败 | 看第三节"中国版账号 vs 国际版账号"，换国际版账号生成的 `.ulf` |
| 构建报 `Target not eligible` / 版本找不到 | 工作流里版本是 `2022.3.62f3`，已核对国际版确实存在；若仍失败把日志贴给我 |
| 构建很慢或超时 | 已把场景精简到 4 个；首次装编辑器慢是正常的，后续有缓存会快很多 |
| Sideloadly 提示Apple ID 错误 | 用 App 专用密码；确认 Apple ID 没开启双重认证拦截，或关闭"隐藏我的邮箱" |
| 装上了但一打开就闪退 | 没信任证书，回第六节操作；或该场景需要付费 capability（高级场景已剔除，基础场景不会有这问题） |
| 打不开提示"已完成" | 7 天到期了，重新签一次 |

---

## 八、能跑 / 不能跑的场景

工作流只保留了 4 个场景：`MenuLoader`、`Menu`、`Check Support`、`SimpleAR`。

- ✅ 能跑：平面检测、点击放置物体、设备支持检查 —— 免费签名足够
- ❌ 跑不了：`ARCollaborationData`（多人协作）、`ARGeoAnchors`（地理锚点）—— 这些要付费 Apple Developer Program（¥688/年）和额外 capability，已从构建列表里剔除

这就是当前"只有 iPhone + Windows、无 Mac、无付费账号、不改本地版本"四个限制下的唯一可行路线。
