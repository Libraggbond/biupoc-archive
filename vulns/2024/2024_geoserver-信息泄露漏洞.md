---
title: GeoServer 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: geoserver
product: GeoServer
published: '2024-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XavSFo2EV3ImsIYrUjDLJq_TTE6i4HlG-RkGtGAMUcNJSl6qPD1dhYtDHiH0MjoCGzxu4LppDg
references:
- https://www.tenablecloud.cn/plugins/was/114530
- https://geoserver.org/vulnerability/2025/06/10/cve-disclosure.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-58360
- https://github.com/geoserver/geoserver/security/advisories/GHSA-fjf5-xgmq-5525
- https://zhuanlan.zhihu.com/p/1977408813893195757
- https://app.opencve.io/cve/?product=geoserver&vendor=osgeo
---

# GeoServer 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XavSFo2EV3ImsIYrUjDLJq_TTE6i4HlG-RkGtGAMUcNJSl6qPD1dhYtDHiH0MjoCGzxu4LppDg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：GeoServer
- **收录日期**：2024-12-19
- **PoC 状态**：Not yet public

## 描述

GeoServer是GeoServer开源的一个用 Java 编写的开源软件服务器。允许用户共享和编辑地理空间数据。 GeoServer 2.25.1之前版本存在信息泄露漏洞，该漏洞源于允许用户共享和编辑地理空间数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenablecloud.cn/plugins/was/114530
- https://geoserver.org/vulnerability/2025/06/10/cve-disclosure.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-58360
- https://github.com/geoserver/geoserver/security/advisories/GHSA-fjf5-xgmq-5525
- https://zhuanlan.zhihu.com/p/1977408813893195757
- https://app.opencve.io/cve/?product=geoserver&vendor=osgeo
