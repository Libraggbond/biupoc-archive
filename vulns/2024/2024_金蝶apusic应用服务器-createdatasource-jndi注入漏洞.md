---
title: 金蝶Apusic应用服务器 createDataSource JNDI注入漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: 金蝶
product: 金蝶天燕Apusic应用服务器
published: '2024-04-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/96KQSGENpbfvkK5lT2ZO5bEl96csh9eDtNhcNMd-c--5sxdrnKkQkhAxFmMVgIDTtWKiqo_vhchsZ8N0WhCkDRK0ByCOgstLV6fXLL7IeEewk_H_AnmpUQ
references:
- https://www.ddpoc.com/DVB-2024-6628.html
---

# 金蝶Apusic应用服务器 createDataSource JNDI注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/96KQSGENpbfvkK5lT2ZO5bEl96csh9eDtNhcNMd-c--5sxdrnKkQkhAxFmMVgIDTtWKiqo_vhchsZ8N0WhCkDRK0ByCOgstLV6fXLL7IeEewk_H_AnmpUQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：金蝶天燕Apusic应用服务器
- **收录日期**：2024-04-04
- **PoC 状态**：Not yet public

## 描述

由于金蝶Apusic应用服务器权限验证不当，导致攻击者可以向createDataSource接口执行JNDI注入，造成远程代码执行。利用该漏洞需低版本JDK且需要服务器上有数据库驱动。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6628.html
