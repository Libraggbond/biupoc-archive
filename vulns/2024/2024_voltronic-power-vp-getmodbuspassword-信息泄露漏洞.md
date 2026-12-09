---
title: Voltronic Power VP getModbusPassword 信息泄露漏洞
cve: ''
severity: 高危
type: Info-Disclosure
vendor: ''
product: Voltronic Power
published: '2024-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/I-f_VagKa22BnOcruCcfazSt1-wIzgXKUIJ9hHB9DlI0dq33STTwrwHMSwHZYWeWTKn5sEeSz8XpmvshW_eRtsbEMfgpCqlZk6k6MeUuhP0GAA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2023-51587
- https://www.zerodayinitiative.com/advisories/ZDI-23-1892/
- https://github.com/advisories/GHSA-g29m-vq8m-35pg
- https://vuldb.com/vuln/248642
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.APP:MISC:VOLT-PW-VIEWPW-INF-DIS.html
- https://cve.imfht.com/vendor/Voltronic%20Power
---

# Voltronic Power VP getModbusPassword 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I-f_VagKa22BnOcruCcfazSt1-wIzgXKUIJ9hHB9DlI0dq33STTwrwHMSwHZYWeWTKn5sEeSz8XpmvshW_eRtsbEMfgpCqlZk6k6MeUuhP0GAA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Info-Disclosure
- **影响产品**：Voltronic Power
- **收录日期**：2024-08-14
- **PoC 状态**：Not yet public

## 描述

Voltronic Power VP存在信息泄露漏洞。该漏洞是由于getModbusPassword 方法对用户的请求验证不当。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2023-51587
- https://www.zerodayinitiative.com/advisories/ZDI-23-1892/
- https://github.com/advisories/GHSA-g29m-vq8m-35pg
- https://vuldb.com/vuln/248642
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.APP:MISC:VOLT-PW-VIEWPW-INF-DIS.html
- https://cve.imfht.com/vendor/Voltronic%20Power
