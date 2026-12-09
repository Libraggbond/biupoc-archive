---
title: WordPress Plugin MStore API 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: wordpress
product: WordPress
published: '2023-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KOQZlArbXc00P6kgPrfLmKCsjHLvAke1x45gX7tRydsB-zSD79CQk4E7tvkRwd3n5IHaJ-peXGrW5cjTbNCDZF8i6WyT3sp_VpRydnjFFQ
references:
- https://www.vulncheck.com/advisories/wordpress-mstore-api-arbitrary-file-upload
- https://www.exploit-db.com/exploits/50379
- https://nvd.nist.gov/vuln/detail/CVE-2021-47933
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mstore-api/mstore-api-345-arbitrary-file-upload
- https://github.com/advisories/GHSA-5c3p-jrjh-vwpm
- https://cve.imfht.com/intel/602078
---

# WordPress Plugin MStore API 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KOQZlArbXc00P6kgPrfLmKCsjHLvAke1x45gX7tRydsB-zSD79CQk4E7tvkRwd3n5IHaJ-peXGrW5cjTbNCDZF8i6WyT3sp_VpRydnjFFQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：WordPress
- **收录日期**：2023-08-19
- **PoC 状态**：Not yet public

## 描述

WordPress Plugin MStore API的api/flutter_woo/config_file REST端点没有适当的授权(只检查插件是否有许可证)，也没有对请求中发送的配置文件进行足够的验证。因此，未经身份验证的用户可以使用这样的端点上传PHP文件，从而导致RCE

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.vulncheck.com/advisories/wordpress-mstore-api-arbitrary-file-upload
- https://www.exploit-db.com/exploits/50379
- https://nvd.nist.gov/vuln/detail/CVE-2021-47933
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mstore-api/mstore-api-345-arbitrary-file-upload
- https://github.com/advisories/GHSA-5c3p-jrjh-vwpm
- https://cve.imfht.com/intel/602078
