---
title: GitHub Enterprise Server 日志信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: github
product: GitHub Enterprise
published: '2023-12-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dUggPc7PJlTgfBKHUQoGqQLRkVeWGjFOjbtFBrUqnI_x_hYykNQ78XTL93Vyj9IaV_Jsfu3R7LvKugsh2ed9TT6D0vqmVmNBdxaNZg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2023-6746
- https://strobes.co/vi/cve/CVE-2023-6746
- https://vulners.com/euvd/EUVD-2023-58959
- https://cve.imfht.com/detail/CVE-2023-6746
---

# GitHub Enterprise Server 日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dUggPc7PJlTgfBKHUQoGqQLRkVeWGjFOjbtFBrUqnI_x_hYykNQ78XTL93Vyj9IaV_Jsfu3R7LvKugsh2ed9TT6D0vqmVmNBdxaNZg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：GitHub Enterprise
- **收录日期**：2023-12-23
- **PoC 状态**：Not yet public

## 描述

GitHub Enterprise Server是美国GitHub开源的一个应用软件。提供一个将自己的GitHub实例设置为虚拟设备，从而提供可扩展，易于管理的平台。 GitHub Enterprise Server 3.17.19之前、3.8.12之前、3.9.7之前、3.10.4之前和 3.11.1之前版本存在日志信息泄露漏洞，该漏洞源于后端服务的日志文件存在敏感信息，当与其他网络钓鱼技术结合使用时，可能导致中间人攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2023-6746
- https://strobes.co/vi/cve/CVE-2023-6746
- https://vulners.com/euvd/EUVD-2023-58959
- https://cve.imfht.com/detail/CVE-2023-6746
