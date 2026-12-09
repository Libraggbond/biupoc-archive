---
title: JeeWMS /rest/../cgAutoListController.do SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: jeewms
product: JeeWMS
published: '2025-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qYStwSWSXNdzDE9FXAipC79IGd_JxjLCxSQkoC9uOkywLP38WxDjRIpWbo3SraTBWldICCLSdlwhWm7R8T0i2CMAy8U_0I5ZlvPVXhQG8Wav
references:
- https://mrxn.net/jswz/JeeWMS-cgAutoListController-sort-order-sqli.html
- https://gitee.com/erzhongxmu/JEEWMS/issues/IC2IV4
- https://www.ddpoc.com/DVB-2025-9119.html
- https://cn-sec.com/archives/3956270.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-5384
- https://gitee.com/erzhongxmu/JEEWMS/issues/IC5FNV
- https://www.sentinelone.com/vulnerability-database/cve-2025-5384/
- https://cn-sec.com/archives/3866325.html
- https://app.opencve.io/cve/?vendor=huayi-tec&product=jeewms
---

# JeeWMS /rest/../cgAutoListController.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qYStwSWSXNdzDE9FXAipC79IGd_JxjLCxSQkoC9uOkywLP38WxDjRIpWbo3SraTBWldICCLSdlwhWm7R8T0i2CMAy8U_0I5ZlvPVXhQG8Wav) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：JeeWMS
- **收录日期**：2025-04-01
- **PoC 状态**：Not yet public

## 描述

JeeWMS 是一款企业应用系统，提供企业管理和业务支持功能。在其 cgFormBuildController 的 saveOrUpdate 方法中，代码未对参数进行适当验证，直接将用户输入嵌入到 SQL 语句中。当 configId 设置为 jckcs 时，攻击者可以通过构造恶意参数实现 SQL 注入，进而访问系统中的敏感数据。此外，AuthInterceptor 类中存在路径解析漏洞，攻击者可以通过特殊路径绕过拦截器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/JeeWMS-cgAutoListController-sort-order-sqli.html
- https://gitee.com/erzhongxmu/JEEWMS/issues/IC2IV4
- https://www.ddpoc.com/DVB-2025-9119.html
- https://cn-sec.com/archives/3956270.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-5384
- https://gitee.com/erzhongxmu/JEEWMS/issues/IC5FNV
- https://www.sentinelone.com/vulnerability-database/cve-2025-5384/
- https://cn-sec.com/archives/3866325.html
- https://app.opencve.io/cve/?vendor=huayi-tec&product=jeewms
