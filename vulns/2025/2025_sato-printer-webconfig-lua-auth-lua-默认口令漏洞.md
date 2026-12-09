---
title: SATO Printer /WebConfig/lua/auth.lua 默认口令漏洞
cve: ''
severity: 中危
type: 默认口令
vendor: ''
product: SATO Printer
published: '2025-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5ea_c5rJQvz7M6ZlXwmjj2pufq84MeLd2wO1O-ucpNk3jmgoOBl1neUtnw1eo5xDzTHDZY1csooKVoyZDTnZaBVN4OY1eQTWp0wNHKY14g
references:
- https://forum.greenbone.net/t/sato-cln4x-label-printer-default-credentials-vt/5165
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/sato/sato-default-login.yaml
- https://s4e.io/tools/sato-default-login-detection-scanner
- https://cve.imfht.com/detail/CVE-2023-5326?lang=en
- https://www.sato-global.com/support/notices/240830/
- https://forum.greenbone.net/t/sato-cln4x-label-printer-default-credentials-vt/5165/3
- https://www.manual.sato-global.com/printer/clnxplus/main/main_GUID-34A89932-B9E1-4CC4-9774-D8276472842E.html
---

# SATO Printer /WebConfig/lua/auth.lua 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5ea_c5rJQvz7M6ZlXwmjj2pufq84MeLd2wO1O-ucpNk3jmgoOBl1neUtnw1eo5xDzTHDZY1csooKVoyZDTnZaBVN4OY1eQTWp0wNHKY14g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：默认口令
- **影响产品**：SATO Printer
- **收录日期**：2025-04-30
- **PoC 状态**：Not yet public

## 描述

Sato公司打印机Web平台存在默认口令"0310"。攻击者可通过默认口令漏洞控制整个平台，使用管理员权限操作核心的功能，包括修改设置、导出日志、截屏、打印等基础操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://forum.greenbone.net/t/sato-cln4x-label-printer-default-credentials-vt/5165
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/sato/sato-default-login.yaml
- https://s4e.io/tools/sato-default-login-detection-scanner
- https://cve.imfht.com/detail/CVE-2023-5326?lang=en
- https://www.sato-global.com/support/notices/240830/
- https://forum.greenbone.net/t/sato-cln4x-label-printer-default-credentials-vt/5165/3
- https://www.manual.sato-global.com/printer/clnxplus/main/main_GUID-34A89932-B9E1-4CC4-9774-D8276472842E.html
