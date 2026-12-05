# mowrt 25.12 固件（GitHub Actions 云编译）

基于 GitHub Actions 一键编译 [OpenWrt 25.12.6](https://github.com/openwrt/openwrt) 并定制为 **mowrt** 固件。
默认主题为 [Carbon](https://github.com/mrjoechen/luci-theme-carbon)，另预装 [7Dollar](https://github.com/itsmaiGe/luci-theme-7dollar)、[Vantage](https://github.com/lawzhougc/luci-theme-vantage) 主题（可在「系统 → 语言和界面」里切换），以及 Vantage 仪表盘 `luci-app-vantage`。提供「纯交换机」「路由器」「旁路由」三类配置。软件包源默认走[中科大镜像](https://mirrors.ustc.edu.cn/openwrt/releases/25.12.6)。

**中文界面**：配置里用 `CONFIG_LUCI_LANG_zh_Hans=y`（总开关，所有已装 app 的中文翻译默认开启）+ 各 `luci-i18n-*-zh-cn` 包，编译时若 `defconfig` 丢了中文包会自动补回。

**源码**：`x86_64` 用官方 [openwrt/openwrt](https://github.com/openwrt/openwrt) `v25.12.6`；**MTK 设备（CR660X / Newifi_D2）用 [Heleguo/immortalwrt](https://github.com/Heleguo/immortalwrt) `openwrt-25.12`**（含 MTK 闭源 WiFi 驱动）。CR660X 可勾选 `mtk_wifi` 启用 MTK 闭源 MT7915 驱动，替换开源的 `kmod-mt7915e`。

## 支持设备

| 类型 | 设备 | 配置文件 | WiFi |
| --- | --- | --- | --- |
| 交换机 | x86_64（裸机 + PVE/VMware/ISO） | `x86_64-switch.config` | 无 |
| 交换机 | 小米 CR6606/6608/6609（CR660X） | `CR660X-switch.config` | 有（MT7915 WiFi6） |
| 交换机 | 新路由 3 D2 | `Newifi_D2-switch.config` | 有（MT7603E + MT7612E） |
| 路由器 | x86_64 软路由 | `x86_64.config` | 无 |
| 路由器 | 小米 CR6606/6608/6609（CR660X） | `CR660X.config` | 有（MT7915 WiFi6） |
| 路由器 | 新路由 3 D2 | `Newifi_D2.config` | 有（MT7603E + MT7612E） |
| 旁路由 | x86_64 | `x86_64-bypass.config` | 无 |
| 旁路由 | 小米 CR6606/6608/6609（CR660X） | `CR660X-bypass.config` | 有（MT7915 WiFi6） |
| 旁路由 | 新路由 3 D2 | `Newifi_D2-bypass.config` | 有（MT7603E + MT7612E） |

## 用法

1. 把本仓库推送到 GitHub；
2. 打开 **Actions → 编译 mowrt 25.12 固件 → Run workflow**；
3. 下拉选择「设备+模式」（如 `X86_64-纯交换机`、`CR660X-路由器`、`Newifi_D2-旁路由`）；如需要 IPTV 组播（`rtp2httpd` + `luci-app-rtp2httpd` + `igmpproxy` + 99-iptv 默认配置），勾选 `iptv`；在 `frp` 里选服务端/客户端，需要 RustDesk 再勾 `rustdesk`；如果是 CR660X，在 `cr660x_model` 里选具体型号（CR6606/CR6608/CR6609）；可选在 `ipaddr` / `gateway` 填自定义管理 IP / 上游网关，在 `wifi_ssid_2g` / `wifi_ssid_5g` / `wifi_pass` 填 WiFi 名称与密码（留空都用默认）；点击运行；
4. 编译完成后，在运行页下载固件（Artifacts，保留 30 天）。

## 三类固件的默认行为

> 三类固件的默认主机名（hostname）都是 `mowrt`；改 `99-switch` / `99-router` / `99-bypass` 里的 `hostname='mowrt'` 即可。

**纯交换机（`*-switch.config`，由 `99-switch` 设置）**
- 所有物理网口并入 `br-lan`，无 WAN；
- 关闭 DHCP，管理 IP `192.168.6.5`，网关 / DNS 指向主路由 `192.168.6.1`（方便交换机自己 apk 更新）；
- 极简纯二层：不含 `dnsmasq` / `firewall4` / `nftables`（LuCI 的「防火墙」「DHCP/DNS」页会因包缺失自动隐藏）；
- 隐藏「网络 → 路由」和「状态 → 路由」（纯二层不做三层转发）；
- WiFi 设备默认把无线桥进 `br-lan`。

**路由器（`*.config`，由 `99-router` 设置）**
- 保留 WAN / NAT / DHCP / PPPoE；
- 管理 IP `192.168.6.2`；
- 不含额外插件（已精简）；USB 存储设备保留 Samba / 磁盘管理，需要其它插件时在对应 `.config` 里自行加回。

**旁路由（`*-bypass.config`，由 `99-bypass` 设置）**
- 无 WAN，所有网口 + WiFi 并入 `br-lan`，流量全走 LAN；
- 管理 IP `192.168.6.2`，网关 / DNS 指向主路由 `192.168.6.1`（改 `99-bypass` 里的变量即可）；
- 关闭 DHCP（由主路由分配），开启 IPv4 转发；
- 不含额外插件（已精简）；USB 存储设备保留 Samba / 磁盘管理，需要其它插件时在对应 `.config` 里自行加回。

## FRP / RustDesk（仅路由器/旁路由，两个独立选项）

- **frp** 下拉：`不编译` / `服务端(frps)` / `客户端(frpc)` / `服务端加客户端`；
- **rustdesk** 勾选框：编译 RustDesk 服务端，**仅 x86_64**（MIPS 无预编译二进制，CR660X/Newifi_D2 会跳过）。

x86_64 勾选 RustDesk 时，构建会自动下载 `hbbs`/`hbbr` 放进镜像；其它架构只有 FRP。

## 根分区大小（VMDK / ESXi）

每个 x86_64 配置自己控制 `CONFIG_TARGET_ROOTFS_PARTSIZE`（单位 MB），不再是工作流统一 195：

| 配置 | 默认 |
|---|---|
| `x86_64-switch.config` | 96 |
| `x86_64.config` | 512 |
| `x86_64-bypass.config` | 512 |

插件多、空间不够时，直接改对应 `.config` 里的这个值即可。

## 定时重启

9 个配置都预装 `luci-app-autoreboot`（来自 [sbwml/openwrt_pkgs](https://github.com/sbwml/openwrt_pkgs)），刷机后在 LuCI 里找到「定时重启」设置页，可配置每天/每周固定时间自动重启。

## 默认 WiFi（仅带无线网卡的 CR660X / Newifi_D2）

- 2.4G：`MyHome`，5G：`MyHome-5G`；
- 密码：`1234567890`（WPA2-PSK 加密）；
- 要改的话，编辑 `99-switch` / `99-router` / `99-bypass` 里的 `WIFI_SSID_2G` / `WIFI_SSID_5G` / `WIFI_PASS` 即可。

## 目录说明

- `.github/workflows/Build.yml` — 唯一编译工作流；
- `*-switch.config` — 纯交换机配置；
- `*.config` — 路由器配置；
- `*-bypass.config` — 旁路由配置；
- `99-switch` / `99-router` / `99-bypass` — 三类固件的首次开机默认配置脚本；
- `99-iptv` — 路由器/旁路由的可选 IPTV 组播 + IGMP 默认配置（构建时勾选 `iptv` 才写入；改 `IPTV_IFACE` 启用 igmpproxy 转发）；
- `files/banner` / `files/apk-cheatsheet.sh` / `files/00-passwordless-root.sh` — 自定义 SSH 登录 banner（mowrt）、中文 apk 提示与 root 密码警告；`files/openwrt_release` / `files/os-release` — 发行版名 mowrt；`files/zzz-mowrt-menu.json` — 纯交换机隐藏「网络 → 路由」菜单；`files/mtk-zh.py` — 汉化 MTK 闭源 WiFi 界面；`files/20-mtk-wifi-bridge` — 把 MTK WiFi 的 AP 接口自动加入 `br-lan`。

> rtp2httpd 固定为 **v3.17.2**（feed 锁在 `v3.17.2` 标签 + `Makefile.versioned`），保证 `luci-app-rtp2httpd` 与二进制版本一致。
