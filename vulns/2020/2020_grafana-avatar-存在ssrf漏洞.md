---
title: Grafana avatar 存在SSRF漏洞
cve: ''
severity: 中危
type: SSRF
vendor: grafana
product: Grafana
published: '2020-06-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FG8nI7MYf5cNgVJ_YMVH8zXX-fvVfFnAEn_YEtbhfBJg-WnVqnice7U2knc-gYzjuGc3N7LE8a4
references:
- https://stack.chaitin.com/vuldb/detail/f14cb642-3cbc-471f-ad6a-e14a31cea6a6
---

# Grafana avatar 存在SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FG8nI7MYf5cNgVJ_YMVH8zXX-fvVfFnAEn_YEtbhfBJg-WnVqnice7U2knc-gYzjuGc3N7LE8a4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SSRF
- **影响产品**：Grafana
- **收录日期**：2020-06-04
- **PoC 状态**：Not yet public

## 描述

Grafana 3.0.1版本至7.0.1版本中的avatar功能存在SSRF漏洞，该漏洞源于不正确的访问控制。远程攻击者可利用该漏洞使其向任意URL发送请求，获取返回的信息（包括Grafana运行的网络）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/f14cb642-3cbc-471f-ad6a-e14a31cea6a6
