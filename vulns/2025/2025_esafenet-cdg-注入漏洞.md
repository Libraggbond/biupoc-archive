---
title: EsafeNet CDG 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: esafenet
product: EsafeNet CDG
published: '2025-03-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4oigX2urYgYf6s7vtKjQ5KwDJXSPYMp4D7-Rw7h2LWPh2dTTc6KYV2MZeYQsf5Sc2H0
references:
- https://avd.aliyun.com/detail?id=AVD-2024-42885
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9ACDG%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FDelHookService%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(CVE-2024-10660).md
- https://www.knowsafe.com/ti/info/0/993933
- https://www.nsfocus.net/vulndb/113985
- https://avd.aliyun.com/detail?id=AVD-2025-1840
- https://cve.imfht.com/detail/CVE-2024-10500
- https://nvd.nist.gov/vuln/detail/cve-2024-42885
- https://www.knowsafe.com/ti/info/0/993289
- https://cn-sec.com/archives/2937969.html
- https://avd.aliyun.com/detail?id=AVD-2025-1841
---

# EsafeNet CDG 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4oigX2urYgYf6s7vtKjQ5KwDJXSPYMp4D7-Rw7h2LWPh2dTTc6KYV2MZeYQsf5Sc2H0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：EsafeNet CDG
- **收录日期**：2025-03-06
- **PoC 状态**：Not yet public

## 描述

EsafeNet CDG是中国亿赛通（EsafeNet）公司的一套文档安全管理系统。 EsafeNet CDG 5.6.3.154.205版本存在注入漏洞，该漏洞源于/CDGServer3/logManagement/ClientSortLog.jsp文件中的startDate/endDate参数处理不当，导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-42885
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9ACDG%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FDelHookService%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(CVE-2024-10660).md
- https://www.knowsafe.com/ti/info/0/993933
- https://www.nsfocus.net/vulndb/113985
- https://avd.aliyun.com/detail?id=AVD-2025-1840
- https://cve.imfht.com/detail/CVE-2024-10500
- https://nvd.nist.gov/vuln/detail/cve-2024-42885
- https://www.knowsafe.com/ti/info/0/993289
- https://cn-sec.com/archives/2937969.html
- https://avd.aliyun.com/detail?id=AVD-2025-1841
