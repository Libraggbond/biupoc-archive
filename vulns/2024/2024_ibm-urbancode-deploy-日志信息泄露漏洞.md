---
title: IBM UrbanCode Deploy 日志信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: IBM UrbanCode Deploy
published: '2024-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9quv1N5zH6BxJYbUZHAKcj2lBNUOg-lgwtcHrtO-agbMuT1P_SSI06BXOFcZHG752CEj0Gti_u1lRYiLmlzmYYvOT0F_aRb9
references:
- https://www.nsfocus.net/vulndb/113866
- https://nvd.nist.gov/vuln/detail/cve-2024-45091
- https://www.ibm.com/support/pages/security-bulletin-ibm-devops-deploy-ibm-urbancode-deploy-ucd-susceptible-insertion-sensitive-information-log-file-vulnerability-cve-2024-45091
- https://vuldb.com/vuln/292640
- https://www.ibm.com/support/pages/security-bulletin-ibm-devops-deploy-ibm-urbancode-deploy-ucd-may-be-vulnerable-sensitive-information-disclosure-cve-2024-22331
---

# IBM UrbanCode Deploy 日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9quv1N5zH6BxJYbUZHAKcj2lBNUOg-lgwtcHrtO-agbMuT1P_SSI06BXOFcZHG752CEj0Gti_u1lRYiLmlzmYYvOT0F_aRb9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：IBM UrbanCode Deploy
- **收录日期**：2024-04-14
- **PoC 状态**：Not yet public

## 描述

IBM UrbanCode Deploy（UCD）是美国国际商业机器（IBM）公司的一套应用自动化部署工具。该工具基于一个应用部署自动化管理信息模型，并通过远程代理技术，实现对复杂应用在不同环境下的自动化部署等。 IBM UrbanCode Deploy 存在日志信息泄露漏洞，该漏洞源于敏感值混淆不够，容易遭受敏感信息泄露漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/113866
- https://nvd.nist.gov/vuln/detail/cve-2024-45091
- https://www.ibm.com/support/pages/security-bulletin-ibm-devops-deploy-ibm-urbancode-deploy-ucd-susceptible-insertion-sensitive-information-log-file-vulnerability-cve-2024-45091
- https://vuldb.com/vuln/292640
- https://www.ibm.com/support/pages/security-bulletin-ibm-devops-deploy-ibm-urbancode-deploy-ucd-may-be-vulnerable-sensitive-information-disclosure-cve-2024-22331
