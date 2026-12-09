---
title: Jenkins Plugin Qualys 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: jenkins
product: Jenkins
published: '2024-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/69c5zPIgllTSVUnSB78sfPg89_XjO7tN9w2ZCY3Cz96Q5peUaK1r1as1JWCtI8QqvyIs820qlLy3HVpslMro6sjEOw
references:
- https://stack.chaitin.com/vuldb/detail/365c05e5-d6b1-4f57-80d2-5976661c67a3
---

# Jenkins Plugin Qualys 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/69c5zPIgllTSVUnSB78sfPg89_XjO7tN9w2ZCY3Cz96Q5peUaK1r1as1JWCtI8QqvyIs820qlLy3HVpslMro6sjEOw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Jenkins
- **收录日期**：2024-01-09
- **PoC 状态**：Not yet public

## 描述

Jenkins和Jenkins Plugin都是Jenkins开源的产品。Jenkins是一个应用软件。一个开源自动化服务器Jenkins提供了数百个插件来支持构建，部署和自动化任何项目。Jenkins Plugin是一个应用软件。 Jenkins Plugin Qualys 1.0.5及之前版本存在安全漏洞，该漏洞源于缺少权限检查，允许任何具有登录访问权限的用户注入有效载荷导致外部实体注入(XXE)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/365c05e5-d6b1-4f57-80d2-5976661c67a3
