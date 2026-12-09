---
title: 奇安信VPN SSRF
cve: ''
severity: 中危
type: SSRF
vendor: 奇安信
product: 奇安信VPN
published: '2021-09-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xPtaqoAQ4Izvjds3yo3EAEia5oV1QOrIfw0KgnA6m9RuAXBqq0Nz5pm1
references:
- https://www.ddpoc.com/DVB-2021-2852.html
---

# 奇安信VPN SSRF

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xPtaqoAQ4Izvjds3yo3EAEia5oV1QOrIfw0KgnA6m9RuAXBqq0Nz5pm1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SSRF
- **影响产品**：奇安信VPN
- **收录日期**：2021-09-26
- **PoC 状态**：Not yet public

## 描述

在qr_portal_status.php文件中，将前端post过来的info参数进行base64解码、json解码等简单操作后就拼接到请求url中。攻击者可配合匿名账户获取的ticket越权访问服务器中的资源。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2852.html
