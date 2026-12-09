---
title: 中兴ZXDSL-831CII /connoppp.cgi 路径存在未授权访问
cve: ''
severity: 高危
type: 未授权访问
vendor: 中兴
product: ZXDSL-831CII
published: '2023-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gT0YAHcPuGrqjTbnTdGatgvF92ilbLGjgnD9a5IyrGhobE2znCgdmTsWjfz1dqexuvWL-GIvLY3l6qRi-0-ia2dVPQIul3eG5QRdeint0dJbn3FMMqwj
references: []
---

# 中兴ZXDSL-831CII /connoppp.cgi 路径存在未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gT0YAHcPuGrqjTbnTdGatgvF92ilbLGjgnD9a5IyrGhobE2znCgdmTsWjfz1dqexuvWL-GIvLY3l6qRi-0-ia2dVPQIul3eG5QRdeint0dJbn3FMMqwj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：ZXDSL-831CII
- **收录日期**：2023-03-27
- **PoC 状态**：Not yet public

## 描述

ZTEZXDSL831CII是中国中兴通讯（ZTE）公司的一款ADSL调制解调器（Modem）产品。 ZTEZXDSL831CII中的connoppp.cgi文件存在安全漏洞，该漏洞源于程序没有要求HTTPBasicAuthentication。 远程攻击者可通过发送GET请求利用该漏洞修改PPPoE配置或设置恶意的配置

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
