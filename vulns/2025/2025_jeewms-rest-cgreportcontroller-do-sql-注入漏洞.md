---
title: JeeWMS /rest/../cgReportController.do SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: jeewms
product: JeeWMS
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/97T0I1yhJTmhVUA1r6lIQ6AetE09H_mxp09IBMQ07ULkm_MmECKsq2QhpB_vvrVLS1etwSCcowZYmYP9B3bTxPxOoGbWM3kVOXkxk7YwUA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-8800.html
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFTVK
- https://nvd.nist.gov/vuln/detail/CVE-2024-11251
- https://nvd.nist.gov/vuln/detail/CVE-2024-53499
- https://www.cvedetails.com/cve/CVE-2024-11251/
- https://cve.imfht.com/detail/CVE-2024-11251?lang=en
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFTVK?skip_mobile=true
- https://vuldb.com/?id.284687
- https://app.opencve.io/cve/?vendor=huayi-tec&product=jeewms
---

# JeeWMS /rest/../cgReportController.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/97T0I1yhJTmhVUA1r6lIQ6AetE09H_mxp09IBMQ07ULkm_MmECKsq2QhpB_vvrVLS1etwSCcowZYmYP9B3bTxPxOoGbWM3kVOXkxk7YwUA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：JeeWMS
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

JeeWMS 是一款企业应用系统。在其 CgReportController 的 datagrid 方法中，代码未对参数进行适当验证，直接将用户输入嵌入到 SQL 语句中。当 configId 设置为 jckcs 时，攻击者可以通过构造恶意参数实现 SQL 注入，进而访问系统中的敏感数据。此外，AuthInterceptor 类中存在路径解析漏洞，攻击者可以通过特殊路径绕过拦截器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-8800.html
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFTVK
- https://nvd.nist.gov/vuln/detail/CVE-2024-11251
- https://nvd.nist.gov/vuln/detail/CVE-2024-53499
- https://www.cvedetails.com/cve/CVE-2024-11251/
- https://cve.imfht.com/detail/CVE-2024-11251?lang=en
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFTVK?skip_mobile=true
- https://vuldb.com/?id.284687
- https://app.opencve.io/cve/?vendor=huayi-tec&product=jeewms
