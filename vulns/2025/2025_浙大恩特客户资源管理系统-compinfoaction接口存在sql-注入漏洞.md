---
title: 浙大恩特客户资源管理系统 CompInfoAction接口存在SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 浙大恩特
product: 浙大恩特客户资源管理系统
published: '2025-06-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uQaCBEPj4ciAurcRFR9heOx0gue3HuSXsawvZzgq2-T66axX6zTPV8sCUCsN1VJjoyk0ACH7ZNXpwwP_lOdrkcsXXNIg6yj8rXHqb-fLq3530sTyko4Gik_4jIh-1f_TZIVw-p_nqrjo0g
references:
- https://www.ddpoc.com/DVB-2025-9352.html
- https://bdziyi.com/57897/
- https://blog.csdn.net/qq_40550150/article/details/137181757
- https://www.tutusec.com/2005.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/tanjiti/sec_profile/blob/master/README_202403.md
- https://www.gm7.org/archives/32778
---

# 浙大恩特客户资源管理系统 CompInfoAction接口存在SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uQaCBEPj4ciAurcRFR9heOx0gue3HuSXsawvZzgq2-T66axX6zTPV8sCUCsN1VJjoyk0ACH7ZNXpwwP_lOdrkcsXXNIg6yj8rXHqb-fLq3530sTyko4Gik_4jIh-1f_TZIVw-p_nqrjo0g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：浙大恩特客户资源管理系统
- **收录日期**：2025-06-11
- **PoC 状态**：Not yet public

## 描述

浙大恩特客户资源管理系统 CompInfoAction接口存在SQL 注入漏洞，攻击者可通过输入恶意 SQL代码，突破系统原本设定的访问规则，未经授权访问、修改或删除数据库中的各类敏感信息，包括但不限于员工个人资料、企业核心业务数据等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9352.html
- https://bdziyi.com/57897/
- https://blog.csdn.net/qq_40550150/article/details/137181757
- https://www.tutusec.com/2005.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/tanjiti/sec_profile/blob/master/README_202403.md
- https://www.gm7.org/archives/32778
