---
title: Django 调试信息泄露漏洞
cve: ''
severity: 中危
type: 不安全的配置
vendor: djangoproject
product: Django
published: '2021-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/A2dAillO_Rqn_pHn_ka2u3T8kZz0Gi4fwcZhUe_Gv4SrL3YuErqq6SQ2F4DrfKuJketr8bPEHBhtrA
references:
- https://stack.chaitin.com/vuldb/detail/a19981d5-c1bf-420d-83a2-ee3edeaf5d0b
---

# Django 调试信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A2dAillO_Rqn_pHn_ka2u3T8kZz0Gi4fwcZhUe_Gv4SrL3YuErqq6SQ2F4DrfKuJketr8bPEHBhtrA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：不安全的配置
- **影响产品**：Django
- **收录日期**：2021-03-11
- **PoC 状态**：Not yet public

## 描述

Django 调试信息泄露漏洞指的是 Django 在调试模式下，如果程序抛出异常，Django 会在网页上显示详细的错误信息，其中包括调用堆栈、代码片段、环境变量和物理路径等对攻击者有利的信息。利用这些信息攻击者可以扩大自己的攻击面，进一步的发起攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a19981d5-c1bf-420d-83a2-ee3edeaf5d0b
