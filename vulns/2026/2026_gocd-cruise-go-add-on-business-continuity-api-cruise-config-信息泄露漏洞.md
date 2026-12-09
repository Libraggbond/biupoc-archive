---
title: GoCD Cruise /go/add-on/business-continuity/api/cruise_config 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: thoughtworks
product: GoCD
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2Z41JHKpcoBcmly_3jaBxrAs8KNiZcs5XIphf5onbUEFWyRbosYNrfe4XiBODjPU8SlFFzb8KEp48oVTZTJ52yiq4dyaHcagdSpkcyzXgWToh9ReI6-6xF9GqKmIr5kO277Dyg
references:
- https://attackerkb.com/topics/ShpnUFlqDz/pre-auth-takeover-of-build-pipelines-in-gocd-cve-2021-43287
- https://blog.sonarsource.com/gocd-pre-auth-pipeline-takeover
- https://censys.com/blog/gocd-unauthenticated-takeover
- https://nvd.nist.gov/vuln/detail/CVE-2021-43287
- https://pulsesecurity.co.nz/advisories/GOCD-Multiple-Vulnerabilities
---

# GoCD Cruise /go/add-on/business-continuity/api/cruise_config 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2Z41JHKpcoBcmly_3jaBxrAs8KNiZcs5XIphf5onbUEFWyRbosYNrfe4XiBODjPU8SlFFzb8KEp48oVTZTJ52yiq4dyaHcagdSpkcyzXgWToh9ReI6-6xF9GqKmIr5kO277Dyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：GoCD
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

GoCD是ThoughtWorks公司推出的开源持续交付/持续集成（CD/CI）平台，是企业级DevOps工具的首选平台。该产品采用Java开发，提供可视化流水线、版本控制集成、自动化部署、环境管理等功能，广泛应用于软件开发、测试、运维等DevOps场景。GoCD /go/add-on/business-continuity/api/cruise_config 接口存在信息泄露漏洞，攻击者可通过该接口获取系统敏感配置信息，包括API密钥、Webhook密钥等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://attackerkb.com/topics/ShpnUFlqDz/pre-auth-takeover-of-build-pipelines-in-gocd-cve-2021-43287
- https://blog.sonarsource.com/gocd-pre-auth-pipeline-takeover
- https://censys.com/blog/gocd-unauthenticated-takeover
- https://nvd.nist.gov/vuln/detail/CVE-2021-43287
- https://pulsesecurity.co.nz/advisories/GOCD-Multiple-Vulnerabilities
