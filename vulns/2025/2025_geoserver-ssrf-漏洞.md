---
title: GeoServer SSRF 漏洞
cve: ''
severity: 中危
type: SSRF
vendor: geoserver
product: GeoServer
published: '2025-06-12 18:53:26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ODWjZJ7F7V0FCX7Vuq8g6innU4L27sd5ObAobDGNG6f7Ro1bU8bi1G6mfsNP
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/GeoServer-TestWfsPost-%E6%8E%A5%E5%8F%A3%E6%9C%AA%E6%8E%88%E6%9D%83-SSRF-%E6%BC%8F%E6%B4%9E-CVE-2021-40822.md
- https://stack.chaitin.com/vuldb/detail/18774057-08e6-4667-a6ff-34cbb7f3d29f
- https://avd.aliyun.com/detail?id=AVD-2023-41339
- https://www.acunetix.com/vulnerabilities/web/geoserver-ssrf-cve-2021-40822/
- https://nvd.nist.gov/vuln/detail/CVE-2021-40822
- https://avd.aliyun.com/detail?id=AVD-2021-40822
- https://github.com/geoserver/geoserver/security/advisories/GHSA-5gw5-jccf-6hxw
- https://www.synacktiv.com/en/advisories/unauthenticated-server-side-request-forgery-crlf-injection-in-geoserver-wms
- https://nvd.nist.gov/vuln/detail/CVE-2024-29198
- https://geoserver.org/vulnerability/2025/06/10/cve-disclosure.html
- https://github.com/geoserver/geoserver/security/advisories/GHSA-r4hf-r8gj-jgw2
- https://github.com/geoserver/geoserver/security/advisories/GHSA-fjf5-xgmq-5525
---

# GeoServer SSRF 漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ODWjZJ7F7V0FCX7Vuq8g6innU4L27sd5ObAobDGNG6f7Ro1bU8bi1G6mfsNP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SSRF
- **影响产品**：GeoServer
- **收录日期**：2025-06-12 18:53:26
- **PoC 状态**：Not yet public

## 描述

GeoServer是GeoServer开源的一个用 Java 编写的开源软件服务器。允许用户共享和编辑地理空间数据。 GeoServer存在代码问题漏洞，该漏洞源于未设置Proxy Base URL时可通过Demo请求端点实现服务端请求伪造。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/GeoServer-TestWfsPost-%E6%8E%A5%E5%8F%A3%E6%9C%AA%E6%8E%88%E6%9D%83-SSRF-%E6%BC%8F%E6%B4%9E-CVE-2021-40822.md
- https://stack.chaitin.com/vuldb/detail/18774057-08e6-4667-a6ff-34cbb7f3d29f
- https://avd.aliyun.com/detail?id=AVD-2023-41339
- https://www.acunetix.com/vulnerabilities/web/geoserver-ssrf-cve-2021-40822/
- https://nvd.nist.gov/vuln/detail/CVE-2021-40822
- https://avd.aliyun.com/detail?id=AVD-2021-40822
- https://github.com/geoserver/geoserver/security/advisories/GHSA-5gw5-jccf-6hxw
- https://www.synacktiv.com/en/advisories/unauthenticated-server-side-request-forgery-crlf-injection-in-geoserver-wms
- https://nvd.nist.gov/vuln/detail/CVE-2024-29198
- https://geoserver.org/vulnerability/2025/06/10/cve-disclosure.html
- https://github.com/geoserver/geoserver/security/advisories/GHSA-r4hf-r8gj-jgw2
- https://github.com/geoserver/geoserver/security/advisories/GHSA-fjf5-xgmq-5525
