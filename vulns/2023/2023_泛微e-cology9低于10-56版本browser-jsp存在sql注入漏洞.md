---
title: 泛微E-Cology9低于10.56版本browser.jsp存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微E-Cology9
published: '2023-03-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3cvkuihcRZgDv7mhMdkxZAAe_KvtQmCDgkuv5Y67Qpiug8QGjFZhij-JtHG3wSl9UnxqPz2YKZD1FMIYHzmqU0wm_BMEiqeOKSqoG-5J-trZy3D2MziZ1iOuKA
references:
- https://www.ddpoc.com/DVB-2023-4075.html
---

# 泛微E-Cology9低于10.56版本browser.jsp存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3cvkuihcRZgDv7mhMdkxZAAe_KvtQmCDgkuv5Y67Qpiug8QGjFZhij-JtHG3wSl9UnxqPz2YKZD1FMIYHzmqU0wm_BMEiqeOKSqoG-5J-trZy3D2MziZ1iOuKA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微E-Cology9
- **收录日期**：2023-03-20
- **PoC 状态**：Not yet public

## 描述

泛微 E-Cology9 协同办公系统是一套基于 JSP 及 SQL Server 数据库的 OA系统，包括知识文档管理、人力资源管理、客户关系管理、项目管理、财务管理、工作流程管理、数据中心等打造协同高效的企业管理环境，突破企业人、财、物、信息、流程等各种资源之间的屏障，并将集团各企业、企业各部门、各分支机构、以及企业与外部的供应商、分销商、客户及其他合作伙伴等整合在一个统一的平台上，使企业变成一个电子化的内外部协同工作的组织，由于泛微e-cology9中对用户前台输入的数据未做校验，可以通过构造恶意的数据包导致SQL注入漏洞，进一步获取敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4075.html
