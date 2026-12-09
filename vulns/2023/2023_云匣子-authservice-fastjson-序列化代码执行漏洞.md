---
title: 云匣子 authService fastjson 序列化代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: 云匣子
published: '2023-05-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FkrXCZwB77ez0ybEuCP6hqgygoToUxYZb7kzscdLkL4KaoQTOM-IAxAUMHQB7VVenRekclcxdtARGx3jVn8_t1LmqIfZhLmRiybLIbRnwbkw9zOasA
references:
- https://gobysec.net/updates#Yun-Box
---

# 云匣子 authService fastjson 序列化代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FkrXCZwB77ez0ybEuCP6hqgygoToUxYZb7kzscdLkL4KaoQTOM-IAxAUMHQB7VVenRekclcxdtARGx3jVn8_t1LmqIfZhLmRiybLIbRnwbkw9zOasA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：云匣子
- **收录日期**：2023-05-12
- **PoC 状态**：Not yet public

## 描述

云匣子是一款云安宝研发的租户连接云资源的安全管理工具，能够帮助云租户更加安全、精细地管理云上的虚拟机、数据库等资源。它结合了多年的运维和安全实践经验，将云上的运维和安全有机结合，实现对运维过程的事前规划、事中控制和事后审计。同时，云匣子还集成了自动化运维、资产拓扑发现、账号安全等功能，提供全面可靠的云安全管理服务。云匣子使用存在漏洞 fastjson 组件，黑客可通过fastjson 序列化漏洞对云匣子发起攻击获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Yun-Box
