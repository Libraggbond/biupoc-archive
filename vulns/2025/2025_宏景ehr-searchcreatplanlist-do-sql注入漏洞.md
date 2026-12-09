---
title: 宏景eHR searchCreatPlanList.do SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 宏景
product: 宏景eHR search Creat Plan List
published: '2025-03-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/A7TRUWE9QYOBm2O7tCSDJxWcR54LDp2KBcSXKHv-kV7CBiFmIFJE-Xdjjxlqzr986UMMLJC3M3Al9NvqXpVBznAONGEfRwMBicMW
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3searchCreatPlanList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.tutusec.com/1633.html
- https://cn-sec.com/archives/4005957.html
- https://axsec.blog.csdn.net/article/details/145200681
- https://github.com/Lern0n/Lernon-POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3searchCreatPlanList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2023-36778
---

# 宏景eHR searchCreatPlanList.do SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A7TRUWE9QYOBm2O7tCSDJxWcR54LDp2KBcSXKHv-kV7CBiFmIFJE-Xdjjxlqzr986UMMLJC3M3Al9NvqXpVBznAONGEfRwMBicMW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：宏景eHR search Creat Plan List
- **收录日期**：2025-03-31
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3searchCreatPlanList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.tutusec.com/1633.html
- https://cn-sec.com/archives/4005957.html
- https://axsec.blog.csdn.net/article/details/145200681
- https://github.com/Lern0n/Lernon-POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3searchCreatPlanList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2023-36778
