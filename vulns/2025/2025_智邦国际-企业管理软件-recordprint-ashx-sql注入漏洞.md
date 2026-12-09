---
title: 智邦国际-企业管理软件 RecordPrint.ashx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 智邦国际 企业管理软件
published: '2025-06-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Jp8oIMK3qGQ7_joW2ZBDAe9FQzaISxy7PpuNsmtGXP8RCjFTczM7x8-eEyHIvW96h7mVnJaFdBW5pAXABxVzlD-azTsMN0sVllyFrlXhoWH0eubh3uIPyyaUTg
references:
- https://www.ddpoc.com/DVB-2025-9252.html
- https://cn-sec.com/archives/4450988.html
- https://www.ddpoc.com/DVB-2021-2941.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-52079
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP-GetPersonalSealData.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-10030.html
---

# 智邦国际-企业管理软件 RecordPrint.ashx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Jp8oIMK3qGQ7_joW2ZBDAe9FQzaISxy7PpuNsmtGXP8RCjFTczM7x8-eEyHIvW96h7mVnJaFdBW5pAXABxVzlD-azTsMN0sVllyFrlXhoWH0eubh3uIPyyaUTg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：智邦国际 企业管理软件
- **收录日期**：2025-06-04
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9252.html
- https://cn-sec.com/archives/4450988.html
- https://www.ddpoc.com/DVB-2021-2941.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-52079
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP-GetPersonalSealData.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-10030.html
