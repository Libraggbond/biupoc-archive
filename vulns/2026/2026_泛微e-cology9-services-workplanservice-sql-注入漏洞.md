---
title: 泛微E-Cology9 /services/WorkPlanService SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 泛微
product: 泛微E-Cology
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XoMLKvx23ZAkbN3d3qYdOyi6Ygop32FLwC6jJyljUfCUcV5dhCjFeVhMjRNnLAk726h4t9ajx0jDGuIlDOrwNjnOaj-U3rPx0yTwIWHy1FU
references:
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology9%E6%8E%A5%E5%8F%A3WorkPlanService%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-18112).md
- https://cloud.tencent.com/developer/article/2443506
- https://www.secevery.com/toBugInfo?id=1815939420306710530
- https://cn-sec.com/archives/3018393.html
- https://rivers.chaitin.cn/blog/cqli76h0lnec5jjug6hg
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology9%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3FileDownloadLocation%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 泛微E-Cology9 /services/WorkPlanService SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XoMLKvx23ZAkbN3d3qYdOyi6Ygop32FLwC6jJyljUfCUcV5dhCjFeVhMjRNnLAk726h4t9ajx0jDGuIlDOrwNjnOaj-U3rPx0yTwIWHy1FU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：泛微E-Cology
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

泛微E-Cology9是上海泛微网络科技股份有限公司面向大型企业及集团化组织推出的新一代协同商务平台，基于B/S架构设计，提供流程管理、文档管理、知识管理、人力资源管理、客户关系管理、项目管理等核心功能模块，支持多组织架构、多语言、多数据库，广泛应用于制造、能源、金融、电信、政府等国民经济重点行业的大型企事业单位。泛微E-Cology9的 /services/WorkPlanService 接口提供工作计划管理SOAP服务，其deleteWorkPlan方法的in0参数存在SQL注入漏洞，攻击者可通过构造恶意SOAP请求利用时间盲注方式获取数据库中的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20240918/blob/main/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology9%E6%8E%A5%E5%8F%A3WorkPlanService%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-18112).md
- https://cloud.tencent.com/developer/article/2443506
- https://www.secevery.com/toBugInfo?id=1815939420306710530
- https://cn-sec.com/archives/3018393.html
- https://rivers.chaitin.cn/blog/cqli76h0lnec5jjug6hg
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology9%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3FileDownloadLocation%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
