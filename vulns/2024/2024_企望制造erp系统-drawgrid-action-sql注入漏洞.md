---
title: 企望制造ERP系统 drawGrid.action SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 企望制造ERP系统
published: '2024-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/P6mOq6YxOG8t2OH2Njrn6-BvHbQeUgUOcX2k-K0F3MuO-ZXyzxkmXAJNGGTR7IN4gXeuBRj25ZSnMWLdQxOLcwTJFxp6aoafFobcn6rOLmE
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BC%81%E6%9C%9B%E5%88%B6%E9%80%A0ERP/%E4%BC%81%E6%9C%9B%E5%88%B6%E9%80%A0ERP%E7%B3%BB%E7%BB%9FdrawGrid.action%E5%AD%98%E5%9C%A8SQL%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8444.html
- https://cn-sec.com/archives/3391347.html
- https://cn-sec.com/archives/3438840.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E4%BC%81%E6%9C%9B%E5%88%B6%E9%80%A0ERP/%E4%BC%81%E6%9C%9B%E5%88%B6%E9%80%A0ERP%E7%B3%BB%E7%BB%9FdrawGrid.action%E5%AD%98%E5%9C%A8SQL%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/search?q=cnvd&page=3
---

# 企望制造ERP系统 drawGrid.action SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/P6mOq6YxOG8t2OH2Njrn6-BvHbQeUgUOcX2k-K0F3MuO-ZXyzxkmXAJNGGTR7IN4gXeuBRj25ZSnMWLdQxOLcwTJFxp6aoafFobcn6rOLmE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：企望制造ERP系统
- **收录日期**：2024-11-14
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BC%81%E6%9C%9B%E5%88%B6%E9%80%A0ERP/%E4%BC%81%E6%9C%9B%E5%88%B6%E9%80%A0ERP%E7%B3%BB%E7%BB%9FdrawGrid.action%E5%AD%98%E5%9C%A8SQL%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8444.html
- https://cn-sec.com/archives/3391347.html
- https://cn-sec.com/archives/3438840.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E4%BC%81%E6%9C%9B%E5%88%B6%E9%80%A0ERP/%E4%BC%81%E6%9C%9B%E5%88%B6%E9%80%A0ERP%E7%B3%BB%E7%BB%9FdrawGrid.action%E5%AD%98%E5%9C%A8SQL%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/search?q=cnvd&page=3
