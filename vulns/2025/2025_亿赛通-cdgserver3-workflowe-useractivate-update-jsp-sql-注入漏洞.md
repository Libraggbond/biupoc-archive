---
title: 亿赛通 /CDGServer3/workflowE/useractivate/update.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,两高一弱2025,盲注
vendor: ''
product: 亿赛通
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qoPQ3i6n9qsMitYSXU0KZpKp10BYl8Mzbc4ZmbyF16T608Yd7L9-RDNpii_HztDphgrJ34bWNKxsICqU5Jq7qCansgsOssAcHPCSE3Ctx3zT8J3_Y_xupv4BAQ7uJ88Dqg
references:
- https://blog.csdn.net/hackzkaq/article/details/133923151
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/CDGServer3_old.md
- https://cn-sec.com/archives/2157110.html
- https://cn-sec.com/archives/2120821.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E4%BA%BF%E8%B5%9B%E9%80%9Aupdate%E6%8E%A5%E5%8F%A3sql%E6%B3%A8%E5%85%A5.md
- https://cn-sec.com/archives/2952434.html
- https://deded.de/archives/04245e21-5a83-4f97-8791-4948ac76aad1
---

# 亿赛通 /CDGServer3/workflowE/useractivate/update.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qoPQ3i6n9qsMitYSXU0KZpKp10BYl8Mzbc4ZmbyF16T608Yd7L9-RDNpii_HztDphgrJ34bWNKxsICqU5Jq7qCansgsOssAcHPCSE3Ctx3zT8J3_Y_xupv4BAQ7uJ88Dqg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,两高一弱2025,盲注
- **影响产品**：亿赛通
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统存在SQL注入漏洞。攻击者可以通过向/CDGServer3/workflowE/useractivate/update.jsp发送特制的SQL语句，利用该漏洞获取数据库中的敏感信息，甚至可能对数据库进行未授权的操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/hackzkaq/article/details/133923151
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/CDGServer3_old.md
- https://cn-sec.com/archives/2157110.html
- https://cn-sec.com/archives/2120821.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E4%BA%BF%E8%B5%9B%E9%80%9Aupdate%E6%8E%A5%E5%8F%A3sql%E6%B3%A8%E5%85%A5.md
- https://cn-sec.com/archives/2952434.html
- https://deded.de/archives/04245e21-5a83-4f97-8791-4948ac76aad1
