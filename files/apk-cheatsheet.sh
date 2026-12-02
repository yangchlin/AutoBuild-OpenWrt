if [ -x /usr/bin/apk ] ; then
cat << EOF

 mowrt 已切换到 "apk" 包管理器！

 旧 OPKG 命令           APK 等效命令         说明
 ------------------------------------------------------------------
 opkg install <pkg>     apk add <pkg>       安装软件包
 opkg remove <pkg>      apk del <pkg>       卸载软件包
 opkg upgrade           apk upgrade         升级所有软件包
 opkg files <pkg>       apk info -L <pkg>   列出软件包内容
 opkg list-installed    apk info            列出已安装软件包
 opkg update            apk update          更新软件包列表
 opkg search <pkg>      apk search <pkg>    搜索软件包
 ------------------------------------------------------------------

更多信息请访问：
https://openwrt.org/docs/guide-user/additional-software/opkg-to-apk-cheatsheet

EOF
fi
