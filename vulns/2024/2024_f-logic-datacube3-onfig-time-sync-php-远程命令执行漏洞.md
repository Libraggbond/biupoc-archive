---
title: F-logic DataCube3 onfig_time_sync.php 远程命令执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: F-logic DataCube3
published: '2024-07-26 23:15:09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IzZ-8naNGVEMPMqgYSWBb8a_jsgnCPExr11BKvdUBCJrlsTvc3pzlx_XucJGVB-6l0TO10hPDcjN6jcWQEFRG618X1x09J5KSY2T_E3B8YM9mMtfD6TIma0
references:
- https://stack.chaitin.com/vuldb/detail/bcb06490-d7a9-4d1c-b6fc-95820897dc65
---

# F-logic DataCube3 onfig_time_sync.php 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IzZ-8naNGVEMPMqgYSWBb8a_jsgnCPExr11BKvdUBCJrlsTvc3pzlx_XucJGVB-6l0TO10hPDcjN6jcWQEFRG618X1x09J5KSY2T_E3B8YM9mMtfD6TIma0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：F-logic DataCube3
- **收录日期**：2024-07-26 23:15:09
- **PoC 状态**：Not yet public

## 描述

F-logic DataCube3是日本F-logic公司的一个小型测量终端系统。 F-logic DataCube3 1.0版本存在操作系统命令注入漏洞，该漏洞源于通过文件/admin/config_time_sync.php的参数ntp_server会导致操作系统命令注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/bcb06490-d7a9-4d1c-b6fc-95820897dc65
