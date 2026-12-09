---
title: 智邦国际ERP /SYSN/json/pcclient/GetAllPrintTemplate.ashx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 智邦国际ERP
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kLUlD44UPRt6Vd17TKjPI7RSPRbv8ImiKIfVIYN0RJPPXNMQDJE1aWO3iXEAqKsXsw3ZzRiLfum-JhCKsLKxqnf3QAjhmkGIRwA034dT0PFVUrL0QQg6Sm73pKY6wwdKQTtQIdQaurA
references:
- https://cn-sec.com/archives/3527266.html
- https://www.ddpoc.com/DVB-2024-8258.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP-GetPersonalSealData.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 智邦国际ERP /SYSN/json/pcclient/GetAllPrintTemplate.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kLUlD44UPRt6Vd17TKjPI7RSPRbv8ImiKIfVIYN0RJPPXNMQDJE1aWO3iXEAqKsXsw3ZzRiLfum-JhCKsLKxqnf3QAjhmkGIRwA034dT0PFVUrL0QQg6Sm73pKY6wwdKQTtQIdQaurA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：智邦国际ERP
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

智邦国际ERP是北京智邦国际软件技术有限公司开发的一体化企业管理软件，集客户关系管理、项目管理、采购管理、库存管理、销售管理、财务管理等核心业务功能于一体。该产品采用B/S架构，支持多组织、多账套协同运作，广泛应用于制造、贸易、服务等行业的中大型企业，帮助企业实现业务流程标准化和资源高效配置。智邦国际ERP /SYSN/json/pcclient/GetAllPrintTemplate.ashx 接口存在 SQL 注入漏洞，攻击者可获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3527266.html
- https://www.ddpoc.com/DVB-2024-8258.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP-GetPersonalSealData.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
