---
title: 森鑫炬水务企业综合运营平台 /Reports/Source/GetData 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: ''
published: '2026-10-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/51k6FyKwayNcr1H77uUY6OPrsdEx1iu95CRcmpIdeB2jkAwAYpuDbTMAjoFrSM2tEfWFhGgl_LOSZALOdpmhlMNJwF1vmfjyx-e1wy5h1jrs667fDCNTx8NriDPFytmlLB-iPqSAH3-0yY45Lw
references:
- https://gobysec.net/updates#
---

# 森鑫炬水务企业综合运营平台 /Reports/Source/GetData 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/51k6FyKwayNcr1H77uUY6OPrsdEx1iu95CRcmpIdeB2jkAwAYpuDbTMAjoFrSM2tEfWFhGgl_LOSZALOdpmhlMNJwF1vmfjyx-e1wy5h1jrs667fDCNTx8NriDPFytmlLB-iPqSAH3-0yY45Lw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **收录日期**：2026-10-30
- **PoC 状态**：Not yet public

## 描述

森鑫炬水务企业综合运营平台（又称水星一号）是重庆森鑫炬科技有限公司面向水务行业推出的综合运营管理平台，集成了物联网、云计算、大数据、数字孪生与人工智能等技术，覆盖原水、供水、污水、水环境等业务场景，广泛应用于水务集团、供水公司等行业客户。该产品 /Reports/Source/GetData 接口存在文件读取漏洞，未授权的攻击者可读取服务器上的任意文件，获取数据库连接配置、系统凭据与业务源码等敏感信息，为后续进一步攻击与横向渗透提供条件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
