---
title: HP LoadRunner 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: HP LoadRunner
published: '2014-04-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1eakm_dbVVJvbcxDI3exQKfAjuEg-BDE8eA0YsHDrtVcUpP5cv1Rkjc1rn55hDSjIbLwhYKysl1w5lyUVaWtq2w
references:
- https://www.tenablecloud.cn/plugins/nessus/51812
- https://cve.imfht.com/detail/CVE-2013-4798
- https://zh-cn.tenable.com/plugins/nessus/59718
- https://www.h3c.com/cn/d_201505/870088_30003_0.htm
- https://zone.ci/aliyun/ali_nvd/201172.html
- https://cve.imfht.com/detail/CVE-2013-4801
- https://www.netentsec.com/support/show-loopholeupgrade-4430.html
- https://www.nsfocus.net/vulndb/24187
- https://www.tenablecloud.cn/plugins/nessus/83993
- https://avd.aliyun.com/product?prod=loadrunner
- https://www.tenable.com/plugins/nessus/51812
- https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbgn03712en_us&docLocale=en_US
- https://nvd.nist.gov/vuln/detail/cve-2016-8512
- https://www.zerodayinitiative.com/advisories/ZDI-13-207/
---

# HP LoadRunner 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1eakm_dbVVJvbcxDI3exQKfAjuEg-BDE8eA0YsHDrtVcUpP5cv1Rkjc1rn55hDSjIbLwhYKysl1w5lyUVaWtq2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：HP LoadRunner
- **收录日期**：2014-04-19
- **PoC 状态**：Not yet public

## 描述

HP LoadRunner是美国惠普（HP）公司的一套性能负载测试工具。该工具可通过系统监控和用户监控功能以及大量分析组件对应用的性能进行测试，检测并有效隔离性能瓶颈。 HP LoadRunner 11.52及之前版本的Virtual User Generator组件中存在安全漏洞。远程攻击者可利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenablecloud.cn/plugins/nessus/51812
- https://cve.imfht.com/detail/CVE-2013-4798
- https://zh-cn.tenable.com/plugins/nessus/59718
- https://www.h3c.com/cn/d_201505/870088_30003_0.htm
- https://zone.ci/aliyun/ali_nvd/201172.html
- https://cve.imfht.com/detail/CVE-2013-4801
- https://www.netentsec.com/support/show-loopholeupgrade-4430.html
- https://www.nsfocus.net/vulndb/24187
- https://www.tenablecloud.cn/plugins/nessus/83993
- https://avd.aliyun.com/product?prod=loadrunner
- https://www.tenable.com/plugins/nessus/51812
- https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbgn03712en_us&docLocale=en_US
- https://nvd.nist.gov/vuln/detail/cve-2016-8512
- https://www.zerodayinitiative.com/advisories/ZDI-13-207/
