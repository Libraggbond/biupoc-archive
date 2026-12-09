---
title: 泛微OA weaver.email.FileDownloadLocation SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微OA
published: '2024-12-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/w7vjTV8dBVmKSN5eTqyJK00qobmYGegP9S5HXNcxUq-CdDolQ92MDssww5gMhDAWPwUFO_5nlrCzYRivyuLIGlmvqlufFp5nOqmqJmo_2rwlZ660jA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology9%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3FileDownloadLocation%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://qkl.seebug.org/vuldb/ssvid-90498
- https://cn-sec.com/archives/3765723.html
- https://www.cnblogs.com/AtesetEnginner/p/13185614.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3SignatureDownLoad%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 泛微OA weaver.email.FileDownloadLocation SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w7vjTV8dBVmKSN5eTqyJK00qobmYGegP9S5HXNcxUq-CdDolQ92MDssww5gMhDAWPwUFO_5nlrCzYRivyuLIGlmvqlufFp5nOqmqJmo_2rwlZ660jA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微OA
- **收录日期**：2024-12-17
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology9%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3FileDownloadLocation%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://qkl.seebug.org/vuldb/ssvid-90498
- https://cn-sec.com/archives/3765723.html
- https://www.cnblogs.com/AtesetEnginner/p/13185614.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3SignatureDownLoad%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
