---
title: 天问物业ERP系统 OwnerVacantDownLoad 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 天问
product: 天问物业ERP系统
published: '2024-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uFdq41PR957q1LKTQD_bbsbU0KiDwqYBjMC2fmudeHv6QhpdEdNfqLiOjgrRaXBGzE832Qdl6YTWWkg3l05EmPwgpjIAgfYDmVx12ROmGFPBlcoH-nMtWVSgLDRH
references:
- https://stack.chaitin.com/vuldb/detail/9128460a-5b7d-475c-930f-1d793107a7b9
---

# 天问物业ERP系统 OwnerVacantDownLoad 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uFdq41PR957q1LKTQD_bbsbU0KiDwqYBjMC2fmudeHv6QhpdEdNfqLiOjgrRaXBGzE832Qdl6YTWWkg3l05EmPwgpjIAgfYDmVx12ROmGFPBlcoH-nMtWVSgLDRH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：天问物业ERP系统
- **收录日期**：2024-07-26
- **PoC 状态**：Not yet public

## 描述

天问物业ERP系统的/HM/M_main/InformationManage/OwnerVacantDownLoad.aspx接口存在任意文件读取漏洞。攻击者可以通过构造特定的请求，利用该漏洞读取服务器上的任意文件。漏洞出现在对OwnerVacantFile参数的处理上，由于未对输入路径进行严格的验证和限制，攻击者可以通过目录遍历（例如使用../）读取服务器上的敏感文件，如配置文件web.config。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/9128460a-5b7d-475c-930f-1d793107a7b9
