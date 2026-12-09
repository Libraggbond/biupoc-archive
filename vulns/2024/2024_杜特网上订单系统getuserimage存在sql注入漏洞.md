---
title: 杜特网上订单系统getUserImage存在SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 杜特网上订单系统
published: '2024-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oH0ljq7Aa7k05s8B3HZZMjLyLs66Y1qczSpye_cJSV_Y7olMjXaRE6Cxq2KJVw4UxYy8a3Lzqe_pY4p55tp4cQWLqAuZu9V60iBuP2-n6jzyqcs_
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%9D%9C%E7%89%B9%E7%BD%91/%E6%9D%9C%E7%89%B9%E7%BD%91%E4%B8%8A%E8%AE%A2%E5%8D%95%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FgetUserImage.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8584.html
- https://cn-sec.com/archives/3500233.html
- https://cn-sec.com/archives/3631191.html
- https://cn-sec.com/archives/3555539.html
- https://blog.csdn.net/qq_41904294/article/details/144545421
- https://github.com/Nriver/wy876-POC
---

# 杜特网上订单系统getUserImage存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oH0ljq7Aa7k05s8B3HZZMjLyLs66Y1qczSpye_cJSV_Y7olMjXaRE6Cxq2KJVw4UxYy8a3Lzqe_pY4p55tp4cQWLqAuZu9V60iBuP2-n6jzyqcs_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：杜特网上订单系统
- **收录日期**：2024-12-13
- **PoC 状态**：Not yet public

## 描述

杜特软件科技有限公司的网上订单系统旨在为企业提供一个高效、便捷的订单管理平台。该系统集成了订单处理、客户管理、库存管理和财务结算等功能，帮助企业优化业务流程，提高运营效率。杜特-网上订单系统登录接口存在SQL注入漏洞。攻击者可以通过构造恶意的SQL语句，成功注入并执行恶意数据库操作，可能导致敏感信息泄露、数据库被篡改或其他严重后果。杜特网上订单系统getUserImage存在SQL注入漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%9D%9C%E7%89%B9%E7%BD%91/%E6%9D%9C%E7%89%B9%E7%BD%91%E4%B8%8A%E8%AE%A2%E5%8D%95%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FgetUserImage.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8584.html
- https://cn-sec.com/archives/3500233.html
- https://cn-sec.com/archives/3631191.html
- https://cn-sec.com/archives/3555539.html
- https://blog.csdn.net/qq_41904294/article/details/144545421
- https://github.com/Nriver/wy876-POC
