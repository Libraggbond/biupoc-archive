---
title: SPAM SQR反垃圾邮件系统 任意文件读取
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: SPAM SQR
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Yf_gZXiPjvvKlR_ADfOmF0Yg5DoPFKxaD-RuZmlfPcY_4F4deeHz9TgqG-2tiv8F2mY1PhuW1lFZwdqyj82UIxnpa5_sxputUUgh
references:
- https://www.ddpoc.com/DVB-2021-2191.html
---

# SPAM SQR反垃圾邮件系统 任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Yf_gZXiPjvvKlR_ADfOmF0Yg5DoPFKxaD-RuZmlfPcY_4F4deeHz9TgqG-2tiv8F2mY1PhuW1lFZwdqyj82UIxnpa5_sxputUUgh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：SPAM SQR
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

SPAM-SQR反垃圾邮件系统是新一代邮件过滤系统，分离垃圾与威胁邮件，提供差异行为管理功能，既可弹性开放用户自主管理放行邮件，亦可控管恶意邮件任意流窜。旧版的系统中对/snspam/lib/emldata.asp接口存在未授权访问和任意文件读取漏洞，攻击者可以通过此漏洞下载服务器上的任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2191.html
