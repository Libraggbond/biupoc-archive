---
title: 昂捷CRM cwsuploadpicture.asmx 文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: 昂捷CRM
published: '2024-12-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PsFsaJhidyKJqITOD98J80ZyKBEJhsr2ZZrJUeWFtHeOCNaLTSX5lqc7FlWvoWkQBms7KB3cninmB_repmV_0vWuPILo8n28jq2UVJE
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%82%E6%8D%B7ERP/%E6%98%82%E6%8D%B7CRM%E7%B3%BB%E7%BB%9Fcwsuploadpicture.asmx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8611.html
- https://github.com/Nriver/wy876-POC
- https://6cloudtech.com/portal/article/index/id/1471.html
- https://ddpoc.com/DVB-2025-8896.html
- https://blog.csdn.net/qq_41904294/category_12845133.html
- https://github.com/laoa1573/wy876
- https://cn-sec.com/archives/4063740.html
- https://mrxn.net/jswz/enjoyrmis-ws-reporttool-cwsqry-stablename-sqli.html
---

# 昂捷CRM cwsuploadpicture.asmx 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PsFsaJhidyKJqITOD98J80ZyKBEJhsr2ZZrJUeWFtHeOCNaLTSX5lqc7FlWvoWkQBms7KB3cninmB_repmV_0vWuPILo8n28jq2UVJE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：昂捷CRM
- **收录日期**：2024-12-17
- **PoC 状态**：Not yet public

## 描述

昂捷CRM（Customer RelationshipManagement）是深圳市昂捷信息技术股份有限公司提供的一款专注于零售行业客户关系管理的系统。该漏洞存在于昂捷CRM系统的cwsfiledown.asmx接口的DownFileBytes实例处，攻击者可以通过构造特定的SOAP请求，未经身份验证读取系统中的任意文件，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%82%E6%8D%B7ERP/%E6%98%82%E6%8D%B7CRM%E7%B3%BB%E7%BB%9Fcwsuploadpicture.asmx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8611.html
- https://github.com/Nriver/wy876-POC
- https://6cloudtech.com/portal/article/index/id/1471.html
- https://ddpoc.com/DVB-2025-8896.html
- https://blog.csdn.net/qq_41904294/category_12845133.html
- https://github.com/laoa1573/wy876
- https://cn-sec.com/archives/4063740.html
- https://mrxn.net/jswz/enjoyrmis-ws-reporttool-cwsqry-stablename-sqli.html
