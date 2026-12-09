---
title: 用友U8 Cloud ReleaseRepMngAction SQL注入漏洞(CNVD-2024-33023)
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2024-12-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/05v5ZiVGe89ggsCuYArFZjettOGhYRKIk3r4MYLNBYobDdE52GVjKeiAfk5ZXxfBi2OGFlwOwyhsnOyJpocrLEz42inAhlDGBSk7lEgzXaSvNnb-5y0j7hhfHI8
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-33023
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ReleaseRepMngAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0(CNVD-2024-33023).md
- https://blog.csdn.net/weixin_43263566/article/details/141507368
- https://ddpoc.com/DVB-2024-8619.html
- https://cn-sec.com/archives/3639247.html
- https://pentest-tools.com/vulnerabilities-exploits/ufida-u8-cloud-sql-injection-cnvd-2024-33023_26054
- https://s4e.io/tools/ufida-u8-cloud-sql-injection-cnvd-2024-33023
- https://security.yonyou.com/#/noticeInfo?id=573
---

# 用友U8 Cloud ReleaseRepMngAction SQL注入漏洞(CNVD-2024-33023)

> 数据来源：[BiuPoC](https://poc.biu.life/ti/05v5ZiVGe89ggsCuYArFZjettOGhYRKIk3r4MYLNBYobDdE52GVjKeiAfk5ZXxfBi2OGFlwOwyhsnOyJpocrLEz42inAhlDGBSk7lEgzXaSvNnb-5y0j7hhfHI8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-12-18
- **PoC 状态**：Not yet public

## 描述

用友U8Cloud是一款基于云计算技术的企业管理软件，为企业提供全面的财务、人力资源、供应链管理等解决方案。通过云端部署，用户可以随时随地访问系统，实现灵活办公和协同工作。U8Cloud具有高度定制化和可扩展性，能够满足不同行业和规模企业的管理需求，帮助企业提升运营效率、降低成本，并提升竞争力。该漏洞攻击者可以通过ReleaseRepMngAction接口构造特定的SQL请求，利用系统SQL注入漏洞获取数据库中的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2024-33023
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ReleaseRepMngAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0(CNVD-2024-33023).md
- https://blog.csdn.net/weixin_43263566/article/details/141507368
- https://ddpoc.com/DVB-2024-8619.html
- https://cn-sec.com/archives/3639247.html
- https://pentest-tools.com/vulnerabilities-exploits/ufida-u8-cloud-sql-injection-cnvd-2024-33023_26054
- https://s4e.io/tools/ufida-u8-cloud-sql-injection-cnvd-2024-33023
- https://security.yonyou.com/#/noticeInfo?id=573
