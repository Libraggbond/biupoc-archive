---
title: DataEase Redshift 后台远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: dataease
product: DataEase
published: '2025-07-01 10:54:58'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1jl2_-Gaud7_qTvQbSdSXQWTqetU3kEBtzx88FjEKZPEr-w-QiBN-OGpI26N45qC1rSbqrumn0FxIyppRDm9uGf1lC6As88iZw-7
references:
- https://github.com/dataease/dataease/security/advisories/GHSA-hxw4-vpfp-frgv
- https://github.com/dataease/dataease/security/advisories/GHSA-jc9q-3jfw-mch4
- https://github.com/dataease/dataease/security/advisories/GHSA-8wg2-9gwc-5fx2
- https://github.com/dataease/dataease/security/advisories/GHSA-6pq2-6q8x-mp2r
- https://github.com/dataease/dataease/security/advisories/GHSA-mfg2-qr5c-99pp
- https://www.cnblogs.com/gobybot/p/18912915
- https://avd.aliyun.com/detail?id=AVD-2024-55952
- https://blog.csdn.net/m0_46699477/article/details/148456739
- https://cloud.tencent.com/developer/article/2651906
- https://github.com/dataease/dataease/security/advisories/GHSA-23qw-9qrh-9rr8
---

# DataEase Redshift 后台远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1jl2_-Gaud7_qTvQbSdSXQWTqetU3kEBtzx88FjEKZPEr-w-QiBN-OGpI26N45qC1rSbqrumn0FxIyppRDm9uGf1lC6As88iZw-7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：DataEase
- **收录日期**：2025-07-01 10:54:58
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/dataease/dataease/security/advisories/GHSA-hxw4-vpfp-frgv
- https://github.com/dataease/dataease/security/advisories/GHSA-jc9q-3jfw-mch4
- https://github.com/dataease/dataease/security/advisories/GHSA-8wg2-9gwc-5fx2
- https://github.com/dataease/dataease/security/advisories/GHSA-6pq2-6q8x-mp2r
- https://github.com/dataease/dataease/security/advisories/GHSA-mfg2-qr5c-99pp
- https://www.cnblogs.com/gobybot/p/18912915
- https://avd.aliyun.com/detail?id=AVD-2024-55952
- https://blog.csdn.net/m0_46699477/article/details/148456739
- https://cloud.tencent.com/developer/article/2651906
- https://github.com/dataease/dataease/security/advisories/GHSA-23qw-9qrh-9rr8
