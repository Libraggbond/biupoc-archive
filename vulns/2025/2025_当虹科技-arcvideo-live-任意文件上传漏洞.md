---
title: 当虹科技 Arcvideo Live 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: Arcvideo Live
published: '2025-07-10 14:38:08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NLL_JiHodrI-atAsyUZ_gxiR5WoVdlTf-DnqsHXDxDfW46FgEWTsqb9LTSLOHAL9x5KoWLYBCCV3XD01A1ebHBuROHBa6wcIhzAc3wLX
references:
- https://www.tutusec.com/1155.html
- https://avd.aliyun.com/detail?id=AVD-2021-896771
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://bdziyi.com/author/1/page/597/?orderby=zibpay_price&tab=post&status=publish&order=DESC&type=forum_post
---

# 当虹科技 Arcvideo Live 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NLL_JiHodrI-atAsyUZ_gxiR5WoVdlTf-DnqsHXDxDfW46FgEWTsqb9LTSLOHAL9x5KoWLYBCCV3XD01A1ebHBuROHBa6wcIhzAc3wLX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：Arcvideo Live
- **收录日期**：2025-07-10 14:38:08
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tutusec.com/1155.html
- https://avd.aliyun.com/detail?id=AVD-2021-896771
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://bdziyi.com/author/1/page/597/?orderby=zibpay_price&tab=post&status=publish&order=DESC&type=forum_post
