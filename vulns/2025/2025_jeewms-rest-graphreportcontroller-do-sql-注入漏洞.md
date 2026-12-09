---
title: JeeWMS /rest/../graphReportController.do SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: jeewms
product: JeeWMS
published: '2025-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/I7BiEc1qEkpqify_14cklMzWvu-vu45152YjAxivLhUlWlNVQAfuGCEpVLA4Q1IHmkUypIeZA1xTpKLvcRCQIkllm3d0Z8tYPdP0awTu-wKkpA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FgraphReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://nvd.nist.gov/vuln/detail/CVE-2025-0392
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFK93
- https://vuldb.com/vuln/291126
- https://cve.imfht.com/detail/CVE-2025-0392?lang=en
- https://github.com/advisories/GHSA-gc9p-x2hj-5595
- https://mrxn.net/jswz/JeeWMS-cgAutoListController-sort-order-sqli.html
- https://cn-sec.com/archives/4619173.html
- https://app.opencve.io/cve/?vendor=huayi-tec&product=jeewms
---

# JeeWMS /rest/../graphReportController.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I7BiEc1qEkpqify_14cklMzWvu-vu45152YjAxivLhUlWlNVQAfuGCEpVLA4Q1IHmkUypIeZA1xTpKLvcRCQIkllm3d0Z8tYPdP0awTu-wKkpA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：JeeWMS
- **收录日期**：2025-02-28
- **PoC 状态**：Not yet public

## 描述

JeeWMS 是一款企业应用系统。在其 graphReportController 的 datagridGraph 方法中，代码未对参数进行适当验证，直接将用户输入嵌入到 SQL 语句中。当 configId 设置为特定值时，攻击者可以通过构造恶意参数实现 SQL 注入，进而访问系统中的敏感数据。此外，AuthInterceptor 类中存在路径解析漏洞，攻击者可以通过特殊路径绕过拦截器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FgraphReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://nvd.nist.gov/vuln/detail/CVE-2025-0392
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFK93
- https://vuldb.com/vuln/291126
- https://cve.imfht.com/detail/CVE-2025-0392?lang=en
- https://github.com/advisories/GHSA-gc9p-x2hj-5595
- https://mrxn.net/jswz/JeeWMS-cgAutoListController-sort-order-sqli.html
- https://cn-sec.com/archives/4619173.html
- https://app.opencve.io/cve/?vendor=huayi-tec&product=jeewms
