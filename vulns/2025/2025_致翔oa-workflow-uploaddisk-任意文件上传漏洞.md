---
title: 致翔OA WorkFlow/uploaddisk 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 致翔OA
published: '2025-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/STYccOkjYqUZo6KYC3wsZPVhowKDDVaV8Lj8gcUTgKC1tJyJMFEbVcGtF4y0xPJD-8BglT09tEZVGsmqkC9NV_0rxuru9PET4StQ7d2uBHk
references:
- https://www.secevery.com/toBugInfo?id=1875141283645538305
- https://www.secevery.com/toBugInfo?id=1874771348297662466
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://wiki.shikangsi.com/profile/440/?page=7
- https://www.gm7.org/archives/32778
- https://github.com/RuoJi6/ruoji_scan_poc
---

# 致翔OA WorkFlow/uploaddisk 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/STYccOkjYqUZo6KYC3wsZPVhowKDDVaV8Lj8gcUTgKC1tJyJMFEbVcGtF4y0xPJD-8BglT09tEZVGsmqkC9NV_0rxuru9PET4StQ7d2uBHk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：致翔OA
- **收录日期**：2025-01-03
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1875141283645538305
- https://www.secevery.com/toBugInfo?id=1874771348297662466
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://wiki.shikangsi.com/profile/440/?page=7
- https://www.gm7.org/archives/32778
- https://github.com/RuoJi6/ruoji_scan_poc
