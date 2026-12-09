---
title: Tosei Self-service Washing Machine /cgi-bin/view_data.php 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: Tosei Self-service Washing Machine
published: '2026-03-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wfTKf808pR0RmFsoAW-tN0gG9mdNKldA14lOSH19zSLKPNhc3mq0E2YSR3vaEbTUrDzkL1WOlSemK-wQ00TAcgrslhMUjqbZkRWi_4KXs9IcM03QraplctgZcybH8utmbKtNXw
references:
- https://github.com/advisories/GHSA-4833-xmjg-923x
- https://vuldb.com/?id.346121
---

# Tosei Self-service Washing Machine /cgi-bin/view_data.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wfTKf808pR0RmFsoAW-tN0gG9mdNKldA14lOSH19zSLKPNhc3mq0E2YSR3vaEbTUrDzkL1WOlSemK-wQ00TAcgrslhMUjqbZkRWi_4KXs9IcM03QraplctgZcybH8utmbKtNXw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：Tosei Self-service Washing Machine
- **收录日期**：2026-03-09
- **PoC 状态**：Not yet public

## 描述

Tosei 自助洗衣机的 /cgi-bin/view_data.php 接口存在文件读取漏洞。攻击者通过构造恶意请求，将 data_file 参数设置为敏感文件路径（如 /etc/passwd），可以读取服务器上任意文件。该漏洞使得攻击者能够获取敏感信息，进而可能导致系统的进一步攻击或数据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/advisories/GHSA-4833-xmjg-923x
- https://vuldb.com/?id.346121
