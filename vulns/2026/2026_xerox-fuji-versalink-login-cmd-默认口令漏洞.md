---
title: Xerox Fuji/VersaLink /LOGIN.cmd 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: Xerox Fuji VersaLink
published: '2026-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZiwiOr99YMm0u4o10Y1MMB14h8btLYucxukyYlzSg8CPhqBCUA-edUJ6_w__bl82pVp8GIJufxckq99ZnbKhTu-t3UiF2iRiBrsZsl8
references:
- https://www.momosec.cn/vulnerability
- https://cloud.projectdiscovery.io/?template=xerox-default-login
- https://www.rapid7.com/blog/post/2025/02/14/xerox-versalink-c7025-multifunction-printer-pass-back-attack-vulnerabilities-fixed/
- https://thehackernews.com/2025/02/new-xerox-printer-flaws-could-let.html
- https://support-fb.fujifilm.com/driver_downloads/ME8996E2-1_Security_Function_Supplementary_Guide_EN.pdf
- https://airbus-seclab.github.io/xerox/INFILTRATE2020-RIGO-Xerox-final.pdf
- https://sec-consult.com/vulnerability-lab/advisory/authenticated-remote-code-execution-in-multiple-xerox-printers/
---

# Xerox Fuji/VersaLink /LOGIN.cmd 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZiwiOr99YMm0u4o10Y1MMB14h8btLYucxukyYlzSg8CPhqBCUA-edUJ6_w__bl82pVp8GIJufxckq99ZnbKhTu-t3UiF2iRiBrsZsl8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Xerox Fuji VersaLink
- **收录日期**：2026-03-27
- **PoC 状态**：Not yet public

## 描述

Xerox Fuji/VersaLink是施乐公司推出的多功能打印机和复印机系列设备，广泛应用于企业办公环境，提供打印、扫描、复印、传真等多种功能，支持网络连接和移动设备打印。该设备存在默认口令漏洞，使用预设的用户名（admin）和密码（1111）即可登录管理面板，攻击者可利用此默认凭据获取设备管理权限，进而控制设备、窃取敏感文档信息或作为内网渗透的跳板。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.momosec.cn/vulnerability
- https://cloud.projectdiscovery.io/?template=xerox-default-login
- https://www.rapid7.com/blog/post/2025/02/14/xerox-versalink-c7025-multifunction-printer-pass-back-attack-vulnerabilities-fixed/
- https://thehackernews.com/2025/02/new-xerox-printer-flaws-could-let.html
- https://support-fb.fujifilm.com/driver_downloads/ME8996E2-1_Security_Function_Supplementary_Guide_EN.pdf
- https://airbus-seclab.github.io/xerox/INFILTRATE2020-RIGO-Xerox-final.pdf
- https://sec-consult.com/vulnerability-lab/advisory/authenticated-remote-code-execution-in-multiple-xerox-printers/
