---
title: 速达软件 多款产品 /account/voucher/voucherauditdo!toEdit.action 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: 速达软件
published: '2025-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QTJqNCeOmAuCl5LosZE7WuLp6QbPUNQR5mHLG3UVRT24AzqixqytXRW_BEoXELCyDRkkaLI1pc9FppRhpYPsdDqQek0sfhIzLkXViDN809uZSY-ubSMV83hPtiCCoAooeQkTKAgie3C1g-TLgSTs
references:
- https://cn-sec.com/archives/3814579.html
---

# 速达软件 多款产品 /account/voucher/voucherauditdo!toEdit.action 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QTJqNCeOmAuCl5LosZE7WuLp6QbPUNQR5mHLG3UVRT24AzqixqytXRW_BEoXELCyDRkkaLI1pc9FppRhpYPsdDqQek0sfhIzLkXViDN809uZSY-ubSMV83hPtiCCoAooeQkTKAgie3C1g-TLgSTs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：速达软件
- **收录日期**：2025-02-28
- **PoC 状态**：Not yet public

## 描述

速达软件技术（广州）有限公司的多款产品存在命令执行漏洞。由于代码未对用户可控参数进行过滤，攻击者可以通过漏洞执行恶意构造的语句，从而执行任意命令或代码。这可能导致攻击者在服务器上执行任意命令、读写文件操作等，带来严重的安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3814579.html
