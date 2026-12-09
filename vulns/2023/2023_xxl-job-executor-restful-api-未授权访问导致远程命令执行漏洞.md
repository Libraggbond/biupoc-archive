---
title: XXL-JOB Executor Restful API 未授权访问导致远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: xuxueli
product: XXL-JOB
published: '2023-06-12 16:58:19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vv0sFvbq5sPoXLkZdLPoqZvGH2e-l_IWo0yI6T5bpHbNWV5fppUHby4Uy5PmJJJVV_qeWtxezO7LIGub_aQuai8qRY8yhCnNRf1DCUsAuOyKc5CIMZkqR9ZpU8UDIGpFCA04S-0
references:
- https://stack.chaitin.com/vuldb/detail/50f178fd-fe6d-4657-a7bf-2d945810e5e5
---

# XXL-JOB Executor Restful API 未授权访问导致远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vv0sFvbq5sPoXLkZdLPoqZvGH2e-l_IWo0yI6T5bpHbNWV5fppUHby4Uy5PmJJJVV_qeWtxezO7LIGub_aQuai8qRY8yhCnNRf1DCUsAuOyKc5CIMZkqR9ZpU8UDIGpFCA04S-0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：XXL-JOB
- **收录日期**：2023-06-12 16:58:19
- **PoC 状态**：Not yet public

## 描述

XXL-JOB是一个分布式任务调度平台。 其核心设计目标是快速开发、简单学习、轻量级、易扩展。 现在已经开源代码，接入了很多公司的线上产品线，比如电商业务。 O2O业务、大数据运营等。 XXL-JOB 默认情况下，XXL-JOB的API接口没有认证措施。 未经授权的攻击者可以构造恶意请求，导致远程执行命令并直接控制服务器。 漏洞利用无需登录，实际风险极高。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/50f178fd-fe6d-4657-a7bf-2d945810e5e5
