---
title: WVP视频平台(国标28181) /api/push/list SQL 注入漏洞
cve: ''
severity: 高危
type: HW-2024,SQL注入
vendor: ''
product: WVP视频平台
published: '2024-07-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yu5VK1ntDotxhZ3uXBcMj6nCBqykLr2HDCFe8xAcjV6_FAe4AqDu3bohbcWr-XnGLyJ5AfZjzpBO57cJ9meIYpgiOVePJZB8DXf2teEeTMBDdXE-miZO
references:
- https://gobysec.net/updates#WVP
---

# WVP视频平台(国标28181) /api/push/list SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yu5VK1ntDotxhZ3uXBcMj6nCBqykLr2HDCFe8xAcjV6_FAe4AqDu3bohbcWr-XnGLyJ5AfZjzpBO57cJ9meIYpgiOVePJZB8DXf2teEeTMBDdXE-miZO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：HW-2024,SQL注入
- **影响产品**：WVP视频平台
- **收录日期**：2024-07-31
- **PoC 状态**：Not yet public

## 描述

WVP视频平台（国标28181）的/api/push/list接口存在SQL注入漏洞。攻击者可以通过构造恶意的SQL语句，在未授权的情况下访问数据库，窃取、篡改或删除数据，甚至可能获得数据库乃至服务器的控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#WVP
