---
title: Jalios JPlatform SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: Jalios JPlatform
published: '2025-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qwYe4bHoL4xOrF3AdKmVIM114X6XhzVhxuk_bat15_JlH8b22d9_m8B3vWHRztxac86c7U9_K7Mb
references:
- https://avd.aliyun.com/detail?id=AVD-2025-0942
- https://nvd.nist.gov/vuln/detail/CVE-2025-0942
- https://www.vulncheck.com/advisories/jalios-jplatform-record-chooser-sqli
- https://cve.imfht.com/detail/CVE-2025-0942
- http://vozec.fr/researchs/jalios-research/
- https://github.com/advisories/GHSA-vv22-vwq7-hqwj
- https://cve.imfht.com/vendor/Jalios
- https://app.opencve.io/cve/?vendor=jalios&product=jcms
---

# Jalios JPlatform SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qwYe4bHoL4xOrF3AdKmVIM114X6XhzVhxuk_bat15_JlH8b22d9_m8B3vWHRztxac86c7U9_K7Mb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：Jalios JPlatform
- **收录日期**：2025-04-11
- **PoC 状态**：Not yet public

## 描述

Jalios JPlatform是Jalios公司的一个数字化工作平台。 Jalios JPlatform 10 SP6 10.0.6之前版本存在SQL注入漏洞，该漏洞源于DB选择器功能对SQL命令中特殊元素的中和不当，可能导致经过身份验证的管理员用户触发SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-0942
- https://nvd.nist.gov/vuln/detail/CVE-2025-0942
- https://www.vulncheck.com/advisories/jalios-jplatform-record-chooser-sqli
- https://cve.imfht.com/detail/CVE-2025-0942
- http://vozec.fr/researchs/jalios-research/
- https://github.com/advisories/GHSA-vv22-vwq7-hqwj
- https://cve.imfht.com/vendor/Jalios
- https://app.opencve.io/cve/?vendor=jalios&product=jcms
