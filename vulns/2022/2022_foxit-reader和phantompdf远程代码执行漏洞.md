---
title: Foxit Reader和PhantomPDF远程代码执行漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: Reader
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jRqG3txn4-K7BKsas3_Q-AmDs0fn14NO2ix10EzsOXpmDh_6R4rDzSkm87Uy1m0YgU3cpJCi3LqTvqh54cU-uVsuyOjlfg28cX1NpA
references:
- https://zhuanlan.zhihu.com/p/639648522
- https://zone.ci/aliyun/ali_nvd/160678.html
- https://sites.lynu.edu.cn/xxhzx/info/1165/1255.htm
- https://www.tenablecloud.cn/plugins/nessus/213089
- https://it.shutcm.edu.cn/2023/0529/c5772a153201/page.htm
- https://avd.aliyun.com/detail?id=AVD-2024-7725
- https://www.secrss.com/articles/50310
- https://www.cnvd.org.cn/flaw/show/CNVD-2018-23228
- https://bwc.ccnu.edu.cn/xxhbgs2024/info/1024/4016.htm
- https://zeropath.com/blog/cve-2025-32451-foxit-reader-memory-corruption
- https://www.venustech.com.cn/new_type/aqtg/20230310/25294.html
- https://www.foxit.com/support/security-bulletins.html
- https://zeropath.com/blog/cve-2025-9328-foxit-pdf-reader-prc-oob-read
- https://www.sentinelone.com/vulnerability-database/cve-2022-28672/
- https://sec-consult.com/vulnerability-lab/advisory/outdated-javascript-engine-leads-to-rce-in-foxit-pdf-reader/
- https://nvd.nist.gov/vuln/detail/cve-2024-30337
- https://hackmag.com/security/foxit-rce
- https://blogs.cisco.com/security/talos/vuln-spotlight-foxit-rce
- https://www.sentinelone.com/vulnerability-database/cve-2023-27363/
---

# Foxit Reader和PhantomPDF远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jRqG3txn4-K7BKsas3_Q-AmDs0fn14NO2ix10EzsOXpmDh_6R4rDzSkm87Uy1m0YgU3cpJCi3LqTvqh54cU-uVsuyOjlfg28cX1NpA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Reader
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Foxit Reader是中国福昕（Foxit）软件公司的出品的一款小型的PDF文档查看和打印程序，PhantomPDF是一个商业版。Foxit Reader和PhantomPDF 8.0.0.624以及更早的版本存在安全漏洞，当打开精心构造的PDF文件时，可触发堆溢出（Out-of-Bounds Write）漏洞，攻击者可利用该漏洞远程执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/639648522
- https://zone.ci/aliyun/ali_nvd/160678.html
- https://sites.lynu.edu.cn/xxhzx/info/1165/1255.htm
- https://www.tenablecloud.cn/plugins/nessus/213089
- https://it.shutcm.edu.cn/2023/0529/c5772a153201/page.htm
- https://avd.aliyun.com/detail?id=AVD-2024-7725
- https://www.secrss.com/articles/50310
- https://www.cnvd.org.cn/flaw/show/CNVD-2018-23228
- https://bwc.ccnu.edu.cn/xxhbgs2024/info/1024/4016.htm
- https://zeropath.com/blog/cve-2025-32451-foxit-reader-memory-corruption
- https://www.venustech.com.cn/new_type/aqtg/20230310/25294.html
- https://www.foxit.com/support/security-bulletins.html
- https://zeropath.com/blog/cve-2025-9328-foxit-pdf-reader-prc-oob-read
- https://www.sentinelone.com/vulnerability-database/cve-2022-28672/
- https://sec-consult.com/vulnerability-lab/advisory/outdated-javascript-engine-leads-to-rce-in-foxit-pdf-reader/
- https://nvd.nist.gov/vuln/detail/cve-2024-30337
- https://hackmag.com/security/foxit-rce
- https://blogs.cisco.com/security/talos/vuln-spotlight-foxit-rce
- https://www.sentinelone.com/vulnerability-database/cve-2023-27363/
