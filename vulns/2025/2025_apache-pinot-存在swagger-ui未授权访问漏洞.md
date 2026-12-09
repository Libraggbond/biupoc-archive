---
title: Apache Pinot 存在swagger-ui未授权访问漏洞
cve: ''
severity: 低危
type: 认证绕过/未认证
vendor: apache
product: Apache Pinot
published: '2025-06-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nHcHYZAzYkOeJHPMQIozMCDR5YicKO0Hf0pm9LvyW-6XNtwlkPdUal1b08fKo4jQD1DEnOWODEF3SAONWXLQBOYT72-ALEAuIGaV_Co
references:
- https://github.com/apache/pinot/issues/7900
- https://docs.pinot.apache.org/release-0.12.1/basics/releases/0.9.2
- https://github.com/advisories/GHSA-6jwp-4wvj-6597
- https://lists.apache.org/thread/hsm0b2w8qr0sqy4rj1mfnnw286tslpzc
- https://cloud.tencent.com/developer/article/2160217
- https://juejin.cn/post/7294301361835720730
- https://www.moonsec.com/4096.html
- https://siembiot.eu/cyber-security-news/apache-pinot-vulnerability-let-remote-attackers-bypass-authentication/33296
- https://securityonline.info/critical-vulnerability-discovered-in-apache-pinot-authentication-bypass-exposes-systems-to-severe-risk/
---

# Apache Pinot 存在swagger-ui未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nHcHYZAzYkOeJHPMQIozMCDR5YicKO0Hf0pm9LvyW-6XNtwlkPdUal1b08fKo4jQD1DEnOWODEF3SAONWXLQBOYT72-ALEAuIGaV_Co) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Apache Pinot
- **收录日期**：2025-06-26
- **PoC 状态**：Not yet public

## 描述

Apache Pinot 1.3 版本以下存在swagger-ui未授权访问漏洞，攻击者可利用该漏洞构造恶意请求接口造成服务器敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/apache/pinot/issues/7900
- https://docs.pinot.apache.org/release-0.12.1/basics/releases/0.9.2
- https://github.com/advisories/GHSA-6jwp-4wvj-6597
- https://lists.apache.org/thread/hsm0b2w8qr0sqy4rj1mfnnw286tslpzc
- https://cloud.tencent.com/developer/article/2160217
- https://juejin.cn/post/7294301361835720730
- https://www.moonsec.com/4096.html
- https://siembiot.eu/cyber-security-news/apache-pinot-vulnerability-let-remote-attackers-bypass-authentication/33296
- https://securityonline.info/critical-vulnerability-discovered-in-apache-pinot-authentication-bypass-exposes-systems-to-severe-risk/
