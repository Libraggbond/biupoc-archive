---
title: 云匣子系统 /ssoToolReport 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: 云匣子系统
published: '2024-09-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uhYcKqX3hEOqiKFWwxAg642M5hOvLF8IltXNY3npH48VDCxL8-QPwoOB_tT3u01TyJ0jDobwm71JWCvep-y3AKBQeK9o5rUlt-bAlg
references: []
---

# 云匣子系统 /ssoToolReport 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uhYcKqX3hEOqiKFWwxAg642M5hOvLF8IltXNY3npH48VDCxL8-QPwoOB_tT3u01TyJ0jDobwm71JWCvep-y3AKBQeK9o5rUlt-bAlg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：云匣子系统
- **收录日期**：2024-09-14
- **PoC 状态**：Not yet public

## 描述

云匣子是租户连接云资源的安全管理工具，帮助云租户更加安全、精细的管理云上的虚拟机、数据库等资源。云安宝结合多年的运维和安全实践，将云上的运维和安全有机结合，实现对运维过程的事前规划、事中控制和事后审计。云匣子管理系统&nbsp;/ssoToolRepor接口存在一个fastjson反序列化漏洞，使得攻击者可以通过构造特定的请求远程执行恶意代码。此漏洞可能导致攻击者获取系统权限、执行任意命令，严重威胁系统的机密性和完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
