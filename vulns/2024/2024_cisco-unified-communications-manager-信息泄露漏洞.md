---
title: Cisco Unified Communications Manager 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: cisco
product: Cisco Unified Communications Manager
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/R44dTEZv-otWaqxdTjMTvqxjYARCD0n3Or0TOMQxg96vriuyVCHKVikTgY1OLwQLb8qutxGvsd2L68eZ79psCo8z9ePDO7ngOiDKsFYxq7XAdA
references:
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-cucm-inf-disc-wCxZNjL2.html
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-imp-inf-disc-cUPKuA5n
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-cucm-inf-disc-wCxZNjL2
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20180117-ucm.html
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20200122-cuc-info-disclosure.html
---

# Cisco Unified Communications Manager 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/R44dTEZv-otWaqxdTjMTvqxjYARCD0n3Or0TOMQxg96vriuyVCHKVikTgY1OLwQLb8qutxGvsd2L68eZ79psCo8z9ePDO7ngOiDKsFYxq7XAdA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Cisco Unified Communications Manager
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

Cisco Unified Communications Manager是美国思科（Cisco）公司的一款统一通信系统中的呼叫处理组件。该组件提供了一种可扩展、可分布和高可用的企业IP电话呼叫处理解决方案。 Cisco Unified Communications Manager存在信息泄露漏洞，该漏洞源于某些日志中存储了未加密的凭证。经过身份验证的远程攻击者在受影响的系统上以明文形式查看敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-cucm-inf-disc-wCxZNjL2.html
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-imp-inf-disc-cUPKuA5n
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-cucm-inf-disc-wCxZNjL2
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20180117-ucm.html
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20200122-cuc-info-disclosure.html
