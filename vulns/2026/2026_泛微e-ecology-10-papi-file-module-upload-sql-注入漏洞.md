---
title: 泛微E-ecology 10 /papi/file/module/upload SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微Ecology
published: '2026-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BuBKUD77ja4uTPkdf_6YuqkHBbcxUMoHJSKMeBt6rDP2X8uqwPZEnA-5DBTGreBZD8Z_LLTqdbp3tEyo3caNbDuYzyArO_tLLQC4OA0IKIlnmm6f
references:
- https://cn-sec.com/archives/2421818.html
- https://cn-sec.com/archives/1881340.html
- https://cn-sec.com/archives/1870090.html
- https://cn-sec.com/archives/4189237.html
- https://cn-sec.com/archives/1897012.html
- https://cn-sec.com/archives/4240797.html
- https://zhi.oscs1024.com/43536.html
- https://cn-sec.com/archives/2961479.html
- https://cn-sec.com/archives/1870093.html
- https://cn-sec.com/archives/1879780.html
---

# 泛微E-ecology 10 /papi/file/module/upload SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BuBKUD77ja4uTPkdf_6YuqkHBbcxUMoHJSKMeBt6rDP2X8uqwPZEnA-5DBTGreBZD8Z_LLTqdbp3tEyo3caNbDuYzyArO_tLLQC4OA0IKIlnmm6f) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微Ecology
- **收录日期**：2026-06-12
- **PoC 状态**：Not yet public

## 描述

泛微E-ecology是北京泛微网络技术有限公司开发的一款企业级协同办公平台，提供工作流、文档管理、项目管理等功能，广泛应用于政府、金融、制造等行业的数字化转型。泛微E-ecology 10 /papi/file/module/upload 接口在处理 tenantKey 参数时存在 SQL 报错注入漏洞，攻击者可通过 XPATH 函数构造特殊 SQL 语句进行注入，导致数据库敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2421818.html
- https://cn-sec.com/archives/1881340.html
- https://cn-sec.com/archives/1870090.html
- https://cn-sec.com/archives/4189237.html
- https://cn-sec.com/archives/1897012.html
- https://cn-sec.com/archives/4240797.html
- https://zhi.oscs1024.com/43536.html
- https://cn-sec.com/archives/2961479.html
- https://cn-sec.com/archives/1870093.html
- https://cn-sec.com/archives/1879780.html
