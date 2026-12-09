---
title: WordPress plugin NinjaTeam Chat for Telegram 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: NinjaTeam Chat for Telegram
published: '2024-12-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bHdqqmMaNEdHFpnCr6tjUgFlUSwz8P5MOexB5-ko0r-q6XuxlqRMRezYh84geKb-gPwkFVnnThzuEiCFtpWBu_X6qtLRsgYmyVxXfJiqtDW_VobXggFswQ
references:
- https://www.knowsafe.com/ti/info/0/992095
- https://github.com/advisories/GHSA-xx9x-q3jj-grrj
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ninjateam-telegram/ninjateam-chat-for-telegram-11-authenticated-contributor-stored-cross-site-scripting-via-username-parameter
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ninjateam-telegram/ninjateam-chat-for-telegram-10-authenticated-contributor-stored-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2024-11885
- https://patchstack.com/database/wordpress/plugin/ninjateam-telegram/vulnerabilities
- https://www.cvedetails.com/cve/CVE-2025-5236/
- https://github.com/advisories/GHSA-76h6-r4wp-35gw
---

# WordPress plugin NinjaTeam Chat for Telegram 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bHdqqmMaNEdHFpnCr6tjUgFlUSwz8P5MOexB5-ko0r-q6XuxlqRMRezYh84geKb-gPwkFVnnThzuEiCFtpWBu_X6qtLRsgYmyVxXfJiqtDW_VobXggFswQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：NinjaTeam Chat for Telegram
- **收录日期**：2024-12-26
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin NinjaTeam Chat for Telegram 1.0版本及之前版本存在跨站脚本漏洞，该漏洞源于对用户提供的属性的输入清理和输出转义不足。攻击者利用该漏洞可以在页面中注入任意 Web 脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/992095
- https://github.com/advisories/GHSA-xx9x-q3jj-grrj
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ninjateam-telegram/ninjateam-chat-for-telegram-11-authenticated-contributor-stored-cross-site-scripting-via-username-parameter
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ninjateam-telegram/ninjateam-chat-for-telegram-10-authenticated-contributor-stored-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2024-11885
- https://patchstack.com/database/wordpress/plugin/ninjateam-telegram/vulnerabilities
- https://www.cvedetails.com/cve/CVE-2025-5236/
- https://github.com/advisories/GHSA-76h6-r4wp-35gw
