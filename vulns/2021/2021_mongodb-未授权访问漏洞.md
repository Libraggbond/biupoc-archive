---
title: MongoDB-未授权访问漏洞
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: mongodb
product: mongod
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iZOXNiarm39AdKzw0mjWOuNEdqWjkorYujJmGPqD98_xHL56aJrc7zbyiHFNlT4l2-nMuaM8VYA
references:
- https://www.ddpoc.com/DVB-2021-1279.html
---

# MongoDB-未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iZOXNiarm39AdKzw0mjWOuNEdqWjkorYujJmGPqD98_xHL56aJrc7zbyiHFNlT4l2-nMuaM8VYA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：mongod
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

开启MongoDB服务时不添加任何参数时,默认是没有权限验证的,任意攻击者都可以通过默认端口无需密码对数据库任意操作（增、删、改、查高危动作）而且可以远程访问数据库。导致泄露Mongodb中的数据库信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1279.html
