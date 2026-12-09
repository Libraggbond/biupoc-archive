---
title: 数字通云平台 /document/query/index SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 数字通云平台
published: '2024-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/305yvUnE_V210EIc2zT8gkhN9dShuM_OzGGQ6yECDcCb4_hC9qOv7AW32uLHc80BtG0TkryzRiWvt8rP8IXSYjnXHqFCmFXMKgXZrLW-Y8ffsMs
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%95%B0%E5%AD%97%E9%80%9AOA/%E6%95%B0%E5%AD%97%E9%80%9A%E4%BA%91%E5%B9%B3%E5%8F%B0%E6%99%BA%E6%85%A7%E6%94%BF%E5%8A%A1workflow%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%95%B0%E5%AD%97%E9%80%9AOA/%E6%95%B0%E5%AD%97%E9%80%9AOA-%E6%99%BA%E6%85%A7%E6%94%BF%E5%8A%A1%E6%8E%A5%E5%8F%A3payslip%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1815992270239997954
- https://ddpoc.com/DVB-2024-7781.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Nriver/wy876-POC
- https://www.gitlink.org.cn/dnrops/wy876_POC
- https://github.com/ibaiw/2024Hvv
---

# 数字通云平台 /document/query/index SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/305yvUnE_V210EIc2zT8gkhN9dShuM_OzGGQ6yECDcCb4_hC9qOv7AW32uLHc80BtG0TkryzRiWvt8rP8IXSYjnXHqFCmFXMKgXZrLW-Y8ffsMs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：数字通云平台
- **收录日期**：2024-11-28
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%95%B0%E5%AD%97%E9%80%9AOA/%E6%95%B0%E5%AD%97%E9%80%9A%E4%BA%91%E5%B9%B3%E5%8F%B0%E6%99%BA%E6%85%A7%E6%94%BF%E5%8A%A1workflow%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%95%B0%E5%AD%97%E9%80%9AOA/%E6%95%B0%E5%AD%97%E9%80%9AOA-%E6%99%BA%E6%85%A7%E6%94%BF%E5%8A%A1%E6%8E%A5%E5%8F%A3payslip%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1815992270239997954
- https://ddpoc.com/DVB-2024-7781.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Nriver/wy876-POC
- https://www.gitlink.org.cn/dnrops/wy876_POC
- https://github.com/ibaiw/2024Hvv
