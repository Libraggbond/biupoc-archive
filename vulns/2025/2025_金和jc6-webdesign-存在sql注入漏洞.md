---
title: 金和JC6 WebDesign 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 金和
product: 金和JC6 WebDesign
published: '2025-09-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cKKzlD2hq1t3v6b71wyXOKxqQK76NF7PNEDuVL9isYPL8VtGSBRPFXQzP9ihng3TjhwIVWSpCun7c0VlH6HCCH8ysBA
references:
- https://ddpoc.com/DVB-2025-10241.html
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA%20jc6%20clobfield%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-16427
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E5%8D%8F%E5%90%8C%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0DBModules.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135549040
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-57331
- https://github.com/wudijun/jhOA_sqli
---

# 金和JC6 WebDesign 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cKKzlD2hq1t3v6b71wyXOKxqQK76NF7PNEDuVL9isYPL8VtGSBRPFXQzP9ihng3TjhwIVWSpCun7c0VlH6HCCH8ysBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金和JC6 WebDesign
- **收录日期**：2025-09-25
- **PoC 状态**：Not yet public

## 描述

金和JC6 WebDesign 接口存在SQL注入漏洞，攻击者可根据后端参数进行构造恶意请求获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10241.html
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA%20jc6%20clobfield%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-16427
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E5%8D%8F%E5%90%8C%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0DBModules.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135549040
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-57331
- https://github.com/wudijun/jhOA_sqli
