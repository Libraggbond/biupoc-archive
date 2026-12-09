---
title: Joomla Jimtawl 组件存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: joomla
product: Joomla
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GdM6kgdloWs9T2Fc9t0QnzLAus8ArqNEqcxMYQ_ewMrSCpqYYJuTLw9KYUmQTkcPuAbvEeLHZ4kdbdc54uBYUIi0Q7_w
references:
- https://www.exploit-db.com/exploits/45524
- https://nvd.nist.gov/vuln/detail/CVE-2018-17399
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=1691&id=1685
- https://snort.org/rule_docs/1-52273
---

# Joomla Jimtawl 组件存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GdM6kgdloWs9T2Fc9t0QnzLAus8ArqNEqcxMYQ_ewMrSCpqYYJuTLw9KYUmQTkcPuAbvEeLHZ4kdbdc54uBYUIi0Q7_w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Joomla
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

The 2.2.7 version of the Jimtawl component of Joomla! has a sql injection vulnerability in the id parameter which can cause data leakage and even server hacking.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/45524
- https://nvd.nist.gov/vuln/detail/CVE-2018-17399
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=1691&id=1685
- https://snort.org/rule_docs/1-52273
