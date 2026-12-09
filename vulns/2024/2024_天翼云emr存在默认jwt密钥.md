---
title: 天翼云EMR存在默认JWT密钥
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: 天翼云
published: '2024-04-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XKcDAR_v05fhC_9-J5Nl-WNcMPnecgdCX2FgD9f4aQLgN-E5i12OVRE3Bc_yli1cdTrcoNyGnUfejylZ
references:
- https://www.ddpoc.com/DVB-2024-6811.html
---

# 天翼云EMR存在默认JWT密钥

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XKcDAR_v05fhC_9-J5Nl-WNcMPnecgdCX2FgD9f4aQLgN-E5i12OVRE3Bc_yli1cdTrcoNyGnUfejylZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：天翼云
- **收录日期**：2024-04-16
- **PoC 状态**：Not yet public

## 描述

翼MapReduce（翼MR）是一种基于云计算平台的数据处理分析服务，打造了高可靠、高安全、易使用的运行维护平台，该平台存在默认jwt密钥，攻击者可以生成token获取进行后台功能操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6811.html
