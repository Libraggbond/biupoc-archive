---
title: JeeWMS /rest/../cgFormBuildController.do SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: jeewms
product: Jee WMS
published: '2025-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ty7hicEDz2iAnjlctVNiAm7T4wnErX39zKoygfAhIaui1DADjwmbB9mUq-JKhAZHVcqyjTEalvkyxSEgMcqATNCoW_5not5iSZUqc_mTUicpDg
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgFormBuildController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148209149
- https://www.ddpoc.com/DVB-2025-8801.html
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFKA8
- https://nvd.nist.gov/vuln/detail/CVE-2025-0391
- https://mrxn.net/jswz/JeeWMS-cgAutoListController-sort-order-sqli.html
- https://cn-sec.com/archives/tag/jeewms
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FgraphReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# JeeWMS /rest/../cgFormBuildController.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ty7hicEDz2iAnjlctVNiAm7T4wnErX39zKoygfAhIaui1DADjwmbB9mUq-JKhAZHVcqyjTEalvkyxSEgMcqATNCoW_5not5iSZUqc_mTUicpDg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：Jee WMS
- **收录日期**：2025-02-28
- **PoC 状态**：Not yet public

## 描述

JeeWMS 是一款企业应用系统，提供企业管理和业务支持功能。在其 cgFormBuildController 的 saveOrUpdate 方法中，代码未对参数进行适当验证，直接将用户输入嵌入到 SQL 语句中。当 configId 设置为 jckcs 时，攻击者可以通过构造恶意参数实现 SQL 注入，进而访问系统中的敏感数据。此外，AuthInterceptor 类中存在路径解析漏洞，攻击者可以通过特殊路径绕过拦截器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgFormBuildController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148209149
- https://www.ddpoc.com/DVB-2025-8801.html
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFKA8
- https://nvd.nist.gov/vuln/detail/CVE-2025-0391
- https://mrxn.net/jswz/JeeWMS-cgAutoListController-sort-order-sqli.html
- https://cn-sec.com/archives/tag/jeewms
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FgraphReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
