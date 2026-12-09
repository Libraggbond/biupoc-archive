---
title: 宏景人力资源管理系统 HrChangeInfoService存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 宏景
product: 宏景人力资源管理系统
published: '2025-06-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qJl8ut_JZJ3n6BcDK5ugxUAr2nx9J4AacTHVIOrEmWue01Tks8VKM5YHYA3ibrV85X1SY92d0OkngZjiVfOK0GqyIlPSTr7D4nmjnLU09mR2zEEvn4KG4JLhExgwtIswcsc
references:
- https://www.ddpoc.com/DVB-2025-9335.html
- https://ddpoc.com/DVB-2024-7812.html
- https://www.ddpoc.com/DVB-2024-7178.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/tag/%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/page/20
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/author/1/page/16
---

# 宏景人力资源管理系统 HrChangeInfoService存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qJl8ut_JZJ3n6BcDK5ugxUAr2nx9J4AacTHVIOrEmWue01Tks8VKM5YHYA3ibrV85X1SY92d0OkngZjiVfOK0GqyIlPSTr7D4nmjnLU09mR2zEEvn4KG4JLhExgwtIswcsc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：宏景人力资源管理系统
- **收录日期**：2025-06-10
- **PoC 状态**：Not yet public

## 描述

宏景人力资源管理系统 HrChangeInfoService存在SQL注入漏洞，攻击者可利用该漏洞构造恶意请求，向数据库注入非法SQL指令，从而窃取、篡改或删除敏感数据。该漏洞可能由于未对用户输入进行严格过滤或参数化查询导致，属于高危安全风险，建议企业及时更新补丁或采取防护措施以避免数据泄露风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9335.html
- https://ddpoc.com/DVB-2024-7812.html
- https://www.ddpoc.com/DVB-2024-7178.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/tag/%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/page/20
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/author/1/page/16
