---
title: 誉龙数字执法视音频综合管理平台 RelMedia/FindById SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 譽龍數字執法視音頻綜合管理平臺
published: '2024-09-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wqMwQcRDCpiIosk7__Vk90cmRMg9W6YgqW7ffv7v_JJencDB-RETNkXHjisuDHQXn_hsFfhuHVEYkvGwLopmC6eLTNc8Iu24WdU6q7WkOoLhvy-jfcD9R9LGkJ4yIcLNYRmdCPoyh7rv3g
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%AA%89%E9%BE%99%E6%95%B0%E5%AD%97/%E8%AA%89%E9%BE%99%E8%A7%86%E9%9F%B3%E9%A2%91%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0FindById%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3209820.html
- https://ddpoc.com/DVB-2024-8212.html
---

# 誉龙数字执法视音频综合管理平台 RelMedia/FindById SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wqMwQcRDCpiIosk7__Vk90cmRMg9W6YgqW7ffv7v_JJencDB-RETNkXHjisuDHQXn_hsFfhuHVEYkvGwLopmC6eLTNc8Iu24WdU6q7WkOoLhvy-jfcD9R9LGkJ4yIcLNYRmdCPoyh7rv3g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：譽龍數字執法視音頻綜合管理平臺
- **收录日期**：2024-09-18
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%AA%89%E9%BE%99%E6%95%B0%E5%AD%97/%E8%AA%89%E9%BE%99%E8%A7%86%E9%9F%B3%E9%A2%91%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0FindById%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3209820.html
- https://ddpoc.com/DVB-2024-8212.html
