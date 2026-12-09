---
title: openBI /index/icon/uploadIcon 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传,两高一弱
vendor: ''
product: openBI
published: '2024-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vHPQYHNEO0BYedpg5ooGURXLyfWLt7biVP8E7N_UJP8LddiT0d7xzLdqEJBOWygsziwfGPU5hOlxoaPesaiBQM8An-OOjWib
references:
- https://avd.aliyun.com/detail?id=AVD-2024-1035
- https://avd.aliyun.com/detail?id=AVD-2024-1036
- https://vuldb.com/?id.252310
- https://vuldb.com/?id.252311
- https://zone.ci/aliyun/ali_nvd/359862.html
- https://security.zone.ci/aliyun/ali_nvd/360999.html
- https://cve.imfht.com/detail/CVE-2024-1035?lang=en
- https://cve.imfht.com/detail/CVE-2024-1036?lang=en
- https://www.sentinelone.com/vulnerability-database/cve-2024-1035/
- https://www.sentinelone.com/vulnerability-database/cve-2024-1036/
---

# openBI /index/icon/uploadIcon 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vHPQYHNEO0BYedpg5ooGURXLyfWLt7biVP8E7N_UJP8LddiT0d7xzLdqEJBOWygsziwfGPU5hOlxoaPesaiBQM8An-OOjWib) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传,两高一弱
- **影响产品**：openBI
- **收录日期**：2024-12-27
- **PoC 状态**：Not yet public

## 描述

openBI 是一款开源的商业智能工具。该漏洞存在于 /index/icon/uploadIcon 接口中，攻击者可以通过上传特制的 PHP 文件，执行恶意代码，实现服务器的远程控制，可能导致敏感信息泄露、数据篡改等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-1035
- https://avd.aliyun.com/detail?id=AVD-2024-1036
- https://vuldb.com/?id.252310
- https://vuldb.com/?id.252311
- https://zone.ci/aliyun/ali_nvd/359862.html
- https://security.zone.ci/aliyun/ali_nvd/360999.html
- https://cve.imfht.com/detail/CVE-2024-1035?lang=en
- https://cve.imfht.com/detail/CVE-2024-1036?lang=en
- https://www.sentinelone.com/vulnerability-database/cve-2024-1035/
- https://www.sentinelone.com/vulnerability-database/cve-2024-1036/
