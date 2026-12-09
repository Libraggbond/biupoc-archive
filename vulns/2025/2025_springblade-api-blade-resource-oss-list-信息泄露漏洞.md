---
title: SpringBlade /api/blade-resource/oss/list 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: spring
product: SpringBlade
published: '2025-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/po-i0CMHZ9v-yjMXELrsUmYIp-cZa3BwqFAihzFLjGJkJ6Pho4b9ardYMylSJgWsMkWqGvhCi1QX--QljvS9wvQ8OKLIKWCxkFDmt8bDmI_VZA
references:
- https://cn-sec.com/archives/3063208.html
- https://cn-sec.com/archives/3377078.html
- http://www.aqtd.com/nd.jsp?id=6693
- https://github.com/eeeeeeeeee-code/POC
- https://www.ddpoc.com/DVB-2024-6250.html
- https://pentest-tools.com/vulnerabilities-exploits/springblade-information-leakage_22427
---

# SpringBlade /api/blade-resource/oss/list 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/po-i0CMHZ9v-yjMXELrsUmYIp-cZa3BwqFAihzFLjGJkJ6Pho4b9ardYMylSJgWsMkWqGvhCi1QX--QljvS9wvQ8OKLIKWCxkFDmt8bDmI_VZA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：SpringBlade
- **收录日期**：2025-04-01
- **PoC 状态**：Not yet public

## 描述

SpringBlade 是一个由商业级项目升级优化而来的微服务架构，提供基于React和Vue的两个前端框架用于快速搭建企业级的SaaS多租户微服务平台。&nbsp;/api/blade-resource/oss/list接口存在信息泄露漏洞，未授权的攻击者可以通过该漏洞获取服务器大量敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3063208.html
- https://cn-sec.com/archives/3377078.html
- http://www.aqtd.com/nd.jsp?id=6693
- https://github.com/eeeeeeeeee-code/POC
- https://www.ddpoc.com/DVB-2024-6250.html
- https://pentest-tools.com/vulnerabilities-exploits/springblade-information-leakage_22427
