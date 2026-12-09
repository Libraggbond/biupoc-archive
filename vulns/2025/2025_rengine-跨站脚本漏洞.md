---
title: reNgine 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Gin
published: '2025-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MU-ri393pEfmIL7NXPF9LyFfQn8g3I5P_1EhX9U99O8Es0yOAa5blrZdwCgnxqDxV1AhhVo
references:
- https://cve.imfht.com/detail/CVE-2025-24966
- https://zone.ci/aliyun/ali_nvd/376842.html
- https://cve.imfht.com/detail/CVE-2025-24967
- https://www.nsfocus.net/vulndb/116089
- https://www.cnnvd.org.cn/home/globalSearch?keyword=CVE-2025-24967
- https://www.nsfocus.net/vulndb/110220
- https://avd.aliyun.com/product?prod=rengine
- https://cve.imfht.com/product/reNgine
- https://github.com/yogeshojha/rengine/issues/1185
- https://github.com/yogeshojha/rengine/security
- https://nvd.nist.gov/vuln/detail/CVE-2024-43381
- https://www.securityium.com/a-vulnerability-in-rengine-cve-2024-43381/
- https://github.com/yogeshojha/rengine/security/advisories/GHSA-96q4-fj2m-jqf7
- https://rengine.wiki/security/
- https://nvd.nist.gov/vuln/detail/CVE-2025-61319
---

# reNgine 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MU-ri393pEfmIL7NXPF9LyFfQn8g3I5P_1EhX9U99O8Es0yOAa5blrZdwCgnxqDxV1AhhVo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Gin
- **收录日期**：2025-02-06
- **PoC 状态**：Not yet public

## 描述

reNgine是Yogesh Ojha个人开发者的一个用于 Web 应用程序的自动侦察框架。专注于通过引擎、侦察数据关联和组织、持续监控、由数据库和简单而直观的用户界面支持的高度可配置的流线型侦察过程。 reNgine 2.2.0及之前版本存在跨站脚本漏洞，该漏洞源于存在存储型跨站脚本(XSS)漏洞，允许在管理员查看或与受影响的用户条目交互时执行未经授权的脚本，对敏感的管理功能构成重大风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-24966
- https://zone.ci/aliyun/ali_nvd/376842.html
- https://cve.imfht.com/detail/CVE-2025-24967
- https://www.nsfocus.net/vulndb/116089
- https://www.cnnvd.org.cn/home/globalSearch?keyword=CVE-2025-24967
- https://www.nsfocus.net/vulndb/110220
- https://avd.aliyun.com/product?prod=rengine
- https://cve.imfht.com/product/reNgine
- https://github.com/yogeshojha/rengine/issues/1185
- https://github.com/yogeshojha/rengine/security
- https://nvd.nist.gov/vuln/detail/CVE-2024-43381
- https://www.securityium.com/a-vulnerability-in-rengine-cve-2024-43381/
- https://github.com/yogeshojha/rengine/security/advisories/GHSA-96q4-fj2m-jqf7
- https://rengine.wiki/security/
- https://nvd.nist.gov/vuln/detail/CVE-2025-61319
