---
title: Smanga /php/account/login.php 默认口令漏洞
cve: ''
severity: 中危
type: 默认口令,AI
vendor: lkw199711
product: Smanga
published: '2025-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dhd0TamLRkYedrAzfaZsE6jGZ6hxDNPdE1EZ4WPCeSKVuJqOsR93bF7dji34s9NeB97zOBuCEwkc_zwBYIPIt_6xlW8u2aLkwg
references:
- https://github.com/anfugui/11111
- https://github.com/Nriver/wy876-POC
- https://github.com/zeroChen00/exp-poc
- https://nvd.nist.gov/vuln/detail/CVE-2025-70831
- https://github.com/netuseradministrator/netuseradministrator.github.io
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
---

# Smanga /php/account/login.php 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dhd0TamLRkYedrAzfaZsE6jGZ6hxDNPdE1EZ4WPCeSKVuJqOsR93bF7dji34s9NeB97zOBuCEwkc_zwBYIPIt_6xlW8u2aLkwg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：默认口令,AI
- **影响产品**：Smanga
- **收录日期**：2025-03-14
- **PoC 状态**：Not yet public

## 描述

lkw199711/Smanga存在弱口令漏洞。攻击者可以通过使用默认的弱口令登录管理平台，进而获取系统的管理权限，可能导致敏感信息泄露、设备配置被篡改等安全问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/anfugui/11111
- https://github.com/Nriver/wy876-POC
- https://github.com/zeroChen00/exp-poc
- https://nvd.nist.gov/vuln/detail/CVE-2025-70831
- https://github.com/netuseradministrator/netuseradministrator.github.io
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
