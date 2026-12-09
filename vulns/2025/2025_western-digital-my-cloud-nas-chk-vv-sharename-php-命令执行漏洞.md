---
title: Western Digital My Cloud NAS chk_vv_sharename.php 命令执行漏洞
cve: ''
severity: 高危
type: 命令注入
vendor: ''
product: Western Digital My Cloud NAS
published: '2025-06-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8OK1F9_GWXKtdN3IuZUBKTF5M6p6TfxEUxoex7f0ZqEv60c3T0g3JtC7IKU0JycXZHNxXZP6HcBPe6snKOhALLtlNxeU6TH83F6Rg5LUoAeyhsm-lhvJtyk3w_FzLZc
references:
- https://www.securify.nl/advisory/western-digital-my-cloud-vulnerable-to-multiple-command-injection-vulnerabilities/
- https://mrxn.net/jswz/Western-Digital-My-Cloud-NAS-chk_vv_sharename-rce.html
- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://security.szurek.pl/en/wd-my-cloud-mirror-211153-rce-and-authentication-bypass/
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.ddpoc.com/DVB-2025-9265.html
- https://mrxn.net/tag/rce/page/4
- https://cn-sec.com/archives/4464904.html
---

# Western Digital My Cloud NAS chk_vv_sharename.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8OK1F9_GWXKtdN3IuZUBKTF5M6p6TfxEUxoex7f0ZqEv60c3T0g3JtC7IKU0JycXZHNxXZP6HcBPe6snKOhALLtlNxeU6TH83F6Rg5LUoAeyhsm-lhvJtyk3w_FzLZc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令注入
- **影响产品**：Western Digital My Cloud NAS
- **收录日期**：2025-06-04
- **PoC 状态**：Not yet public

## 描述

Western Digital My Cloud NAS chk_vv_sharename.php接口文件未对用户传入参数进行校验，导致命令执行漏洞，攻击者可通过构造恶意请求写入webshell，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.securify.nl/advisory/western-digital-my-cloud-vulnerable-to-multiple-command-injection-vulnerabilities/
- https://mrxn.net/jswz/Western-Digital-My-Cloud-NAS-chk_vv_sharename-rce.html
- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://security.szurek.pl/en/wd-my-cloud-mirror-211153-rce-and-authentication-bypass/
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.ddpoc.com/DVB-2025-9265.html
- https://mrxn.net/tag/rce/page/4
- https://cn-sec.com/archives/4464904.html
