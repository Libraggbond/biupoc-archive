---
title: 大华-DSS /portal/attachment_clearTempFile.action SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,HW-2024
vendor: 大华
product: 大华DSS
published: '2024-08-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/82QlT3WPjNQNztq_LdE3Dgl6Flqx8ZmRlnWHYoKgF5Pe9_9I9CQHbv3r_uGA1zFfRpxw_Y3e6r7LFtJSAum4sVPfkXNGEglRhu-rJMkiXHzYjb8H8zJl142Irp0
references: []
---

# 大华-DSS /portal/attachment_clearTempFile.action SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/82QlT3WPjNQNztq_LdE3Dgl6Flqx8ZmRlnWHYoKgF5Pe9_9I9CQHbv3r_uGA1zFfRpxw_Y3e6r7LFtJSAum4sVPfkXNGEglRhu-rJMkiXHzYjb8H8zJl142Irp0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,HW-2024
- **影响产品**：大华DSS
- **收录日期**：2024-08-13
- **PoC 状态**：Not yet public

## 描述

大华&nbsp;DSS&nbsp;数字监控系统是大华开发的一款安防视频监控系统，拥有实时监视、云台操作、录像回放、报警处理、设备管理等功能。大华 DSS存在SQL注入漏洞，攻击者 向 attachment_clearTempFile.action 路由发送特殊构造的数据包，利用报错注入获取数据库敏感信息。攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。&nbsp;

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
