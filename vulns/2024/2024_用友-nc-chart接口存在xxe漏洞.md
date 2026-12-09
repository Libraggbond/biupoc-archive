---
title: 用友 NC chart接口存在xxe漏洞
cve: ''
severity: 高危
type: XML注入
vendor: 用友
product: 用友NC
published: '2024-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c6boofo1lOcnQrONp37xTMwPhrZ5NaD2A3t4nGV7pANgitHSOl5VHLp98Qa-8VgDAdlI7EFJQa3kPKjE0aqn
references:
- https://www.ddpoc.com/DVB-2024-6509.html
---

# 用友 NC chart接口存在xxe漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c6boofo1lOcnQrONp37xTMwPhrZ5NaD2A3t4nGV7pANgitHSOl5VHLp98Qa-8VgDAdlI7EFJQa3kPKjE0aqn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML注入
- **影响产品**：用友NC
- **收录日期**：2024-03-21
- **PoC 状态**：Not yet public

## 描述

用友UFIDA-NC是一款企业管理软件，由用友软件开发和推出。该软件提供了一套完整的企业管理解决方案，包括财务管理、人力资源管理、供应链管理、生产管理等功能模块，可以帮助企业实现全面的管理和运营。该系统chart接口存在XXE漏洞，攻击者可以在xml中构造恶意命令，会导致服务器被远控。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6509.html
