---
title: Hikvision Intercom Broadcasting System 操作系统命令注入漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: 海康威视
product: Hikvision Intercom Broadcasting System
published: '2023-12-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LDFUu1SJPDMUy1cDNrm4vfqcSjPcAZ_py93yi1wkGaQBf-1rM5h07wz5DTBwoZTMtBw9IVsINoaMXmNwZ2sE5iQ2r1VGLpujX-zaQLvKO8nD-JER8tagIt3Xs4SnzS7A
references:
- https://nvd.nist.gov/vuln/detail/CVE-2023-6895
- https://www.sentinelone.com/vulnerability-database/cve-2023-6895/
- https://vuldb.com/?id.248254
- https://www.lmboke.com/archives/hai-kang-wei-shi-dui-jiang-guang-bo-xi-tong-yuan-cheng-ming-ling-zhi-xing-lou-dong-cve-2023-6895
- https://avd.aliyun.com/detail?id=AVD-2023-6895
- https://blog.csdn.net/qq_36618918/article/details/135107451
- https://cve.imfht.com/poc_detail/73371f937d22c531aa2cb1a1a01b1d593eb6214e
- https://www.nsfocus.net/vulndb/92109
- https://advisories.checkpoint.com/defense/advisories/public/2024/cpai-2023-1637.html/
- https://github.com/projectdiscovery/nuclei-templates/issues/9168
---

# Hikvision Intercom Broadcasting System 操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LDFUu1SJPDMUy1cDNrm4vfqcSjPcAZ_py93yi1wkGaQBf-1rM5h07wz5DTBwoZTMtBw9IVsINoaMXmNwZ2sE5iQ2r1VGLpujX-zaQLvKO8nD-JER8tagIt3Xs4SnzS7A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Hikvision Intercom Broadcasting System
- **收录日期**：2023-12-18
- **PoC 状态**：Not yet public

## 描述

Hikvision Intercom Broadcasting System是中国海康威视（Hikvision）公司的一个对讲广播系统。 Hikvision Intercom Broadcasting System 3.0.3_20201113_RELEASE(HIK)版本存在操作系统命令注入漏洞，该漏洞源于文件/php/ping.php的参数jsondata[ip]会导致操作系统命令注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2023-6895
- https://www.sentinelone.com/vulnerability-database/cve-2023-6895/
- https://vuldb.com/?id.248254
- https://www.lmboke.com/archives/hai-kang-wei-shi-dui-jiang-guang-bo-xi-tong-yuan-cheng-ming-ling-zhi-xing-lou-dong-cve-2023-6895
- https://avd.aliyun.com/detail?id=AVD-2023-6895
- https://blog.csdn.net/qq_36618918/article/details/135107451
- https://cve.imfht.com/poc_detail/73371f937d22c531aa2cb1a1a01b1d593eb6214e
- https://www.nsfocus.net/vulndb/92109
- https://advisories.checkpoint.com/defense/advisories/public/2024/cpai-2023-1637.html/
- https://github.com/projectdiscovery/nuclei-templates/issues/9168
