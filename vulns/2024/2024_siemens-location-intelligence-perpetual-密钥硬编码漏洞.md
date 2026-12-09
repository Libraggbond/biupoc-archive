---
title: Siemens Location Intelligence Perpetual 密钥硬编码漏洞
cve: ''
severity: 高危
type: 密码学问题
vendor: ''
product: Siemens Location Intelligence Perpetual
published: '2024-02-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8_x4_0pcJCKRHBPf-woeyDfrqDBhMyCM8h5xOilorsyZrx_YcMwhCvEmDCV9yqFAlOP2ezE3_wZGtDZkqMnvEOwOFAz1eR9FpRklwK-08ohLRMscTZR84w
references:
- https://cert-portal.siemens.com/productcert/html/ssa-580228.html
- https://www.nsfocus.net/vulndb/99954
- https://www.cnvd.org.cn/patchInfo/show/526506
- https://www.sentinelone.com/vulnerability-database/cve-2024-23816/
- https://github.com/advisories/GHSA-fh4v-qfgj-jxxw
- https://cve.imfht.com/product/Location%20Intelligence%20Perpetual%20Large
- https://www.sxxdckj.com/cms/a/Siemens-Location-Intelligence-shi-yong-ying-bian-ma-ping-ju-lou-dong.html
---

# Siemens Location Intelligence Perpetual 密钥硬编码漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8_x4_0pcJCKRHBPf-woeyDfrqDBhMyCM8h5xOilorsyZrx_YcMwhCvEmDCV9yqFAlOP2ezE3_wZGtDZkqMnvEOwOFAz1eR9FpRklwK-08ohLRMscTZR84w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：密码学问题
- **影响产品**：Siemens Location Intelligence Perpetual
- **收录日期**：2024-02-14
- **PoC 状态**：Not yet public

## 描述

Siemens Location Intelligence Perpetual是德国西门子（Siemens）公司的一系列位置智能系统。用于在智能地图或仪表板上对特定位置的数据（例如人口统计、交通、环境、经济和天气）进行分层可以揭示独特的见解。 Siemens 多款产品存在信任管理问题漏洞，该漏洞源于受影响的产品使用硬编码的秘密值来计算密钥哈希消息身份验证代码。以下产品及版本受到影响：Location Intelligence Perpetual Large V4.3 版本之前和 Location Intelligence Perpetual Medium V4.3 版本之前和 Location Intelligence Perpetual Non-Prod V4.3 版本之前和 Location Intelligence Perpetual Small V4.3 版本之前和 Location Intelligence SUS Large V4.3 版本之前和 Location Intelligence SUS Medium V4.3 版本之前和 Location Intelligence SUS Non-Prod V4.3 版本之前和 Location Intelligence SUS Small V4.3 版本之前。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cert-portal.siemens.com/productcert/html/ssa-580228.html
- https://www.nsfocus.net/vulndb/99954
- https://www.cnvd.org.cn/patchInfo/show/526506
- https://www.sentinelone.com/vulnerability-database/cve-2024-23816/
- https://github.com/advisories/GHSA-fh4v-qfgj-jxxw
- https://cve.imfht.com/product/Location%20Intelligence%20Perpetual%20Large
- https://www.sxxdckj.com/cms/a/Siemens-Location-Intelligence-shi-yong-ying-bian-ma-ping-ju-lou-dong.html
