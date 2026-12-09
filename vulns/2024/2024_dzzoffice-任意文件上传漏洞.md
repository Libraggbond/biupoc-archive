---
title: DzzOffice 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: dzzoffice
product: DzzOffice
published: '2024-12-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ogIXxR6ujc-lYa9wbm8tph-lox7imPXqXxi_4uS1ribR1adyXc7275JtN334GYtQHPvI6Bee6y9T_mBLag
references:
- https://github.com/Yohane-Mashiro/dzzoffice_upload
- https://nvd.nist.gov/vuln/detail/CVE-2025-63695
- https://github.com/zyx0814/dzzoffice/issues/365
- https://avd.aliyun.com/detail?id=AVD-2025-63695
- https://www.secevery.com/toBugInfo?id=1871457000443658241
- https://www.nsfocus.net/vulndb/133630
- https://cvefeed.io/vuln/detail/CVE-2025-63695
- https://github.com/zyx0814/dzzoffice
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-22791
- https://www.cnblogs.com/wangshuwin/p/7261939.html
---

# DzzOffice 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ogIXxR6ujc-lYa9wbm8tph-lox7imPXqXxi_4uS1ribR1adyXc7275JtN334GYtQHPvI6Bee6y9T_mBLag) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：DzzOffice
- **收录日期**：2024-12-24
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Yohane-Mashiro/dzzoffice_upload
- https://nvd.nist.gov/vuln/detail/CVE-2025-63695
- https://github.com/zyx0814/dzzoffice/issues/365
- https://avd.aliyun.com/detail?id=AVD-2025-63695
- https://www.secevery.com/toBugInfo?id=1871457000443658241
- https://www.nsfocus.net/vulndb/133630
- https://cvefeed.io/vuln/detail/CVE-2025-63695
- https://github.com/zyx0814/dzzoffice
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-22791
- https://www.cnblogs.com/wangshuwin/p/7261939.html
