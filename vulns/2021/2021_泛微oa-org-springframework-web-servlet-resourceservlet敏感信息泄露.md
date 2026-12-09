---
title: 泛微OA_org.springframework.web.servlet.ResourceServlet敏感信息泄露
cve: ''
severity: 高危
type: 信息泄漏
vendor: 泛微
product: 泛微OA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aIh1ejXDnexdBxY7iMKqTBDK29KH4VlMVaTFeGvfSyBIuI9CrjbGtBrP2k-1TFH-j7peiVqDyV1OqczkoNOH1Rc4ZpsgTVzoy4gscdHiRlNtzhefCG1zpuM0hQHKbZGO
references:
- https://www.ddpoc.com/DVB-2021-2212.html
---

# 泛微OA_org.springframework.web.servlet.ResourceServlet敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aIh1ejXDnexdBxY7iMKqTBDK29KH4VlMVaTFeGvfSyBIuI9CrjbGtBrP2k-1TFH-j7peiVqDyV1OqczkoNOH1Rc4ZpsgTVzoy4gscdHiRlNtzhefCG1zpuM0hQHKbZGO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：泛微OA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】泛微OA 【涉及版本】泛微OA【漏洞描述】泛微OA办公系统是一个能向企业提供一个协同的、集成的办公环境,使所有的办公人员都在统一且个性化的信息门户中一起工作,摆脱时间和地域的限制,实现协同工作与知识管理的系统。由于配置不当，造成了对数据库配置文件/WEB-INF/prop/weaver.properties的读取，从而泄露了数据库用户名和密码等敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2212.html
