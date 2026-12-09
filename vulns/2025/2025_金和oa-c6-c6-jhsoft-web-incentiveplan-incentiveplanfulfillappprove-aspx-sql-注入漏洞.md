---
title: 金和OA C6 /C6/JHSoft.Web.IncentivePlan/IncentivePlanFulfillAppprove.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱2025,盲注
vendor: 金和
product: 金和OA C6
published: '2025-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BLz5wg7eJ76FChUOngfXWa-R3g9S2UPIMcHA7Qjtj_o1w-tZd0tZq7XuGd1o8y4JbLZq5aLoIW8poNGMj94lE6jXuuFtrR4gDpIMUnYadbRPwYU3Zc9ZAR15C7nt9He4XIxLdaqxJQ_m
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3IncentivePlanFulfillAppprove.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/jhsoft-IncentivePlan-httpOID-sqli.html
- https://www.cnblogs.com/0neOr2eR0/p/18733376
- https://ddpoc.com/DVB-2025-8855.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6-IncentivePlanFulfill.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2591723.html
- https://www.cnblogs.com/liu111/p/19471736
---

# 金和OA C6 /C6/JHSoft.Web.IncentivePlan/IncentivePlanFulfillAppprove.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BLz5wg7eJ76FChUOngfXWa-R3g9S2UPIMcHA7Qjtj_o1w-tZd0tZq7XuGd1o8y4JbLZq5aLoIW8poNGMj94lE6jXuuFtrR4gDpIMUnYadbRPwYU3Zc9ZAR15C7nt9He4XIxLdaqxJQ_m) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱2025,盲注
- **影响产品**：金和OA C6
- **收录日期**：2025-08-08
- **PoC 状态**：Not yet public

## 描述

金和OA C6是一款企业办公自动化系统，提供全面的办公管理功能。其 /C6/JHSoft.Web.IncentivePlan/IncentivePlanFulfillAppprove.aspx 接口存在SQL注入漏洞，攻击者可通过构造恶意SQL语句，未经授权访问数据库，获取敏感信息或对数据库进行破坏性操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3IncentivePlanFulfillAppprove.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/jhsoft-IncentivePlan-httpOID-sqli.html
- https://www.cnblogs.com/0neOr2eR0/p/18733376
- https://ddpoc.com/DVB-2025-8855.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6-IncentivePlanFulfill.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2591723.html
- https://www.cnblogs.com/liu111/p/19471736
