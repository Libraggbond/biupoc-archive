---
title: 用友NC Cloud /ncchr/pm/ref/indiIssued/blobRefClassSearch 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: 用友
product: 用友NC Cloud
published: '2026-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fBnUQVuqew-oEkKWIoh7NQ8K0EehJFacFVoghsmmzkXqVzliE-yEKppPK9WIvQ2-aBWSVDun755Eg-z1PFINgPpAQXcDIxRJc1A2Rw8jyBgD50FY3qi4739KLKBlX6nxLFqDZ_s2KXk
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E6%8E%A5%E5%8F%A3blobRefClassSearch%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3007226.html
- https://cn-sec.com/archives/2986949.html
- http://nccloud.yytimes.com/q_973.html
- https://cn-sec.com/archives/3090912.html
- https://cn-sec.com/archives/2952669.html
- https://blog.csdn.net/qq_39573664/article/details/135362806
- https://cn-sec.com/archives/3206578.html
---

# 用友NC Cloud /ncchr/pm/ref/indiIssued/blobRefClassSearch 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fBnUQVuqew-oEkKWIoh7NQ8K0EehJFacFVoghsmmzkXqVzliE-yEKppPK9WIvQ2-aBWSVDun755Eg-z1PFINgPpAQXcDIxRJc1A2Rw8jyBgD50FY3qi4739KLKBlX6nxLFqDZ_s2KXk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：用友NC Cloud
- **收录日期**：2026-04-14
- **PoC 状态**：Not yet public

## 描述

用友NC Cloud（Yonyou NC Cloud）是用友网络科技股份有限公司面向大型企业集团推出的新一代云端ERP管理平台，涵盖财务管理、供应链管理、人力资源管理、项目管理等核心业务模块，支持多组织、多账簿、多币种的复杂业务场景，广泛应用于制造、能源、交通、金融等国民经济重点行业。用友NC Cloud的 /ncchr/pm/ref/indiIssued/blobRefClassSearch 接口存在FastJson反序列化漏洞，攻击者可通过构造包含恶意@type字段的JSON数据触发FastJson反序列化，导致远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E6%8E%A5%E5%8F%A3blobRefClassSearch%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3007226.html
- https://cn-sec.com/archives/2986949.html
- http://nccloud.yytimes.com/q_973.html
- https://cn-sec.com/archives/3090912.html
- https://cn-sec.com/archives/2952669.html
- https://blog.csdn.net/qq_39573664/article/details/135362806
- https://cn-sec.com/archives/3206578.html
