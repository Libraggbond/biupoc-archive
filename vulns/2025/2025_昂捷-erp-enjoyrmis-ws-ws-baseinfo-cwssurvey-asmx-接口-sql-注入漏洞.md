---
title: 昂捷-ERP /enjoyRMIS_WS/WS/BaseInfo/cwssurvey.asmx 接口 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 昂捷ERP
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2_weIclTJQbsDWt6LZOc8CwHMst6acv4JrkMGqih74Q3cmKXLa_10yN3ZFc8NVRBMLxV77MTr_FFpEIKGwxs8pma2guQm8ouMS7RN-wr3cIA5Ro-NbsSc6WwxaTX7pPZ-9IU
references:
- https://ddpoc.com/DVB-2025-10372.html
- https://www.gm7.org/archives/341
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/4717710.html
- https://ddpoc.com/DVB-2025-10374.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%98%82%E6%8D%B7ERP%20WebService%E6%8E%A5%E5%8F%A3%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(QVD-2023-45071).md
- https://mrxn.net/jswz/enjoyrmis-ws-pos-cwsoa-sId-sqli.html
---

# 昂捷-ERP /enjoyRMIS_WS/WS/BaseInfo/cwssurvey.asmx 接口 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2_weIclTJQbsDWt6LZOc8CwHMst6acv4JrkMGqih74Q3cmKXLa_10yN3ZFc8NVRBMLxV77MTr_FFpEIKGwxs8pma2guQm8ouMS7RN-wr3cIA5Ro-NbsSc6WwxaTX7pPZ-9IU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：昂捷ERP
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

昂捷ERP是一款企业资源计划管理系统。该漏洞存在于其WS/BaseInfo/cwssurvey.asmx接口中，攻击者可以通过构造恶意的SQL语句注入到参数中，从而获取数据库的敏感信息或执行任意SQL命令，可能导致数据泄露、篡改或系统控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10372.html
- https://www.gm7.org/archives/341
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/4717710.html
- https://ddpoc.com/DVB-2025-10374.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%98%82%E6%8D%B7ERP%20WebService%E6%8E%A5%E5%8F%A3%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(QVD-2023-45071).md
- https://mrxn.net/jswz/enjoyrmis-ws-pos-cwsoa-sId-sqli.html
