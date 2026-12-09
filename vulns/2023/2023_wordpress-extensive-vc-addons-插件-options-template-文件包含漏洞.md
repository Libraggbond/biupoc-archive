---
title: WordPress Extensive VC Addons 插件 options[template] 文件包含漏洞
cve: ''
severity: 严重
type: 文件读取,文件包含
vendor: wordpress
product: WordPress Extensive VC Addons
published: '2023-06-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FnuXSB0xJE6ccUyVpuqep-_UJaZtAgYbM-7MMy8yedQ552DQFZO8UIbHWT47NuNeyzU8RmEgVwOLS7ZBOPQgszbD99_EUVD41urdmEsoqP8IE1Ttzv20_ADY22YvMfS3
references:
- https://gobysec.net/updates#WordPress
---

# WordPress Extensive VC Addons 插件 options[template] 文件包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FnuXSB0xJE6ccUyVpuqep-_UJaZtAgYbM-7MMy8yedQ552DQFZO8UIbHWT47NuNeyzU8RmEgVwOLS7ZBOPQgszbD99_EUVD41urdmEsoqP8IE1Ttzv20_ADY22YvMfS3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件读取,文件包含
- **影响产品**：WordPress Extensive VC Addons
- **收录日期**：2023-06-15
- **PoC 状态**：Not yet public

## 描述

Extensive VC 是一款功能强大的 WordPress 工具，可让您在网站上添加独特、灵活且响应迅速的简码元素。Extensive VC Addons插件 &lt; 1.9.1 版本 options[template] 文件存在文件包含漏洞，攻击者可通过该漏洞读取泄露源码、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#WordPress
