---
title: Jumpserver Jinja2 模版注入致远程代码执行漏洞
cve: ''
severity: 严重
type: SSTI
vendor: fit2cloud
product: Jumpserver
published: '2024-03-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sNwHsW0dao-nlBwW64iYS1wl9WRNJy1uwcGSh_OM7m8pLeF-scWQfAllOUJnS3KaRph5SwssELkv49RZYO_iXKKIHmJ5bQVcG9pMp_e6nfSLQnd4
references: []
---

# Jumpserver Jinja2 模版注入致远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sNwHsW0dao-nlBwW64iYS1wl9WRNJy1uwcGSh_OM7m8pLeF-scWQfAllOUJnS3KaRph5SwssELkv49RZYO_iXKKIHmJ5bQVcG9pMp_e6nfSLQnd4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SSTI
- **影响产品**：Jumpserver
- **收录日期**：2024-03-30
- **PoC 状态**：Not yet public

## 描述

JumpServer 是一款开源的堡垒主机和运维安全审计系统。攻击者可以利用 JumpServer 的 Ansible 中的 Jinja2 模板注入漏洞，在 Celery 容器中执行任意代码。由于 Celery 容器以 root 权限运行并具有数据库访问权限，攻击者可能从所有主机中窃取敏感信息或操纵数据库。这个漏洞在 v3.10.7 版本中已经被修复。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
