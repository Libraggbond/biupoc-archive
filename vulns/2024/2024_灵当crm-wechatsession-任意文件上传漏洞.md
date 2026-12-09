---
title: 灵当CRM wechatSession 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 灵当
product: 灵当CRM
published: '2024-10-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dqqcc48vZIkeKzYuzd6AN-tp7d2iXrsU3lPCjdzAhlkAdCI0RQxUDie_j0UIXlWrVE7ISm3XbotT4ZBscAnMXvBuWDUTqTk_UHBs
references:
- https://www.71mis.com/securitycenter/
- https://wiki.shikangsi.com/post/share/8c9422c2-ecad-4471-97a2-6f8035a2ddf5
- https://cn-sec.com/archives/3266021.html
- https://cn-sec.com/archives/3348420.html
- https://cn-sec.com/archives/3549259.html
- https://cn-sec.com/archives/3312941.html
- https://github.com/db1235800/wechatSession-
---

# 灵当CRM wechatSession 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dqqcc48vZIkeKzYuzd6AN-tp7d2iXrsU3lPCjdzAhlkAdCI0RQxUDie_j0UIXlWrVE7ISm3XbotT4ZBscAnMXvBuWDUTqTk_UHBs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：灵当CRM
- **收录日期**：2024-10-15
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.71mis.com/securitycenter/
- https://wiki.shikangsi.com/post/share/8c9422c2-ecad-4471-97a2-6f8035a2ddf5
- https://cn-sec.com/archives/3266021.html
- https://cn-sec.com/archives/3348420.html
- https://cn-sec.com/archives/3549259.html
- https://cn-sec.com/archives/3312941.html
- https://github.com/db1235800/wechatSession-
