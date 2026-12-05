#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 汉化 MTK 闭源 WiFi 的 LuCI 页面（luci-app-mtk 的 .htm 模板）
# 用法: python3 mtk-zh.py <admin_mtk 目录>
# 只替换 HTML 文本节点（>文字<），不动 JS / 属性值。
import os
import re
import sys

M = {
    "Add DPP URI": "添加 DPP URI",
    "Add Service Prioritization Rule": "添加服务优先级规则",
    "Advanced": "高级",
    "Agent": "代理",
    "Agent AL-MAC": "代理 AL-MAC",
    "AP Back-haul Interface List": "AP 回传接口列表",
    "AP Capabilities": "AP 能力",
    "AP Front-haul Interface List": "AP 前传接口列表",
    "AP Isolation": "AP 隔离",
    "AP MAC Address": "AP MAC 地址",
    "AP PIN Action:": "AP PIN 操作：",
    "AP PIN:": "AP PIN：",
    "AP Steering RSSI Threshold": "AP 引导 RSSI 阈值",
    "API Mode": "API 模式",
    "APSD Capable": "APSD 支持",
    "AuthMode": "认证模式",
    "Auto": "自动",
    "Auto Block ACK": "自动 Block ACK",
    "Back-haul Connection Status": "回传连接状态",
    "Back-haul Link Metrics at Controller": "控制器处的回传链路指标",
    "Back-haul MAC": "回传 MAC",
    "Back-haul Steering": "回传引导",
    "Basic": "基本",
    "Black List": "黑名单",
    "Bridge": "桥接",
    "Bridge Mode": "桥接模式",
    "BSS Configurations Renew": "BSS 配置更新",
    "button to apply the saved WPS settings.": "按钮应用已保存的 WPS 设置。",
    "button to disable the EasyMesh.": "按钮禁用 EasyMesh。",
    "button to enable EasyMesh.": "按钮启用 EasyMesh。",
    "button to enable the EasyMesh.": "按钮启用 EasyMesh。",
    "Change Device Role": "更改设备角色",
    "Channel": "信道",
    "Channel Force Switching": "强制信道切换",
    "Channel Planning": "信道规划",
    "Channel Statistics": "信道统计",
    "Channel Utilization Threshold": "信道利用率阈值",
    "checked": "已勾选",
    "Choose Band": "选择频段",
    "Choose Device": "选择设备",
    "Click here": "点击这里",
    "Client Capabilities": "客户端能力",
    "Client MAC": "客户端 MAC",
    "Client MAC:": "客户端 MAC：",
    "Connect": "连接",
    "Controller": "控制器",
    "Current Device Mode": "当前设备模式",
    "Current Device Role": "当前设备角色",
    "Default Key": "默认密钥",
    "del": "删除",
    "Dest IP": "目标 IP",
    "Dest Port": "目标端口",
    "Destination IP Address:": "目标 IP 地址：",
    "Destination Port:": "目标端口：",
    "Disable": "禁用",
    "disabled": "已禁用",
    "Display Bootstrapping URIs": "显示引导 URI",
    "DL MU-MIMO": "下行 MU-MIMO",
    "DL OFDMA": "下行 OFDMA",
    "DLS Capable": "DLS 支持",
    "down": "下线",
    "DPP Onboarding": "DPP 入网",
    "Dynamic": "动态",
    "EasyMesh Configurations": "EasyMesh 配置",
    "EasyMesh Mode": "EasyMesh 模式",
    "Enable": "启用",
    "Encryp Key": "加密密钥",
    "EncrypType": "加密类型",
    "Enrollee": "入网设备",
    "Fragment Threshold": "分片阈值",
    "Front-haul status per BSS": "每个 BSS 的前传状态",
    "Generate DPP URI": "生成 DPP URI",
    "Green Field": "绿场",
    "GREENFIELD": "绿场",
    "Hex": "十六进制",
    "Hidden": "隐藏",
    "High": "高",
    "HT Guard Interval": "HT 保护间隔",
    "HT Protection": "HT 保护",
    "Idle Timeout": "空闲超时",
    "IGMP Snooping": "IGMP 监听",
    "Index": "索引",
    "index:": "索引：",
    "Interface Configurations -": "接口配置 -",
    "Interface Not Exist -": "接口不存在 -",
    "Key Renewal Interval": "密钥更新间隔",
    "Key Type 1": "密钥类型 1",
    "Key Type 2": "密钥类型 2",
    "Key Type 3": "密钥类型 3",
    "Key Type 4": "密钥类型 4",
    "Last": "最后",
    "Lazy Mode": "惰性模式",
    "Long": "长",
    "Low": "低",
    "MAC Addr": "MAC 地址",
    "Mandate Steering on Agent": "强制在代理上引导",
    "Map Turnkey": "Map 一站式",
    "Medium": "中",
    "Mixed Mode": "混合模式",
    "Mode": "模式",
    "modify": "修改",
    "Name": "名称",
    "name:": "名称：",
    "Not Configured": "未配置",
    "Operating Mode": "工作模式",
    "Operation": "操作",
    "Pass-phrase": "密码短语",
    "PBC On-boarding": "PBC 入网",
    "Phy Mode": "物理模式",
    "Please click on": "请点击",
    "Please wait.": "请稍候。",
    "PMK Cache Period": "PMK 缓存周期",
    "Pre-Authentication": "预认证",
    "Priority": "优先级",
    "Priority:": "优先级：",
    "Protocol": "协议",
    "Protocol:": "协议：",
    "Radius Server IP": "RADIUS 服务器 IP",
    "Radius Server Port": "RADIUS 服务器端口",
    "Range: -90 to 0 Unit: dbm": "范围：-90 到 0 单位：dbm",
    "Repeater Mode": "中继模式",
    "Reset EasyMesh Settings to default": "将 EasyMesh 设置恢复默认",
    "Retrive DPP URI": "获取 DPP URI",
    "Router": "路由器",
    "RTS Threshold": "RTS 阈值",
    "Runtime Topology": "运行时拓扑",
    "RX Rate": "接收速率",
    "Save and Apply": "保存并应用",
    "Session Timeout": "会话超时",
    "Set Device Mode as": "将设备模式设为",
    "Set Device Role as": "将设备角色设为",
    "Set High/Low Band": "设置高/低频段",
    "Shared Secret": "共享密钥",
    "Short": "短",
    "Snd Rsp": "发送响应",
    "Source IP Address:": "源 IP 地址：",
    "Source Port:": "源端口：",
    "Src IP": "源 IP",
    "Src Port": "源端口",
    "SSID Length": "SSID 长度",
    "SSID:": "SSID：",
    "STA Steering Progress": "STA 引导进度",
    "Station Back-haul Interface": "站点回传接口",
    "Stations": "站点",
    "Status": "状态",
    "Steering": "引导",
    "Stream": "流",
    "Target  AL-MAC": "目标 AL-MAC",
    "Target BSSID": "目标 BSSID",
    "Time": "时间",
    "TX Rate": "发送速率",
    "up": "上线",
    "Up-link AP Selection": "上行 AP 选择",
    "User Preferred Channel": "用户首选信道",
    "VHT BW Signaling": "VHT 带宽信令",
    "VHT Short GI": "VHT 短 GI",
    "Weighted Airtime Fairness": "加权空口公平",
    "WEP for 8021X": "8021X 的 WEP",
    "WEP Key 1": "WEP 密钥 1",
    "WEP Key 2": "WEP 密钥 2",
    "WEP Key 3": "WEP 密钥 3",
    "WEP Key 4": "WEP 密钥 4",
    "White List": "白名单",
    "Wireless Back-haul Preference": "无线回传优先级",
    "WMM Capable": "WMM 支持",
    "WPS Action": "WPS 操作",
    "WPS Auth Mode:": "WPS 认证模式：",
    "WPS Configured:": "WPS 已配置：",
    "WPS Current Status:": "WPS 当前状态：",
    "WPS Encryp Type:": "WPS 加密类型：",
    "WPS Key:": "WPS 密钥：",
    "WPS mode": "WPS 模式",
    "WPS SSID:": "WPS SSID：",
    "WPS Status": "WPS 状态",
}

TEXT_NODE = re.compile(r">([^<>]+)<")


def patch_file(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        src = f.read()

    def repl(m):
        raw = m.group(1)
        key = raw.strip()
        if key in M:
            return ">" + raw.replace(key, M[key], 1) + "<"
        return m.group(0)

    dst = TEXT_NODE.sub(repl, src)
    if dst != src:
        with open(path, "w", encoding="utf-8") as f:
            f.write(dst)
        return True
    return False


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: mtk-zh.py <admin_mtk dir>")
    d = sys.argv[1]
    if not os.path.isdir(d):
        sys.exit("not a directory: " + d)
    n = 0
    for fn in sorted(os.listdir(d)):
        if fn.lower().endswith(".htm") and patch_file(os.path.join(d, fn)):
            print("patched:", fn)
            n += 1
    print("mtk-zh: patched %d file(s)" % n)


if __name__ == "__main__":
    main()
