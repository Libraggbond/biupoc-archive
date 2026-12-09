---
title: 关于NC Cloud、YonBIP高级版接收或拒绝offer接口存在SQL注入漏洞修复通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: NC Cloud YonBIP
published: '2025-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dWVFwBSHelQ1JW-bDUXAQkUkDwYHwmdb4kYxb19pkxSfcJ1KpPmaQ_g7cjiTqVA4mZ7epFDxKA3jHrBgDCCag6ehQRyW6VQlFwmqmcuALHixthcw5ng93OEdScKeR7N8E2zRa_yFwKYUaxKYfw1eW82Onpk72w
references:
- https://www.ufida168.com/case_detail/3471.html
---

# 关于NC Cloud、YonBIP高级版接收或拒绝offer接口存在SQL注入漏洞修复通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dWVFwBSHelQ1JW-bDUXAQkUkDwYHwmdb4kYxb19pkxSfcJ1KpPmaQ_g7cjiTqVA4mZ7epFDxKA3jHrBgDCCag6ehQRyW6VQlFwmqmcuALHixthcw5ng93OEdScKeR7N8E2zRa_yFwKYUaxKYfw1eW82Onpk72w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：NC Cloud YonBIP
- **收录日期**：2025-04-24
- **PoC 状态**：Not yet public

## 描述

NC Cloud、YonBIP高级版人力模块RejectOfferAction/AcceptOfferAction，这两个接口的&nbsp;billid&nbsp;参数存在sql注入问题，利用漏洞可以在目标服务器上执行任意代码，从而窃取服务器敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/case_detail/3471.html
