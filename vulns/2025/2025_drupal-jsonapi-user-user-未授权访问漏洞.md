---
title: Drupal /jsonapi/user/user 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: drupal
product: Drupal
published: '2025-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YLwd6zkMmuvmkhJFr5I-zB5FgAIZXRA3STehTIW4SQmCOUUMS7QoF4u3w4y4j-VKpv6IHqlh0i4t1X7327qK0dRV12BI
references:
- https://medium.com/@srisowmya.nemani/unauthenticated-user-enumeration-via-drupal-json-api-9be48f412178
- https://www.drupal.org/docs/core-modules-and-themes/core-modules/jsonapi-module/security-considerations
- https://nvd.nist.gov/vuln/detail/CVE-2024-13258
- https://www.linkedin.com/pulse/exposing-usernames-via-drupal-jsonapi-silent-security-pandey-dc5ac
- https://www.tenable.com/plugins/was/115074
- https://www.drupal.org/project/jsonapi/issues/3033232
- https://www.drupal.org/sa-contrib-2024-022
- https://github.com/elttam/publications/blob/master/writeups/CVE-2023-5256.md
- https://www.drupal.org/project/jsonapi_security
- https://nvd.nist.gov/vuln/detail/CVE-2023-5256
---

# Drupal /jsonapi/user/user 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YLwd6zkMmuvmkhJFr5I-zB5FgAIZXRA3STehTIW4SQmCOUUMS7QoF4u3w4y4j-VKpv6IHqlh0i4t1X7327qK0dRV12BI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Drupal
- **收录日期**：2025-07-26
- **PoC 状态**：Not yet public

## 描述

Drupal是一款开源的内容管理框架，广泛应用于构建网站和应用程序。Drupal的/jsonapi/user/user接口存在信息泄露漏洞，未经身份验证的攻击者可以通过该接口获取用户的敏感信息，如用户名、电子邮件地址等，可能导致进一步的攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://medium.com/@srisowmya.nemani/unauthenticated-user-enumeration-via-drupal-json-api-9be48f412178
- https://www.drupal.org/docs/core-modules-and-themes/core-modules/jsonapi-module/security-considerations
- https://nvd.nist.gov/vuln/detail/CVE-2024-13258
- https://www.linkedin.com/pulse/exposing-usernames-via-drupal-jsonapi-silent-security-pandey-dc5ac
- https://www.tenable.com/plugins/was/115074
- https://www.drupal.org/project/jsonapi/issues/3033232
- https://www.drupal.org/sa-contrib-2024-022
- https://github.com/elttam/publications/blob/master/writeups/CVE-2023-5256.md
- https://www.drupal.org/project/jsonapi_security
- https://nvd.nist.gov/vuln/detail/CVE-2023-5256
