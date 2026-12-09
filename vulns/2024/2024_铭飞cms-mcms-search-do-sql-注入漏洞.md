---
title: 铭飞CMS /mcms/search.do SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 铭飞CMS
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YAxgyL7DIo_6wpeL6PENJcqzTUoQioQDHYx1vasZ0icP6Gmdm7VnxPJxwkUNshf-352k2f_3d8ajLi54CC91tK5WRevy
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%93%AD%E9%A3%9E/%E9%93%AD%E9%A3%9ECMS-search%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18214033
- https://cn-sec.com/archives/2798334.html
- https://github.com/ming-soft/MCMS/issues/63
- https://avd.aliyun.com/detail?id=AVD-2022-25125
- https://gitee.com/mingSoft/MCMS/issues/I4Q4OT
- https://www.ddpoc.com/DVB-2023-4123.html
- https://bbs.kanxue.com/thread-284806.htm
- https://blog.csdn.net/c18213590220/article/details/144455632
---

# 铭飞CMS /mcms/search.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YAxgyL7DIo_6wpeL6PENJcqzTUoQioQDHYx1vasZ0icP6Gmdm7VnxPJxwkUNshf-352k2f_3d8ajLi54CC91tK5WRevy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：铭飞CMS
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

铭飞CMS /mcms/search.do 接口存在SQL注入漏洞，攻击者可以通过该漏洞向数据库发送恶意SQL语句，可能导致数据库信息泄露或数据被篡改。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%93%AD%E9%A3%9E/%E9%93%AD%E9%A3%9ECMS-search%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18214033
- https://cn-sec.com/archives/2798334.html
- https://github.com/ming-soft/MCMS/issues/63
- https://avd.aliyun.com/detail?id=AVD-2022-25125
- https://gitee.com/mingSoft/MCMS/issues/I4Q4OT
- https://www.ddpoc.com/DVB-2023-4123.html
- https://bbs.kanxue.com/thread-284806.htm
- https://blog.csdn.net/c18213590220/article/details/144455632
