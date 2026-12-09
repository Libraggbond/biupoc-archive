---
title: 统信UOS deepin-debug-config 存在命令注入漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: 统信UOS
published: '2025-07-21 17:31:57'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gXKF7ShwnQH1BdCmokK7jf1J4KuwEcbL4lwNzrqf0OglHTSiG_gX2vcVFgh5UdFF_03XJK4eHLPOknE_I09w0lAP6BOQoxPJL2A9vAD0hJth
references:
- http://www.nic.bjchyedu.cn/xxaq/aqtg/202404/P020240416555032924698.xlsx
- https://distrowatch.com/dwres.php?resource=compare-packages&firstlist=deepin&secondlist=devuan&firstversions=0&secondversions=0&showall=yes
- https://hacktricks.wiki/en/linux-hardening/privilege-escalation/d-bus-enumeration-and-command-injection-privilege-escalation.html
---

# 统信UOS deepin-debug-config 存在命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gXKF7ShwnQH1BdCmokK7jf1J4KuwEcbL4lwNzrqf0OglHTSiG_gX2vcVFgh5UdFF_03XJK4eHLPOknE_I09w0lAP6BOQoxPJL2A9vAD0hJth) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：统信UOS
- **收录日期**：2025-07-21 17:31:57
- **PoC 状态**：Not yet public

## 描述

桌面专业版V20 deepin-debug-config 存在命令注入漏洞，如果被攻击者利用可能导致未经授权的命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://www.nic.bjchyedu.cn/xxaq/aqtg/202404/P020240416555032924698.xlsx
- https://distrowatch.com/dwres.php?resource=compare-packages&firstlist=deepin&secondlist=devuan&firstversions=0&secondversions=0&showall=yes
- https://hacktricks.wiki/en/linux-hardening/privilege-escalation/d-bus-enumeration-and-command-injection-privilege-escalation.html
