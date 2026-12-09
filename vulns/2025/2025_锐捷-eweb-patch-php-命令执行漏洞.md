---
title: 锐捷-EWEB /patch.php 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行
vendor: 锐捷
product: 锐捷EWEB
published: '2025-06-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LF8-FFdGOBl0VRUvtyvo0-kzugf12fgo3SxMI4559YnyAgwIasMd8ySt40q8Sazf10OjAdH5TC6ZxXvfKLQb163oTys
references:
- https://mrxn.net/jswz/ruijieweb-patch-setPatchAutoTime-rce.html
- https://github.com/zan8in/wy876-POC/blob/main/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E7%BD%91%E7%BB%9Cflwo.control.php%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-patchsyslog-rce.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E8%B7%AF%E7%94%B1%E5%99%A8/%E9%94%90%E6%8D%B7EWEB%E8%B7%AF%E7%94%B1%E5%99%A8timeout.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ruijie.com.cn/gy/xw-aqtg-gw/91389
- https://blog.csdn.net/weixin_42277564/article/details/131091907
- https://cloud.tencent.com/developer/article/2149163
- https://mrxn.net/jswz/ruijieweb-flow_control_pi-flwo_control_setFlowGroup-type-rce.html
- https://www.ruijie.com.cn/gy/xw-aqtg-gw/93841
---

# 锐捷-EWEB /patch.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LF8-FFdGOBl0VRUvtyvo0-kzugf12fgo3SxMI4559YnyAgwIasMd8ySt40q8Sazf10OjAdH5TC6ZxXvfKLQb163oTys) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行
- **影响产品**：锐捷EWEB
- **收录日期**：2025-06-20
- **PoC 状态**：Not yet public

## 描述

锐捷EG易网关是一款综合网关，由锐捷网络完全自主研发。它集成了先进的软硬件体系架构，配备了DPI深入分析引擎、行为分析/管理引擎，可以在保证网络出口高效转发的条件下，提供专业的流控功能、出色的URL过滤以及本地化的日志存储/审计服务。锐捷EG易网关 patch.php 的 setPatchAutoTime 存在命令注入漏洞，攻击者可以利用该漏洞在设备上执行任意命令，造成设备失陷等高危风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/ruijieweb-patch-setPatchAutoTime-rce.html
- https://github.com/zan8in/wy876-POC/blob/main/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E7%BD%91%E7%BB%9Cflwo.control.php%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-patchsyslog-rce.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E8%B7%AF%E7%94%B1%E5%99%A8/%E9%94%90%E6%8D%B7EWEB%E8%B7%AF%E7%94%B1%E5%99%A8timeout.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ruijie.com.cn/gy/xw-aqtg-gw/91389
- https://blog.csdn.net/weixin_42277564/article/details/131091907
- https://cloud.tencent.com/developer/article/2149163
- https://mrxn.net/jswz/ruijieweb-flow_control_pi-flwo_control_setFlowGroup-type-rce.html
- https://www.ruijie.com.cn/gy/xw-aqtg-gw/93841
