---
title: everything / 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: everything
published: '2025-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Fa5MqCcXUsjkDCZmFQK41a5H2iKJHSPzRjk-IGOXecvcHgdA5KsvORX1WgdGIJyZYqG1VztrQteZ-g
references:
- https://www.cnblogs.com/paperpen/p/11675938.html
- https://blog.csdn.net/asstart/article/details/103048208
- https://cloud.tencent.com/developer/article/1553932
- https://www.appinn.com/everything-safe-bug-exposed-file/
- https://www.modb.pro/db/115113
- https://zhuanlan.zhihu.com/p/87020785
- https://meta.appinn.net/t/topic/11971
- https://www.voidtools.com/forum/viewtopic.php?t=13267
- https://segmentfault.com/a/1190000020675315
- https://avd.aliyun.com/detail?id=AVD-2021-20784
---

# everything / 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Fa5MqCcXUsjkDCZmFQK41a5H2iKJHSPzRjk-IGOXecvcHgdA5KsvORX1WgdGIJyZYqG1VztrQteZ-g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：everything
- **收录日期**：2025-04-30
- **PoC 状态**：Not yet public

## 描述

everything是一款常用文档搜索工具。该工具存在任意文件读取漏洞，可绕过索引限制实现任意文件读取。攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/paperpen/p/11675938.html
- https://blog.csdn.net/asstart/article/details/103048208
- https://cloud.tencent.com/developer/article/1553932
- https://www.appinn.com/everything-safe-bug-exposed-file/
- https://www.modb.pro/db/115113
- https://zhuanlan.zhihu.com/p/87020785
- https://meta.appinn.net/t/topic/11971
- https://www.voidtools.com/forum/viewtopic.php?t=13267
- https://segmentfault.com/a/1190000020675315
- https://avd.aliyun.com/detail?id=AVD-2021-20784
