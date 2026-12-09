---
title: 福建科立迅通信指挥调度平台down_file.php sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 福建科立迅通信指挥调度平台
published: '2024-03-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wvsMSVS_pg9kwBJKeE2N0oXqrcPMkMam0c5twwKjAU6cwJjSCWfoVswjlMayItkDUTznQPpEa629ygsykrlp2TgFbHatV-l3x1E8sii7HpIXSl77IXnjfrzpg7ruuQ8
references:
- https://www.ddpoc.com/DVB-2024-6498.html
---

# 福建科立迅通信指挥调度平台down_file.php sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wvsMSVS_pg9kwBJKeE2N0oXqrcPMkMam0c5twwKjAU6cwJjSCWfoVswjlMayItkDUTznQPpEa629ygsykrlp2TgFbHatV-l3x1E8sii7HpIXSl77IXnjfrzpg7ruuQ8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：福建科立迅通信指挥调度平台
- **收录日期**：2024-03-20
- **PoC 状态**：Not yet public

## 描述

福建科立迅通信调度平台 20240318 以及之前版本存在一个严重漏洞，影响了文件 api/client/down_file.php的一个未知功能。攻击者可以通过操纵参数 uuid 发起 SQL 注入攻击。攻击者可以远程发起攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6498.html
