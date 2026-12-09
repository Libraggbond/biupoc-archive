---
title: KubePi 信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: fit2cloud
product: KubePi
published: '2023-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7RPJzr4F87_9clrBmnRLnURCygDIckX8mTbEimdHV651kVn9gch0L27F0pWSUYzeE7bf5A
references:
- https://stack.chaitin.com/vuldb/detail/4f8580dd-5185-47be-972d-62826dad730c
---

# KubePi 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7RPJzr4F87_9clrBmnRLnURCygDIckX8mTbEimdHV651kVn9gch0L27F0pWSUYzeE7bf5A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：KubePi
- **收录日期**：2023-07-22
- **PoC 状态**：Not yet public

## 描述

KubePi是一个K8s面板。它允许管理员导入多个Kubernetes集群，并且通过权限控制，将不同cluster、namespace的权限分配给指定用户。 KubePi 1.6.5之前版本存在信息泄露漏洞，该漏洞源于端点/kubepi/api/v1/users/search?pageNum=1&&pageSize=10泄漏任何用户的密码哈希。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/4f8580dd-5185-47be-972d-62826dad730c
