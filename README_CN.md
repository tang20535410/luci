# LuCI 历史版本维护分支

本仓库源自 OpenWrt 官方 LuCI 项目，基线为 2020 年 2 月的上游代码。此次维护主要针对历史 JSON-RPC、DDNS、主题输出安全及自动化审计进行阶段性加固。

- 原项目：[openwrt/luci](https://github.com/openwrt/luci)
- [英文说明](README.md)
- [审计范围及剩余风险](AUDIT_REPORT.md)
- [许可证](LICENSE)

本仓库不是独立开发的路由器管理系统，也不是当前受支持的 OpenWrt 发行版。实际部署建议使用仍受维护的官方版本。构建需使用与目标设备及固件匹配的 OpenWrt SDK、架构和软件包源；本次尚未完成固件编译及实机验证。
