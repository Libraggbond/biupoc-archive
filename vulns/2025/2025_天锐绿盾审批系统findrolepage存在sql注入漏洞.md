---
title: 天锐绿盾审批系统findRolePage存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2025-09-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/e_5HYWU3xvH68JQ4KlYNtFDeulRJJS3pZwu-99ENnnvXN53HEwAxyvt2diTLubctc9buUXwO9lp1x_j6tZfbiUKi8iilj8yQQB_zVKO0LTx6sK9S
references:
- https://mrxn.net/jswz/trwfe-findRolePage-sqli.html
- https://ddpoc.com/DVB-2025-10137.html
- https://cn-sec.com/archives/4622483.html
- https://avd.aliyun.com/product?prod=data_leakage_prevention_system&page=-9
- https://www.this-is-y.top/2025/09/02/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE%E5%AE%A1%E6%89%B9%E7%B3%BB%E7%BB%9F/
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5/page/6
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
---

# 天锐绿盾审批系统findRolePage存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e_5HYWU3xvH68JQ4KlYNtFDeulRJJS3pZwu-99ENnnvXN53HEwAxyvt2diTLubctc9buUXwO9lp1x_j6tZfbiUKi8iilj8yQQB_zVKO0LTx6sK9S) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2025-09-04
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统findRolePage存在SQL注入漏洞。该漏洞允许攻击者通过构造恶意的SQL查询参数，直接操控数据库查询语句，从而获取未授权的数据、修改数据库内容或执行其他恶意操作。这种安全隐患可能导致敏感信息泄露和系统安全性下降。为防止SQL注入攻击，建议对输入数据进行严格的验证和参数化查询，以确保数据库操作的安全性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/trwfe-findRolePage-sqli.html
- https://ddpoc.com/DVB-2025-10137.html
- https://cn-sec.com/archives/4622483.html
- https://avd.aliyun.com/product?prod=data_leakage_prevention_system&page=-9
- https://www.this-is-y.top/2025/09/02/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE%E5%AE%A1%E6%89%B9%E7%B3%BB%E7%BB%9F/
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5/page/6
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
