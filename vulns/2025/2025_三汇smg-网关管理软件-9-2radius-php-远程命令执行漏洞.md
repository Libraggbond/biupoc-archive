---
title: 三汇SMG 网关管理软件 9-2radius.php 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 三汇SMG网关管理软件
published: '2025-05-06 16:43:53'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FkDRWyC70sOVoJMI6i6jDwH7ff0JiflJYu8HPE2wtDNRJAZW-cPwKt8Cpun5fdINmyNGO-ive4_Y97lT1jv1pd2KToRCI9Lz9OKkASN3ykq7-hZpGNqLV0Yn99ikqA
references:
- https://mrxn.net/jswz/synway-9-2radius-rce.html
- https://ddpoc.com/DVB-2025-9034.html
- https://vuldb.com/vuln/360334
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/synway/synwaysmg-radius-rce.yaml
- https://cn-sec.com/archives/5122307.html
- https://www.tutusec.com/1744.html
---

# 三汇SMG 网关管理软件 9-2radius.php 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FkDRWyC70sOVoJMI6i6jDwH7ff0JiflJYu8HPE2wtDNRJAZW-cPwKt8Cpun5fdINmyNGO-ive4_Y97lT1jv1pd2KToRCI9Lz9OKkASN3ykq7-hZpGNqLV0Yn99ikqA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：三汇SMG网关管理软件
- **收录日期**：2025-05-06 16:43:53
- **PoC 状态**：Not yet public

## 描述

命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/synway-9-2radius-rce.html
- https://ddpoc.com/DVB-2025-9034.html
- https://vuldb.com/vuln/360334
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/synway/synwaysmg-radius-rce.yaml
- https://cn-sec.com/archives/5122307.html
- https://www.tutusec.com/1744.html
