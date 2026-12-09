---
title: Apple WebKit SVG文档中颜色处理远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: apple
product: Apple WebKit
published: '2010-11-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RQ_tq1Ln02Zw1GntBDJVBgrodmZXT2QXeM7HqVKA3fJOO78wkI2AGqnduJenc3Re6qHn79prSsUyvO5M-Gpw7Ba0OHEsZoGDVH-RH7oKHapXyzAqtRSmsA
references:
- https://support.apple.com/zh-cn/103588
- https://support.apple.com/en-us/103588
- https://www.tenablecloud.cn/plugins/nessus/66000
- https://cve.scap.org.cn/vulnerabilities/vendor/apple?page=357
- https://support.apple.com/zh-cn/104135
---

# Apple WebKit SVG文档中颜色处理远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RQ_tq1Ln02Zw1GntBDJVBgrodmZXT2QXeM7HqVKA3fJOO78wkI2AGqnduJenc3Re6qHn79prSsUyvO5M-Gpw7Ba0OHEsZoGDVH-RH7oKHapXyzAqtRSmsA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Apple WebKit
- **收录日期**：2010-11-22
- **PoC 状态**：Not yet public

## 描述

WebKit是KDE、苹果（Apple）、谷歌（Google）等公司共同开发的一套开源Web浏览器引擎，目前被Apple Safari及Google Chrome等浏览器使用。 WebKit处理SVG文档中的颜色存在一个无效转换问题，攻击者通过构建恶意WEB页诱使用户访问，从而可能导致应用程序崩溃或任意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.apple.com/zh-cn/103588
- https://support.apple.com/en-us/103588
- https://www.tenablecloud.cn/plugins/nessus/66000
- https://cve.scap.org.cn/vulnerabilities/vendor/apple?page=357
- https://support.apple.com/zh-cn/104135
